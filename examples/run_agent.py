from __future__ import annotations

import json

from mcp_research_lab.agent import run_demo


if __name__ == "__main__":
    result = run_demo(
        "I want a project that helps researchers debug ML experiment setups faster."
    )
    print(json.dumps(result, indent=2))
