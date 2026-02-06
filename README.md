# MCP Research Lab

MCP Research Lab is a **research-to-implementation copilot** that turns paper notes, bug reports, and tool constraints into a structured plan you can execute. It ships a Model Context Protocol (MCP) server with opinionated tools for:

- Research synthesis (turn notes into a clear brief)
- Experiment planning and risk tracking
- Tooling selection and debugging protocols
- Implementation checklists (from papers or technical docs)

It is designed for _people who don’t have a project idea yet_: give it a domain (e.g., “bug triage for AI agents”) and it will propose a unique project direction, with a reproducible plan and a tool stack recommendation.

## Why this is unique

Most research assistants summarize papers. **MCP Research Lab goes one step further** and generates _actionable plans_:

- A reproducibility checklist
- A “tool usage playbook” for the implementation phase
- A debugging protocol that pairs hypotheses with verification steps

## Quickstart

### 1) Install dependencies

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

### 2) Set DeepSeek credentials

```bash
export DEEPSEEK_API_KEY="your-key"
# Optional: change if you use a proxy or different endpoint
export DEEPSEEK_BASE_URL="https://api.deepseek.com"
```

### 3) Run the MCP server

```bash
mcp-research-lab
```

### 4) Run the LangChain agent demo

```bash
python examples/run_agent.py
```

## Example usage

Use the `create_project` tool with a rough domain and let the lab generate the plan:

```python
from mcp_research_lab.agent import run_demo

run_demo(
    "Build a debugging copilot for research code that flags weak experiment design"
)
```

The agent will:
- Create a project
- Produce a research brief
- Generate a reproduction checklist
- Propose a tooling stack
- Output a debugging protocol

## Project layout

```
src/mcp_research_lab/
  agent.py   # LangChain + DeepSeek orchestration
  server.py  # MCP server + tools
  tools.py   # Research planning tools
examples/
  run_agent.py
```

## Roadmap ideas

- Paper ingestion from arXiv + automatic bibliography
- GitHub issue triage with experiment templates
- Automatic tooling installer for reproducibility

---

If you want to extend this to a team workflow, add storage via Postgres and integrate your CI for automatic experiment execution.
