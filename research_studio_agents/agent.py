from pathlib import Path
from google.adk.agents import LlmAgent
from research_studio_agents.researcher.agent import researcher_agent
from research_studio_agents.writer.agent import writer_agent
from research_studio_agents.config import lite_llm_model

# Load instructions
PROMPT_PATH = Path(__file__).parent / "prompt.md"
with open(PROMPT_PATH, "r") as f:
    root_instructions = f.read()

root_agent = LlmAgent(
    name="ChiefEditor",
    model=lite_llm_model,
    instruction=root_instructions,
    sub_agents=[researcher_agent, writer_agent],
)
