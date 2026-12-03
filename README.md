# Hugging Face Context Course – Hands-on Learning Repository

A practical learning repository documenting my journey through the **[Hugging Face Context Course](https://huggingface.co/learn/context-course/en/)**.

This repository contains hands-on implementations, experiments, and notes covering how to build AI agents, connect them to external tools, extend coding agents, and understand the infrastructure behind modern AI agent systems.

Rather than focusing only on theory, I am implementing the concepts using Python, Model Context Protocol (MCP), OpenCode, and LLM APIs.

---

## Table of Contents

1. [About the Course](#about-the-course)
2. [Technologies and Tools](#technologies-and-tools)
3. [Topics Explored](#topics-explored)
   - [Agent Skills](#1-agent-skills)
   - [Model Context Protocol (MCP)](#2-model-context-protocol-mcp)
   - [Plugins](#3-plugins)
   - [Subagents](#4-subagents)
   - [Hooks](#5-hooks)
   - [Nano Harness](#6-nano-harness)
4. [Practical Implementations](#practical-implementations)
5. [Repository Structure](#repository-structure)
6. [Environment Setup](#environment-setup)
7. [Running the Implementations](#running-the-implementations)
8. [Key Learnings](#key-learnings)
9. [Learning Progress](#learning-progress)

---

## About the Course

The Hugging Face Context Course explores the infrastructure and components that enable modern AI agents to interact with their environment, use external tools, and perform multi-step tasks.

The course covers concepts such as:

- Agent Skills
- Model Context Protocol (MCP)
- Plugins
- Subagents
- Hooks
- Nano Harness

My objective is to understand how these components work internally and implement them through practical exercises.

---

## Technologies and Tools

| Technology | Purpose |
|---|---|
| Python | Primary implementation language |
| MCP | Standardized communication between AI applications and external tools |
| FastMCP | Building Python-based MCP servers |
| OpenCode | AI coding agent used for practical experimentation |
| Groq API | LLM inference provider |
| OpenAI Python SDK | Communicating with Groq through its OpenAI-compatible API |
| Hugging Face Hub API | Searching and retrieving model information |
| Gradio | Building interactive interfaces and exploring MCP integration |
| Pydantic | Data validation and structured data |
| Git and GitHub | Version control and project management |
| WSL Ubuntu | Development environment |

---

## Topics Explored

### 1. Agent Skills

Explored how skills provide AI agents with specialized instructions and domain-specific knowledge.

Key concepts:

- What agent skills are.
- How skills provide reusable instructions to AI agents.
- How an agent discovers and uses relevant skills.
- How skills help agents perform specialized tasks.
- The relationship between skills, tools, and agent capabilities.

Also explored Hugging Face MCP integration and how an AI coding agent can use external capabilities to discover models on the Hugging Face Hub.

### 2. Model Context Protocol (MCP)

Studied MCP and implemented Python-based MCP servers.

#### Core concepts

- Why MCP was introduced.
- The Host–Client–Server architecture.
- MCP communication and JSON-RPC.
- MCP lifecycle and initialization.
- Tools, Resources, and Prompts.
- Standard input/output (stdio) transport.
- Streamable HTTP transport.
- Connecting multiple MCP servers to an AI application.

#### MCP components

**Tools**

Allow an AI application to perform operations through an MCP server.

Examples:
- Reading files.
- Counting lines.
- Listing directories.
- Performing calculations.
- Checking API status.

**Resources**

Expose contextual information that an AI application can retrieve.

Examples:
- API documentation.
- API endpoint information.
- Structured reference information.

**Prompts**

Provide reusable prompt templates that can be exposed by an MCP server.

Examples:
- Code review prompts.
- Security audit prompts.

#### Practical MCP implementations

Implemented and experimented with:

- A calculator MCP server.
- A file analyzer MCP server.
- File-reading and directory-listing tools.
- Line-counting functionality.
- API status functionality.
- MCP resources for API documentation.
- Reusable MCP prompts.
- Gradio-based MCP integration.

Also configured MCP servers in OpenCode and explored how an AI coding agent discovers and invokes their capabilities.

### 3. Plugins

Explored the plugin architecture and how plugins extend an AI coding agent with additional capabilities.

Topics covered:

- What plugins are.
- Why plugins are useful.
- How plugins extend an agent's existing functionality.
- The relationship between plugins and tools.
- How plugins interact with the agent's execution lifecycle.
- Exploring OpenCode's plugin structure.

Investigated OpenCode's generated `.opencode` directory, including its `node_modules` dependencies and the `@opencode-ai/plugin` package containing JavaScript and TypeScript files.

Also explored how plugin-based functionality can be used to customize and extend an AI coding environment.

### 4. Subagents

Explored the concept of subagents and how an AI agent can delegate specialized tasks to other agents.

Key concepts:

- What subagents are.
- Why task delegation is useful.
- Main agent versus specialized subagent.
- Separating responsibilities between agents.
- How subagents contribute to multi-step workflows.
- Configuring and experimenting with subagents in OpenCode.

The practical work focused on understanding how an AI coding agent can delegate work instead of handling every task through a single agent.

### 5. Hooks

Explored hooks in OpenCode and how they can be used to observe or control agent execution events.

Key concepts:

- What hooks are.
- Event-driven execution.
- Hook lifecycle.
- Monitoring agent activity.
- Intercepting tool execution.
- Blocking potentially dangerous operations.
- Logging agent events for auditing.

#### Practical implementation

Developed and tested hook-related functionality to observe events such as:

- `Stop`
- `BlockedToolUse`

Experimented with intercepting Bash tool execution and blocking potentially destructive commands.

Also examined event information such as:

- Timestamp.
- Platform.
- Event type.
- Tool name.
- Tool arguments.

This helped demonstrate how hooks can provide visibility and control over an AI agent's actions.

### 6. Nano Harness

Implemented a code-first agent harness based on the Nano Harness exercise.

The objective was to understand how an agent loop works internally without relying on a high-level agent framework.

Instead of using a framework to manage the entire agent lifecycle, the harness handles the main execution process directly.

#### Core architecture

The harness follows an iterative execution loop:

1. Send the task and system instructions to the LLM.
2. Receive Python code generated by the model.
3. Extract the executable code.
4. Execute the generated code with access to predefined functions.
5. Capture execution output and errors.
6. Send the observations back to the LLM.
7. Repeat until the agent calls `final_answer()` or reaches the maximum iteration limit.

#### Custom tools implemented

| Function | Purpose |
|---|---|
| `list_dir()` | Lists files and directories |
| `read_file()` | Reads file contents |
| `write_file()` | Writes files when explicitly enabled |
| `exec_cmd()` | Executes permitted terminal commands |
| `web_fetch()` | Retrieves webpage content |
| `hf_search()` | Searches Hugging Face Hub |
| `final_answer()` | Signals that the task is complete |

Additional functionality includes:

- Path validation using `safe_path()`.
- Output truncation using `clip()`.
- Command allowlisting.
- Command execution timeouts.
- Maximum iteration limits.
- Capturing standard output and standard error.
- Restricted built-ins for generated code execution.

#### Groq integration

Initially, the exercise was adapted to use Groq instead of the original Hugging Face inference setup.

Implemented:

- Groq API authentication.
- Environment variable loading through `python-dotenv`.
- OpenAI-compatible client configuration.
- Model selection through `GROQ_MODEL`.
- Groq API communication using the OpenAI Python SDK.
- Hugging Face Hub API integration as a separate capability.

The LLM and the Hugging Face search functionality serve different purposes:

- **Groq:** Generates the Python code and reasons about the task.
- **Hugging Face Hub API:** Retrieves model information.

#### Successful execution

Tested the agent with the following task:

`Search for BERT models on Hugging Face and summarize top 3.`

The agent successfully:

1. Generated Python code.
2. Called `hf_search()` to retrieve BERT models.
3. Sorted the results by download count.
4. Selected the top three models.
5. Generated the final result using `final_answer()`.

Example output:

| Rank | Hugging Face Model | Downloads |
|---|---|---:|
| 1 | `google-bert/bert-base-uncased` | 32,002,728 |
| 2 | `google-bert/bert-base-cased` | 3,266,401 |
| 3 | `google-bert/bert-base-chinese` | 276,753 |

This implementation demonstrates the fundamental mechanics of an agent loop: LLM reasoning, code generation, tool execution, observation feedback, and task completion.

---

## Practical Implementations

The repository contains the following exercises and implementations.

| File | Description |
|---|---|
| `calculator.py` | Calculator functionality and MCP-related experimentation |
| `full_mcp.py` | Combined MCP server implementation with tools, resources, and prompts |
| `gradio_mcp.py` | Gradio and MCP integration experiment |
| `hooksapp.py` | Hook-related implementation and experimentation |
| `nano_harness.py` | Code-first agent harness with Groq and Hugging Face Hub integration |
| `opencode.json` | OpenCode MCP server configuration |
| `AGENTS.md` | Agent-specific project instructions |
| `requirements.txt` | Python project dependencies |
| `.gitignore` | Files and directories excluded from Git |

---

## Repository Structure

```text
context-course/
│
├── .opencode/             # Local OpenCode configuration/dependencies
├── __pycache__/           # Python-generated cache files
├── mcpvenv/               # Python virtual environment
│
├── .env                   # Environment variables and API keys
├── .gitignore
├── AGENTS.md
│
├── calculator.py
├── full_mcp.py
├── gradio_mcp.py
├── hooksapp.py
├── nano_harness.py
│
├── opencode.json
├── requirements.txt
│
└── README.md
```

Note: `.env`, `mcpvenv/`, `__pycache__/`, and `.opencode/` are excluded from version control where appropriate. The directory structure above describes the local development environment; ignored files are not necessarily present in the GitHub repository.

---

## Environment Setup

The implementations were developed using WSL Ubuntu.

### 1. Clone the repository

```bash
git clone https://github.com/Sohailsadeed/context-course.git

cd context-course
```

### 2. Create a virtual environment

```bash
python3 -m venv mcpvenv
```

### 3. Activate the environment

```bash
source mcpvenv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b
HF_TOKEN=your_huggingface_token
```

Use a currently supported Groq model if the configured model is no longer available.

Never commit `.env` or expose API keys in source code.

---

## Running the Implementations

Activate the virtual environment before running the Python scripts.

### Calculator / MCP exercises

```bash
python calculator.py
```

### Full MCP server

```bash
python full_mcp.py
```

### Gradio MCP experiment

```bash
python gradio_mcp.py
```

### Hooks experiment

```bash
python hooksapp.py
```

### Nano Harness

```bash
python nano_harness.py
```

Some scripts are intended to run as MCP servers or through an MCP-compatible host rather than as standalone applications. Follow their respective implementation requirements.

---

## Key Learnings

Through these exercises, I have been developing an understanding of the infrastructure behind modern AI agents.

Some of the most important takeaways:

1. **Agents need more than an LLM:** They require tools, context, execution mechanisms, and feedback loops to interact with their environment.

2. **MCP standardizes external integrations:** MCP provides a structured way for AI applications to communicate with external tools and contextual resources.

3. **Skills and tools serve different purposes:** Skills provide instructions and specialized knowledge, while tools allow agents to perform operations.

4. **Plugins extend agent capabilities:** They provide a mechanism to customize and integrate additional functionality into an existing agent environment.

5. **Subagents enable delegation:** Complex tasks can be divided into smaller responsibilities and assigned to specialized agents.

6. **Hooks provide control and observability:** They allow developers to monitor agent activity and enforce rules around execution.

7. **Agent harnesses expose the underlying mechanics:** Implementing a harness manually makes it easier to understand the relationship between LLM output, tool execution, observations, and task completion.

8. **Execution safety matters:** Generated code must be handled carefully. Restricted built-ins, command allowlists, path validation, and execution limits are useful safeguards, but Python `exec()` is not a secure sandbox.

---

## Learning Progress

The following represents the areas explored and implemented so far, not a claim that every lesson or exercise in the course has been completed.

| Area | Progress |
|---|---|
| Agent Skills | Explored |
| MCP concepts | Studied and implemented |
| MCP server development | Hands-on implementations |
| OpenCode MCP integration | Configured and experimented |
| Plugins | Explored and experimented |
| Subagents | Explored and experimented |
| Hooks | Implemented and tested |
| Nano Harness | Implemented and successfully executed |
| Groq integration | Successfully implemented |
| Hugging Face Hub integration | Successfully implemented |

---

## Final Objective

My goal with this repository is to develop a deeper understanding of how modern AI agent systems are built and operated.

I want to move beyond simply using agent frameworks and understand the underlying mechanisms that make agents work:

- How agents access external tools.
- How context is provided to an LLM.
- How agents execute multi-step tasks.
- How specialized agents collaborate.
- How agent behavior can be monitored and controlled.
- How to build custom agent execution environments.

This repository will continue to evolve as I progress through the Hugging Face Context Course and implement additional concepts.

**Learning by building, experimenting, and understanding the internals of AI agents.**
