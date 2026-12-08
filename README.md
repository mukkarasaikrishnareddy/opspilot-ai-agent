# OpsPilot – Local AI Operations Agent

OpsPilot is a local-first AI operations assistant designed to explore how Large Language Models (LLMs), Python tools, and agent orchestration frameworks can work together to assist with infrastructure monitoring and troubleshooting.

The project currently uses a locally hosted Qwen model through Ollama, with Python-based health-check tools and LangGraph for agent workflow orchestration.

## Current Features

- **Local LLM Integration:** Runs Qwen 2.5 3B locally using Ollama.
- **Python Tool Calling:** Allows the LLM to request predefined Python functions.
- **Service Health Checks:** Checks simulated service health, CPU usage, and memory usage.
- **LangGraph Workflow:** Uses StateGraph to manage agent execution.
- **Conditional Routing:** Uses `tools_condition` to determine whether a tool should execute.
- **Conversation State:** Uses MessagesState to maintain messages and tool results.
- **Direct LLM Responses:** Answers general questions without unnecessarily invoking tools.
- **Manual Agent Implementation:** Includes a manually implemented tool-calling workflow for comparison with LangGraph.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Ollama | Local LLM runtime |
| Qwen 2.5 3B | Language model |
| LangChain | LLM and tool integration |
| LangGraph | Agent workflow orchestration |
| FastAPI | API foundation |
| Pytest | Testing |

## Project Structure

```text
opspilot-ai-agent/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── tools.py
│   ├── llm.py
│   ├── agent.py
│   └── graph_agent.py
│
├── tests/
│   └── test_tools.py
│
├── test_llm.py
├── test_agent.py
├── test_graph_agent.py
│
├── requirements.txt
├── Dockerfile
├── .dockerignore
└── README.md
```

## Architecture

### Current LangGraph Workflow

```text
                User Request
                     |
                     v
                Agent Node
                 (Qwen LLM)
                     |
                     v
              tools_condition
                /        \
               /          \
        Tool Required    No Tool
             |              |
             v              v
         Tool Node          END
             |
             v
       Python Function
             |
             v
        Tool Result
             |
             v
         Agent Node
             |
             v
        Final Response
```

### Main Components

**1. Local LLM – Ollama**

Ollama runs the Qwen 2.5 3B model locally and provides the interface through which the application communicates with the LLM.

**2. Tool Registry – `app/tools.py`**

Contains predefined Python functions that the agent can use.

Currently implemented:
- `check_service_health()`

**3. Manual Agent – `app/agent.py`**

Demonstrates how to implement the tool-calling cycle manually using Python and the Ollama API.

**4. LangGraph Agent – `app/graph_agent.py`**

Implements the same basic workflow using:
- `ChatOllama`
- `StateGraph`
- `MessagesState`
- `ToolNode`
- `tools_condition`

## Current Test Scenarios

| Test scenario | Expected behaviour | Status |
|---|---|---|
| Check demo-worker health | Calls health-check tool | Passed |
| Ask a Kubernetes question | Responds without calling the tool | Passed |
| Unknown service | Returns an error from the health-check function | Covered by the underlying tool test |

## Running the Project

### Prerequisites

- Python
- Ollama
- Qwen 2.5 3B model
- Required Python packages

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd opspilot-ai-agent
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```cmd
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

Ensure `requirements.txt` includes:

```text
fastapi
uvicorn[standard]
pytest
httpx
langgraph
langchain-ollama
```

### 4. Download the local model

```bash
ollama pull qwen2.5:3b
```

### 5. Run the LangGraph agent

Ensure Ollama is running and the model is available.

```bash
python test_graph_agent.py
```

## Current Limitations

- Service health information is currently simulated using predefined Python data.
- Prometheus integration is not yet implemented.
- Kubernetes monitoring and inspection tools are not yet implemented.
- No autonomous remediation functionality is implemented.
- No persistent incident history or audit database is implemented.
- Authentication and role-based access control are not yet implemented.

## Development Roadmap

- [x] Set up the Python project structure.
- [x] Create initial FastAPI endpoints.
- [x] Implement simulated service health-check tools.
- [x] Integrate a local LLM using Ollama.
- [x] Implement manual LLM tool calling.
- [x] Build a LangGraph agent workflow.
- [x] Test tool execution and direct-response scenarios.
- [ ] Integrate Prometheus for real infrastructure metrics.
- [ ] Implement Kubernetes inspection tools.
- [ ] Add pod, event, and log analysis.
- [ ] Implement AI-assisted incident diagnosis.
- [ ] Introduce approval-controlled remediation.
- [ ] Add structured audit logging.
- [ ] Add monitoring dashboards and comprehensive tests.

## Project Goal

The long-term goal is to develop OpsPilot into a local-first AI SRE assistant capable of inspecting infrastructure, analysing operational incidents, recommending corrective actions, and eventually executing approved remediation workflows.

The project prioritises controlled tool execution, human approval for disruptive actions, and transparent operational decisions.

**Project Status:** Early development – LangGraph agent foundation completed.