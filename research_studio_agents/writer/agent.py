from pathlib import Path
from google.adk.agents import LlmAgent
from tools import STANDARD_TOOLKIT
from research_studio_agents.config import lite_llm_model

# Load instructions
PROMPT_PATH = Path(__file__).parent / "prompt.md"
with open(PROMPT_PATH, "r") as f:
    writer_instructions = f.read()

# The Writer uses Standard Tools (Logging) but no specialist tools usually
# as its primary tool is its own reasoning capability.
writer_agent = LlmAgent(
    name="Writer",
    model=lite_llm_model,
    instruction=writer_instructions,
    tools=STANDARD_TOOLKIT,
    description="Specialist in synthesizing research into structured reports and summaries.",
)
