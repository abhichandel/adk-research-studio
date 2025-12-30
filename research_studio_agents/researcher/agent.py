from pathlib import Path
from google.adk.agents import LlmAgent
from tools import STANDARD_TOOLKIT
from .tools import deep_scrape
from research_studio_agents.config import lite_llm_model

with open(Path(__file__).parent / "prompt.md") as f:
    instr = f.read()

researcher_agent = LlmAgent(
    name="Researcher",
    model=lite_llm_model,
    instruction=instr,
    tools=STANDARD_TOOLKIT + [deep_scrape],
)
