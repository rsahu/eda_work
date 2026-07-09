# Design Document

## Overview

This project provides a natural-language interface for data analysis. Users interact through a Jupyter notebook or Python SDK; requests flow through a REST API to an AI agent that orchestrates data and ML tools, backed by an LLM for interpretation and answers.

## Goals

- Load and explore tabular datasets without writing boilerplate code
- Answer analysis questions in natural language (e.g. "What correlates with quality in the wine dataset?")
- Expose the same capabilities over REST, a Python SDK, and MCP

## Architecture

```
Jupyter Notebook
       │
 Python SDK
       │
 REST API (FastAPI)
       │
   AI Agent
       │
  Tool Dispatcher
       │
 ┌───────────────┬──────────────────┐
 │ Pandas        │ Scikit-Learn     │
 │ CSV Loader    │ Sample Datasets  │
 └───────────────┴──────────────────┘
       │
     LLM
       │
 Natural-language analysis
```

### Layer responsibilities

| Layer | Responsibility |
|-------|----------------|
| **Jupyter Notebook** | Interactive exploration; calls the Python SDK or REST API directly |
| **Python SDK** | Thin HTTP client (`client/python_sdk.py`) wrapping the REST API |
| **REST API (FastAPI)** | HTTP endpoints for health checks, dataset loading, and (planned) agent queries |
| **AI Agent** | Accepts natural-language questions, plans tool use, synthesizes LLM responses |
| **Tool Dispatcher** | Routes agent actions to the correct tool implementation |
| **Pandas / Scikit-Learn** | Data manipulation, statistics, and model training |
| **LLM** | Reasoning, tool selection, and natural-language summaries |

## Components

### REST API (`server/api.py`)

- `GET /health` — service health check
- `POST /load/{name}` — load a named dataset; returns row count and column names

### AI Agent (`server/agent.py`)

The agent receives a question, invokes tools via the dispatcher, and returns a natural-language answer. Current implementation is a stub; planned behavior:

1. Parse the user question
2. Select and call tools (load, describe, correlate, train)
3. Pass tool results to the LLM
4. Return a concise analysis

### Tool Dispatcher

Maps agent intents to concrete functions. Planned tools:

| Tool | Description |
|------|-------------|
| `load_dataset` | Load iris, wine, or CSV by name/path |
| `describe` | Summary statistics via Pandas |
| `correlation` | Correlation matrix for numeric columns |
| `train_model` | Train a simple scikit-learn model |

### Datasets (`server/datasets.py`)

- **Sample datasets**: `iris`, `wine` from scikit-learn (returned as Pandas DataFrames)
- **CSV loader** (planned): load arbitrary CSV files from a configured path

### Python SDK (`client/python_sdk.py`)

```python
from client.python_sdk import Client

client = Client(url="http://localhost:8000")
client.load_dataset("iris")
```

### MCP Server (`mcp/server.py`)

Planned MCP exposure of the same tools for IDE and agent integrations:

- `load_dataset`
- `describe`
- `correlation`
- `train_model`

## Data flow

### Dataset load (implemented)

1. Client calls `POST /load/{name}`
2. API delegates to `load_dataset(name)` in `server/datasets.py`
3. Scikit-learn loader returns a Pandas DataFrame
4. API responds with `{rows, columns}`

### Natural-language query (planned)

1. User asks a question in Jupyter or via SDK
2. Request hits `POST /ask` (or similar) on the REST API
3. Agent selects tools based on the question
4. Tool dispatcher runs Pandas/scikit-learn operations
5. Results are sent to the LLM with the original question
6. Agent returns a natural-language analysis

## Dependencies

| Package | Use |
|---------|-----|
| `fastapi`, `uvicorn` | REST API |
| `pandas` | DataFrames and analysis |
| `scikit-learn` | Sample datasets and models |
| `httpx` | Python SDK HTTP client |
| `openai` | LLM integration (planned) |
| `mcp` | MCP server (planned) |

## Future work

- [ ] Wire agent to LLM with tool-calling
- [ ] Implement `describe`, `correlation`, `train_model` tools
- [ ] Add CSV file loading
- [ ] Add `POST /ask` endpoint for natural-language queries
- [ ] Complete MCP server with tool definitions
- [ ] Example Jupyter notebook
