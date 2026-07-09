# Simple AI Agent Starter

A starter project for natural-language data analysis. Ask questions in plain English; an AI agent loads datasets, runs analysis tools, and returns insights.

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

The same tool surface is also exposed via an MCP server for use from Cursor and other MCP clients.

## Quick start

```bash
# Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Start the API server
uvicorn server.api:app --reload
```

If `python3 -m venv` fails (missing `python3-venv`), use [uv](https://docs.astral.sh/uv/):

```bash
uv venv .venv
source .venv/bin/activate
uv pip install -r requirements.txt
uvicorn server.api:app --reload
```

```python
from client.python_sdk import Client

client = Client()
client.load_dataset("iris")  # {"rows": 150, "columns": [...]}
```

## Project structure

| Path | Role |
|------|------|
| `server/api.py` | FastAPI REST API |
| `server/agent.py` | AI agent and tool dispatcher |
| `server/datasets.py` | Dataset loading (scikit-learn samples) |
| `client/python_sdk.py` | Python client for the REST API |
| `mcp/server.py` | MCP server (planned) |

## Documentation

See [docs/DESIGN.md](docs/DESIGN.md) for architecture, components, and planned features.
