
import os
from mcp.server import MCPServer

# Create one MCP server
mcp = MCPServer("file-analyzer")


# ==========================================
# 1. TOOLS
# ==========================================

@mcp.tool()
def read_file(path: str) -> str:
    """Read the contents of a file.

    Args:
        path: The absolute file path to read.

    Returns:
        The full text contents of the file.

    Raises:
        FileNotFoundError: If no file exists at the given path.
        PermissionError: If the file cannot be read due to permissions.
        IsADirectoryError: If the path refers to a directory.
        OSError: If the file cannot be read for other OS-level reasons.
        UnicodeDecodeError: If the file is not valid UTF-8 text.
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        raise FileNotFoundError(
            f"read_file failed: no file found at path '{path}'"
        ) from None
    except IsADirectoryError:
        raise IsADirectoryError(
            f"read_file failed: path '{path}' is a directory, not a file"
        ) from None
    except PermissionError:
        raise PermissionError(
            f"read_file failed: permission denied reading '{path}'"
        ) from None
    except UnicodeDecodeError:
        raise ValueError(
            f"read_file failed: file at '{path}' is not valid UTF-8 text"
        ) from None
    except OSError as e:
        raise OSError(
            f"read_file failed: could not read '{path}' (errno {e.errno})"
        ) from None


@mcp.tool()
def count_lines(path: str) -> int:
    """Count the number of lines in a file.

    Args:
        path: The absolute file path.

    Returns:
        The number of lines in the file.

    Raises:
        FileNotFoundError: If no file exists at the given path.
        PermissionError: If the file cannot be read due to permissions.
        IsADirectoryError: If the path refers to a directory.
        OSError: If the file cannot be read for other OS-level reasons.
        UnicodeDecodeError: If the file is not valid UTF-8 text.
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            return len(f.readlines())
    except FileNotFoundError:
        raise FileNotFoundError(
            f"count_lines failed: no file found at path '{path}'"
        ) from None
    except IsADirectoryError:
        raise IsADirectoryError(
            f"count_lines failed: path '{path}' is a directory, not a file"
        ) from None
    except PermissionError:
        raise PermissionError(
            f"count_lines failed: permission denied reading '{path}'"
        ) from None
    except UnicodeDecodeError:
        raise ValueError(
            f"count_lines failed: file at '{path}' is not valid UTF-8 text"
        ) from None
    except OSError as e:
        raise OSError(
            f"count_lines failed: could not read '{path}' (errno {e.errno})"
        ) from None


@mcp.tool()
def list_directory(path: str) -> list[str]:
    """List files in a directory.

    Args:
        path: The directory path.

    Returns:
        A list of entry names in the directory.

    Raises:
        FileNotFoundError: If no directory exists at the given path.
        PermissionError: If the directory cannot be listed due to permissions.
        NotADirectoryError: If the path refers to a file, not a directory.
        OSError: If the directory cannot be listed for other OS-level reasons.
    """
    try:
        return os.listdir(path)
    except FileNotFoundError:
        raise FileNotFoundError(
            f"list_directory failed: no directory found at path '{path}'"
        ) from None
    except NotADirectoryError:
        raise NotADirectoryError(
            f"list_directory failed: path '{path}' is a file, not a directory"
        ) from None
    except PermissionError:
        raise PermissionError(
            f"list_directory failed: permission denied listing '{path}'"
        ) from None
    except OSError as e:
        raise OSError(
            f"list_directory failed: could not list '{path}' (errno {e.errno})"
        ) from None


@mcp.tool()
def get_api_status() -> dict:
    """Check the current API status."""
    return {
        "status": "operational",
        "uptime_percent": 99.99,
        "response_time_ms": 45
    }


@mcp.tool()
def get_available_prompts() -> list[str]:
    """List available prompt templates."""
    return [
        "code_review_prompt",
        "security_audit_prompt"
    ]


# ==========================================
# 2. RESOURCES
# ==========================================

@mcp.resource("doc://api/overview")
def api_overview() -> str:
    """API overview and getting started guide."""
    return """# API Overview

This API provides tools for user management,
data querying, and report generation.

## Getting Started
1. Authenticate with your API token
2. Call endpoints with appropriate parameters
3. Handle responses and errors gracefully

## Rate Limits
- 100 requests per minute per API key
- Burst limit: 10 requests per second
"""


@mcp.resource("doc://api/endpoints")
def api_endpoints() -> str:
    """Complete list of API endpoints."""
    return """# API Endpoints

## Users
- GET /users - List all users
- POST /users - Create a user
- GET /users/{id} - Get a specific user
- PUT /users/{id} - Update a user

## Data
- POST /query - Execute a database query
- GET /data/{id} - Retrieve data

## Reports
- GET /reports - List reports
- POST /reports - Generate a report
"""


# ==========================================
# 3. PROMPTS
# ==========================================

@mcp.prompt()
def code_review_prompt(language: str = "python") -> str:
    """Template for reviewing code in a specific language."""
    return f"""You are an expert {language} code reviewer.

Analyze the provided code and provide feedback on:
1. Correctness and logic
2. Performance and efficiency
3. Code style and readability
4. Security implications
5. Testing coverage

Be constructive and suggest improvements."""


@mcp.prompt()
def security_audit_prompt() -> str:
    """Template for security audits."""
    return """Conduct a security audit of the provided code or system.

Check for:
1. Authentication vulnerabilities
2. Authorization issues
3. Data validation gaps
4. SQL injection or injection attacks
5. Insecure dependencies
6. Sensitive information exposure

Rate each finding by severity:
critical, high, medium, or low."""


# ==========================================
# 4. START SERVER
# ==========================================

if __name__ == "__main__":
    mcp.run()
