from __future__ import annotations

import os
from typing import Dict

from langchain_openai import ChatOpenAI

from mcp_research_lab import tools


def build_llm() -> ChatOpenAI:
    base_url = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com")
    api_key = os.getenv("DEEPSEEK_API_KEY")
    if not api_key:
        raise ValueError("DEEPSEEK_API_KEY is required for the LangChain demo.")

    return ChatOpenAI(
        model="deepseek-chat",
        api_key=api_key,
        base_url=base_url,
        temperature=0.2,
    )


def propose_project_idea(user_prompt: str) -> str:
    llm = build_llm()
    prompt = (
        "You are a research product designer. Propose a unique, practical project idea "
        "that uses MCP tools, includes research + debugging workflows, and is grounded "
        "in real user pain points. Keep it under 120 words.\n"
        f"User prompt: {user_prompt}"
    )
    return llm.invoke(prompt).content


def run_demo(user_prompt: str) -> Dict[str, object]:
    idea = propose_project_idea(user_prompt)
    project = tools.create_project(
        name="MCP Research Lab Project",
        goal=idea,
        domain="Research-to-Implementation",
        constraints="Must be reproducible, have a clear evaluation metric, and include debugging steps.",
    )
    project_id = project["project_id"]
    tools.add_artifact(project_id, "idea", idea)

    return {
        "idea": idea,
        "project_id": project_id,
        "research_brief": tools.generate_research_brief(project_id),
        "reproduction_checklist": tools.generate_reproduction_checklist(project_id),
        "tooling_stack": tools.propose_tooling_stack(project_id),
        "debug_protocol": tools.generate_debug_protocol(project_id),
    }
