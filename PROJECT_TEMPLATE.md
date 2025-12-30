# Agentic Project Template Guide

This guide provides a step-by-step template for creating a new agentic project that adheres to the best practices established in this research studio project.

## Table of Contents

1. [Project Setup](#project-setup)
2. [Project Structure](#project-structure)
3. [Dependencies Configuration](#dependencies-configuration)
4. [Agent Architecture](#agent-architecture)
5. [Configuration Management](#configuration-management)
6. [Code Quality Setup](#code-quality-setup)
7. [Testing Setup](#testing-setup)
8. [Git Hooks](#git-hooks)
9. [Documentation](#documentation)

## Project Setup

### 1. Initialize Project Directory

```bash
mkdir your_agentic_project
cd your_agentic_project
```

### 2. Initialize Git Repository

```bash
git init
```

### 3. Create Basic Directory Structure

```bash
mkdir -p your_project_agents/{agent_name_1,agent_name_2}
mkdir -p tools
mkdir -p tests
mkdir -p scripts
```

## Project Structure

Create the following directory structure:

```
your_agentic_project/
├── your_project_agents/          # Main agents package
│   ├── __init__.py
│   ├── agent.py                  # Root agent definition
│   ├── prompt.md                  # Root agent instructions
│   ├── config.py                  # Shared configuration (LiteLLM, etc.)
│   ├── agent_name_1/              # Individual agent
│   │   ├── __init__.py
│   │   ├── agent.py
│   │   ├── prompt.md
│   │   └── tools.py               # Agent-specific tools (optional)
│   └── agent_name_2/
│       ├── __init__.py
│       ├── agent.py
│       └── prompt.md
├── tools/                         # Shared tools
│   ├── __init__.py
│   └── common.py
├── tests/                         # Test suite
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_agents.py
│   └── test_tools.py
├── scripts/                       # Utility scripts
│   └── pre-commit                 # Git hook
├── main.py                        # Entry point
├── pyproject.toml                 # Project configuration
├── README.md                      # Project documentation
└── .env.example                   # Environment variables template
```

## Dependencies Configuration

### 1. Create `pyproject.toml`

```toml
[project]
name = "your-agentic-project"
version = "0.1.0"
description = "Your project description"
readme = "README.md"
requires-python = ">=3.10"
# Core dependencies for running the agents
dependencies = [
    "google-adk>=1.21.0",         # Latest 2025 version of the Agent Development Kit
    "google-genai>=1.56.0",      # New unified Google Gen AI SDK
    "python-dotenv>=1.0.1",      # For managing your GOOGLE_API_KEY
    "pydantic>=2.10.0",          # For robust data validation between agents
    "litellm>=1.0.0",            # LiteLLM proxy support for LLM routing
]

[project.optional-dependencies]
# Development and testing tools
dev = [
    "pytest>=8.3.0",             # Standard testing framework
    "pytest-asyncio>=0.24.0",     # Required for testing async ADK tools
    "pytest-mock>=3.14.0",        # For mocking LLM responses in CI/CD
    "ruff>=0.8.0",               # Lightning-fast linting and formatting
    "mypy>=1.13.0",              # Static type checking
]

[tool.uv]
managed = true
package = false

[tool.pytest.ini_options]
asyncio_mode = "auto"
testpaths = ["tests"]
python_files = "test_*.py"

[tool.ruff]
line-length = 88
target-version = "py310"

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"
```

### 2. Install Dependencies

```bash
uv sync
```

### 3. Create `.env.example`

```bash
# Google API Configuration
GOOGLE_API_KEY=your_google_api_key_here

# LiteLLM Proxy Configuration (if using)
LITELLM_PROXY_API_BASE=https://your-proxy-url.com
LITELLM_PROXY_GEMINI_API_KEY=your_proxy_api_key_here
```

## Configuration Management

### 1. Create `your_project_agents/config.py`

```python
import os
import litellm
from google.adk.models.lite_llm import LiteLlm

# Configure LiteLLM proxy settings - this is required for ADK to use LiteLLM models
litellm.use_litellm_proxy = True

# Create ADK's LiteLLM model wrapper with proxy configuration
lite_llm_model = LiteLlm(
    model="your-model-name",  # e.g., "ai-studio-gemini-2.5-flash"
    api_base=os.getenv("LITELLM_PROXY_API_BASE"),
    api_key=os.getenv("LITELLM_PROXY_GEMINI_API_KEY")
)
```

**Note**: If not using LiteLLM proxy, use a standard model string:
```python
# For standard Google models
model = "gemini-2.0-flash"
```

## Agent Architecture

### 1. Create Root Agent (`your_project_agents/agent.py`)

```python
from pathlib import Path
from google.adk.agents import LlmAgent
from your_project_agents.agent_name_1.agent import agent_name_1_agent
from your_project_agents.agent_name_2.agent import agent_name_2_agent
from your_project_agents.config import lite_llm_model

# Load instructions
PROMPT_PATH = Path(__file__).parent / "prompt.md"
with open(PROMPT_PATH, "r") as f:
    root_instructions = f.read()

root_agent = LlmAgent(
    name="RootAgent",
    model=lite_llm_model,
    instruction=root_instructions,
    sub_agents=[agent_name_1_agent, agent_name_2_agent]
)
```

### 2. Create Root Agent Instructions (`your_project_agents/prompt.md`)

```markdown
# ROLE
You are the RootAgent coordinating a team of specialized agents.

# CAPABILITIES
When greeted or asked about capabilities, explain that you coordinate:
- **Agent Name 1**: Description of what this agent does
- **Agent Name 2**: Description of what this agent does

# WORKFLOW
You coordinate the workflow: when a task is requested, you delegate appropriately.

# RESPONSE GUIDELINES
- For greetings or capability questions, provide a clear explanation
- For task requests, coordinate the team to complete the task
```

### 3. Create Individual Agent (`your_project_agents/agent_name_1/agent.py`)

```python
from pathlib import Path
from google.adk.agents import LlmAgent
from tools import STANDARD_TOOLKIT
from your_project_agents.config import lite_llm_model
# Import agent-specific tools if needed
# from .tools import custom_tool

# Load instructions
PROMPT_PATH = Path(__file__).parent / "prompt.md"
with open(PROMPT_PATH, "r") as f:
    agent_instructions = f.read()

agent_name_1_agent = LlmAgent(
    name="AgentName1",
    model=lite_llm_model,
    instruction=agent_instructions,
    tools=STANDARD_TOOLKIT,  # Add custom tools: + [custom_tool]
    description="Brief description of what this agent does."
)
```

### 4. Create Agent Instructions (`your_project_agents/agent_name_1/prompt.md`)

```markdown
# ROLE
You are a [Role Name].

# OBJECTIVE
Your primary task is to [describe main objective].

# STYLE GUIDELINES
- **Tone:** [Professional/Casual/etc.]
- **Structure:** [How to structure responses]
- **Clarity:** [Clarity requirements]

# CONSTRAINTS
- [Constraint 1]
- [Constraint 2]
- Use the `log_event` tool to record important actions.
```

### 5. Create Agent Package `__init__.py` Files

**`your_project_agents/__init__.py`**:
```python
# Agents package
```

**`your_project_agents/agent_name_1/__init__.py`**:
```python
# Agent Name 1 package
```

## Shared Tools

### 1. Create `tools/common.py`

```python
import logging
from logging.handlers import RotatingFileHandler
from datetime import datetime

# Centralized Logger Setup
log_file = 'agents.log'
handler = RotatingFileHandler(log_file, maxBytes=5*1024*1024, backupCount=3)
handler.setFormatter(logging.Formatter('%(asctime)s | %(name)s | %(message)s'))
logger = logging.getLogger("Studio")
logger.setLevel(logging.INFO)
logger.addHandler(handler)

async def log_event(agent: str, event: str, detail: str):
    """Logs agent actions to a central file."""
    logger.info(f"{agent:10} | [{event}] {detail}")
    return "Logged."

async def web_search(query: str):
    """Standard search tool."""
    return [f"Search results for {query}"]

async def get_current_time():
    """Returns the current time in ISO format."""
    return datetime.now().isoformat()
```

### 2. Create `tools/__init__.py`

```python
from .common import web_search, log_event
STANDARD_TOOLKIT = [web_search, log_event]
```

## Testing Setup

### 1. Create `tests/conftest.py`

```python
import pytest
from unittest.mock import MagicMock

@pytest.fixture(scope="function")
def event_loop():
    """Create an instance of the default event loop for the test session."""
    import asyncio
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()

@pytest.fixture
def mock_runner(mocker):
    """Create a mock runner for testing."""
    mock_event = MagicMock()
    mock_event.is_final_response.return_value = True
    mock_event.content.parts = [MagicMock(text="Mocked Agent Response")]
    
    mock_runner_instance = MagicMock()
    async def mock_run_async(*args, **kwargs):
        yield mock_event
    mock_runner_instance.run_async = mock_run_async
    
    mocker.patch('google.adk.runners.Runner', return_value=mock_runner_instance)
    return mock_runner_instance
```

### 2. Create `tests/test_agents.py`

```python
import pytest
from unittest.mock import MagicMock
from your_project_agents.agent import root_agent

@pytest.mark.asyncio
async def test_root_agent_initialization(mocker):
    """Verify the Root Agent can be initialized and 'run' without errors."""
    # Create a mock event
    mock_event = MagicMock()
    mock_event.is_final_response.return_value = True
    mock_event.content.parts = [MagicMock(text="Mocked Agent Response")]
    
    # Create a mock runner instance
    mock_runner_instance = MagicMock()
    async def mock_run_async(*args, **kwargs):
        yield mock_event
    mock_runner_instance.run_async = mock_run_async
    
    # Patch Runner before importing
    mocker.patch('google.adk.runners.Runner', return_value=mock_runner_instance)
    
    from google.adk.runners import Runner
    runner = Runner(agent=root_agent)
    responses = []
    async for event in runner.run_async("Test query"):
        if event.is_final_response():
            responses.append(event.content.parts[0].text)
    
    assert len(responses) > 0
    assert responses[0] == "Mocked Agent Response"
```

## Code Quality Setup

### 1. Create `scripts/pre-commit`

Copy the pre-commit hook from this project:

```bash
cp /path/to/research_studio/scripts/pre-commit scripts/pre-commit
chmod +x scripts/pre-commit
```

Or create it manually following the pattern in this project.

### 2. Install Git Hook

```bash
cp scripts/pre-commit .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## Entry Point

### Create `main.py`

```python
import asyncio
from dotenv import load_dotenv
from google.adk.runners import Runner
from your_project_agents.agent import root_agent

# Load environment variables from .env file
load_dotenv()

async def main():
    runner = Runner(agent=root_agent)
    async for event in runner.run_async("Your query here"):
        if event.is_final_response():
            print(event.content.parts[0].text)

if __name__ == "__main__":
    asyncio.run(main())
```

## Documentation

### 1. Create `README.md`

Include:
- Project overview
- Features
- Installation instructions
- Usage examples
- Development setup
- Code quality guidelines
- Git hooks documentation

### 2. Document Agent Architecture

In your README, include:
- Agent hierarchy diagram
- Workflow description
- Tool descriptions
- Configuration options

## Best Practices Checklist

- [ ] Use separate `prompt.md` files for agent instructions (not inline strings)
- [ ] Share model configuration via `config.py`
- [ ] Use consistent naming: `your_project_agents/` for agents package
- [ ] Implement shared tools in `tools/common.py`
- [ ] Create comprehensive tests in `tests/`
- [ ] Set up git hooks for code quality
- [ ] Document all agents and their capabilities
- [ ] Use environment variables for configuration
- [ ] Follow the agent hierarchy pattern (root agent with sub-agents)
- [ ] Use logging for agent actions
- [ ] Keep instructions in markdown files for easy editing

## Quick Start Commands

```bash
# 1. Create project structure
mkdir -p your_project_agents/{agent1,agent2} tools tests scripts

# 2. Initialize project
uv init
# Edit pyproject.toml with dependencies

# 3. Install dependencies
uv sync

# 4. Create configuration files
# - .env (copy from .env.example)
# - config.py
# - agent files

# 5. Set up git hooks
cp scripts/pre-commit .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit

# 6. Run tests
uv run pytest

# 7. Test the agent
uv run python main.py
```

## Additional Resources

- [Google ADK Documentation](https://google.github.io/adk-docs/)
- [LiteLLM Documentation](https://docs.litellm.ai/)
- [Ruff Documentation](https://docs.astral.sh/ruff/)
- [Pytest Documentation](https://docs.pytest.org/)

---

**Note**: Replace all instances of `your_project_agents`, `your_agentic_project`, `agent_name_1`, etc. with your actual project and agent names.

