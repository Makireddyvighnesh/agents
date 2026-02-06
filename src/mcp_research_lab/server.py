from __future__ import annotations

from mcp.server.fastmcp import FastMCP

from mcp_research_lab import tools


mcp = FastMCP("MCP Research Lab")


@mcp.tool()
def create_project(name: str, goal: str, domain: str, constraints: str) -> dict:
    """Create a new research project in the lab."""
    return tools.create_project(name=name, goal=goal, domain=domain, constraints=constraints)


@mcp.tool()
def add_artifact(project_id: str, kind: str, content: str) -> dict:
    """Attach a research artifact (notes, paper snippet, idea) to a project."""
    return tools.add_artifact(project_id=project_id, kind=kind, content=content)


@mcp.tool()
def generate_research_brief(project_id: str) -> dict:
    """Generate a concise research brief based on current project info."""
    return tools.generate_research_brief(project_id=project_id)


@mcp.tool()
def generate_reproduction_checklist(project_id: str) -> dict:
    """Create a reproducibility checklist for the project."""
    return tools.generate_reproduction_checklist(project_id=project_id)


@mcp.tool()
def propose_tooling_stack(project_id: str) -> dict:
    """Recommend a tooling stack for experiments, data, and serving."""
    return tools.propose_tooling_stack(project_id=project_id)


@mcp.tool()
def generate_debug_protocol(project_id: str) -> dict:
    """Generate a debugging protocol to validate experiments."""
    return tools.generate_debug_protocol(project_id=project_id)


def run() -> None:
    """Run the MCP server."""
    mcp.run()


if __name__ == "__main__":
    run()
