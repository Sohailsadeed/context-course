
#!/usr/bin/env python3

import io
import json
import os
import re
import subprocess
import urllib.error
import urllib.request
import urllib.parse

from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from openai import OpenAI

from dotenv import load_dotenv

load_dotenv()
key = os.getenv("GROQ_API_KEY", "")

print("Groq key loaded:", bool(key))
print("Key length:", len(key))
print("Key prefix:", key[:4] if key else "Missing")

# Configuration
TASK = "Find the last 5 Git commits and summarize the changes."

MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")
BASE_URL = "https://api.groq.com/openai/v1"

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
HF_TOKEN = os.getenv("HF_TOKEN", "")

WORKSPACE = str(Path.cwd())

MAX_STEPS = 50
TIMEOUT_S = 30
MAX_CHARS = 8000

ALLOW_WRITE = False
ALLOW_COMMANDS = [
    "ls", "cat", "pwd", "echo", "head",
    "tail", "wc", "rg", "git"
]

TEMPERATURE = 0.2


SYSTEM_PROMPT = f"""You are a code-first Python agent.

Your job is to solve tasks by generating executable Python code.

IMPORTANT RULES:
1. Output Python code only.
2. Do not use Markdown explanations.
3. Do not import any Python modules.
4. Do not use external libraries.
5. Do not invent functions or tools.
6. Use only the functions provided below.
7. Use hf_search() to search Hugging Face.
8. Never use huggingface_hub or hf_hub_search.
9. When finished, call final_answer(result).

Available functions:

- list_dir(path='.')
- read_file(path, max_chars=4000)
- write_file(path, content)
- exec_cmd(args)
- web_fetch(url, max_bytes=10000)
- hf_search(query, limit=5)
- final_answer(value)
- git_log(limit=10)

hf_search() returns a list of dictionaries containing:
- id
- downloads
- description

Allowed commands: {ALLOW_COMMANDS}
Writes enabled: {ALLOW_WRITE}

Output executable Python only.
"""


def clip(x, n=MAX_CHARS):
    s = str(x)
    return s[:n] + "\n...[truncated]" if len(s) > n else s


def main():

    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY environment variable is missing")

    ws = Path(WORKSPACE).resolve()

    done = False
    final_result = None

    def safe_path(path):
        p = (ws / path).resolve()

        try:
            p.relative_to(ws)
        except ValueError:
            raise ValueError(f"Path escapes workspace: {path}")

        return p

    def git_log(limit=10):
        """Get recent git commits."""
        return exec_cmd(["git", "log", "--oneline", f"-{limit}"])

    def list_dir(path="."):
        p = safe_path(path)

        return sorted(
            x.name + ("/" if x.is_dir() else "")
            for x in p.iterdir()
        )

    def read_file(path, max_chars=4000):
        p = safe_path(path)

        return clip(
            p.read_text(errors="replace"),
            min(max_chars, MAX_CHARS)
        )

    def write_file(path, content):

        if not ALLOW_WRITE:
            raise PermissionError("write_file disabled")

        p = safe_path(path)
        p.parent.mkdir(parents=True, exist_ok=True)

        p.write_text(str(content), encoding="utf-8")

        return f"Wrote {len(str(content))} bytes"

    def exec_cmd(args):

        if not args:
            raise ValueError("No command provided")

        if args[0] not in ALLOW_COMMANDS:
            raise PermissionError(
                f"Command {args[0]} not allowed"
            )

        result = subprocess.run(
            args,
            capture_output=True,
            timeout=TIMEOUT_S,
            text=True
        )

        output_parts = []

        if result.stdout:
            output_parts.append(f"stdout:\n{result.stdout}")

        if result.stderr:
            output_parts.append(f"stderr:\n{result.stderr}")

        output = "\n\n".join(output_parts) or (
            f"(exit code {result.returncode} with no output)"
        )

        return clip(output, MAX_CHARS)

    def web_fetch(url, max_bytes=10000):

        try:
            with urllib.request.urlopen(
                url,
                timeout=TIMEOUT_S
            ) as r:

                content = r.read(max_bytes)

                return content.decode(
                    "utf-8",
                    errors="replace"
                )

        except Exception as e:
            return f"Error: {type(e).__name__}: {str(e)}"

    def hf_search(query, resource_type="models", limit=5):

        if resource_type not in ["models", "datasets", "spaces"]:
            return "Error: Invalid resource type"

        try:

            url = f"https://huggingface.co/api/{resource_type}"

            params = urllib.parse.urlencode({
                "search": query,
                "limit": limit
            })

            headers = {}

            if HF_TOKEN:
                headers["Authorization"] = f"Bearer {HF_TOKEN}"

            req = urllib.request.Request(
                f"{url}?{params}",
                headers=headers
            )

            with urllib.request.urlopen(
                req,
                timeout=TIMEOUT_S
            ) as r:

                data = json.loads(r.read())

                return [
                    {
                        "id": item.get("id"),
                        "downloads": item.get("downloads", 0),
                        "description": item.get(
                            "description", ""
                        )[:100]
                    }
                    for item in data[:limit]
                ]

        except Exception as e:
            return f"Error: {type(e).__name__}: {str(e)}"

    def final_answer(value):
        nonlocal done, final_result

        done = True
        final_result = value

        return value

    # Initialize Groq client
    client = OpenAI(
        api_key=GROQ_API_KEY,
        base_url=BASE_URL
    )

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": TASK
        }
    ]

    # Main agent loop
    for step in range(MAX_STEPS):

        print(f"\n[Step {step + 1}]")

        # Call Groq LLM
        response = client.chat.completions.create(
        model=MODEL,
        temperature=TEMPERATURE,
        messages=messages)

        content = response.choices[0].message.content or ""

        print(f"Model:\n{content[:300]}...")

        messages.append({
            "role": "assistant",
            "content": content
        })

        # Execute generated Python code
        try:

           # Extract generated Python code

            code_match = re.search(
             r"```(?:python)?\s*(.*?)```",
            content,
            re.DOTALL | re.IGNORECASE
            )

            if code_match:
                # Case 1: Groq returned fenced Python code
                generated_code = code_match.group(1).strip()

            else:
                # Case 2: Groq returned raw Python code
                generated_code = content.strip()

            stdout_buffer = io.StringIO()
            stderr_buffer = io.StringIO()

            exec_globals = {

                "__builtins__": {
                    "print": print,
                    "len": len,
                    "range": range,
                    "str": str,
                    "int": int,
                    "float": float,
                    "bool": bool,
                    "list": list,
                    "dict": dict,
                    "tuple": tuple,
                    "set": set,
                    "enumerate": enumerate,
                    "zip": zip,
                    "sorted": sorted,
                    "min": min,
                    "max": max,
                    "sum": sum,
                    "any": any,
                    "all": all,
                    "isinstance": isinstance,
                    "type": type,
                    "Exception": Exception,
                    "ValueError": ValueError,
                    "KeyError": KeyError
                },

                "list_dir": list_dir,
                "read_file": read_file,
                "write_file": write_file,
                "exec_cmd": exec_cmd,
                "web_fetch": web_fetch,
                "hf_search": hf_search,
                "git_log": git_log,

                "final_answer": final_answer,
                "json": json
            }

            with redirect_stdout(stdout_buffer), redirect_stderr(stderr_buffer):

                exec(
                    generated_code,
                    exec_globals
                )

            stdout_text = stdout_buffer.getvalue().strip()
            stderr_text = stderr_buffer.getvalue().strip()

            if done:

                result = f"Final answer: {clip(final_result)}"

            else:

                observations = []

                if stdout_text:
                    observations.append(
                        f"stdout:\n{clip(stdout_text)}"
                    )

                if stderr_text:
                    observations.append(
                        f"stderr:\n{clip(stderr_text)}"
                    )

                result = "\n\n".join(observations) or (
                    "Executed successfully (no output)"
                )

        except FileNotFoundError:

            result = "Error: FileNotFoundError: File not found"

        except PermissionError as e:

            result = f"Error: PermissionError: {str(e)}"

        except subprocess.TimeoutExpired:

            result = "Error: TimeoutError: Command took too long"

        except Exception as e:

            result = f"Error: {type(e).__name__}: {str(e)}"

        if done:

            print(f"✓ Task complete: {final_result}")

            break

        messages.append({
            "role": "user",
            "content": result
        })

    if not done:
        print("✗ Max steps reached")


if __name__ == "__main__":
    main()
