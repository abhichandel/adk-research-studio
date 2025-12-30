# Research Studio ADK

A modular multi-agent research studio built with Google's Agent Development Kit (ADK) and Gemini 2.0 Flash. This project implements a collaborative agent system where specialized agents work together to conduct research and produce structured reports.

## Overview

Research Studio ADK uses a hierarchical agent architecture:
- **ChiefEditor** (Root Agent): Coordinates the research workflow and delegates tasks to specialized sub-agents
- **Researcher Agent**: Conducts research using web search and deep scraping tools
- **Writer Agent**: Synthesizes research findings into professional, structured reports

## Features

- 🤖 **Multi-Agent Architecture**: Coordinated agents working together on research tasks
- 🔍 **Research Capabilities**: Web search and deep scraping tools for comprehensive information gathering
- 📝 **Document Generation**: Automated creation of structured, executive-level reports
- 📊 **Logging**: Centralized logging system for tracking agent activities
- 🧪 **Test Suite**: Comprehensive tests for agents and tools
- ⚡ **Modern Stack**: Built with Google ADK 1.21.0+ and Gemini 2.0 Flash

## Project Structure

```
research_studio/
├── research_studio_agents/      # Agent definitions
│   ├── agent.py                 # Root agent (ChiefEditor)
│   ├── researcher/              # Researcher agent
│   │   ├── agent.py
│   │   ├── prompt.md
│   │   └── tools.py             # Deep scraping tool
│   └── writer/                  # Writer agent
│       ├── agent.py
│       └── prompt.md
├── tools/                        # Shared tools
│   ├── __init__.py
│   └── common.py                # Standard toolkit (web_search, log_event)
├── tests/                        # Test suite
│   ├── test_agents.py
│   └── test_tools.py
├── main.py                       # Entry point
├── pyproject.toml               # Project configuration
└── README.md
```

## Prerequisites

- Python 3.10 or higher
- [uv](https://github.com/astral-sh/uv) package manager
- Google API Key with access to Gemini models

## Installation

1. **Clone the repository** (if applicable) or navigate to the project directory

2. **Install dependencies using uv**:
   ```bash
   uv sync
   ```

3. **Set up environment variables**:
   Copy the example environment file and fill in your values:
   ```bash
   cp env.example .env
   ```
   
   Then edit `.env` and add your API keys:
   ```bash
   GOOGLE_API_KEY=your_api_key_here
   LITELLM_PROXY_API_BASE=https://your-proxy-url.com
   LITELLM_PROXY_GEMINI_API_KEY=your_proxy_api_key_here
   ```
   
   **Note**: The `.env` file is git-ignored and will not be committed. Use `.env.example` as a template.

## Usage

### Running the Research Studio

Execute the main script to start a research task:

```bash
uv run python main.py
```

The default example queries "Research AI 2025". You can modify the query in `main.py`:

```python
async for event in runner.run_async("Your research query here"):
```

### Using ADK Web Interface

You can also use the ADK web interface for interactive agent management:

```bash
adk web
```

The ADK web interface will automatically discover the `root_agent` defined in `research_studio_agents/agent.py`. This will:
- Start a local API server that serves your agents
- Open the ADK web interface in your default browser at `http://localhost:8000`
- Allow you to interact with your agents through a user-friendly graphical interface

### Using ADK API Server

You can run the project as an API server (similar to the web interface but without the UI):

```bash
adk api
```

This command starts the ADK API server that exposes your agents via REST API endpoints. The API server will:
- Start on `http://localhost:8000` (or the configured port)
- Automatically discover the `root_agent` defined in `research_studio_agents/agent.py`
- Provide REST API endpoints for interacting with your agents programmatically

**Swagger UI**: Once the API server is running, you can access the interactive Swagger UI documentation at:
```
http://localhost:8000/docs
```

The Swagger UI provides:
- Interactive API documentation
- Ability to test endpoints directly from the browser
- Schema definitions for request/response models
- Try-it-out functionality for all available endpoints

**API Endpoints** (typical ADK API structure):
- `GET /agents` - List available agents
- `POST /agents/{agent_name}/run` - Execute an agent with a query
- `GET /health` - Health check endpoint
- `GET /docs` - Swagger UI documentation
- `GET /openapi.json` - OpenAPI specification in JSON format

You can interact with the API using curl, HTTP clients, or integrate it into your applications:

```bash
# Example: Run the root agent via API
curl -X POST http://localhost:8000/agents/ChiefEditor/run \
  -H "Content-Type: application/json" \
  -d '{"query": "Research AI 2025"}'
```

**Note**: Make sure you have the ADK CLI installed. If not, install it globally:
```bash
npm install -g @iqai/adk-cli
```

**Troubleshooting Swagger UI**: If you encounter a "Failed to load API definition" error when accessing the Swagger UI, it may be due to a FastAPI version conflict. In some ADK versions, downgrading FastAPI to version 0.115.0 resolves this issue:
```bash
pip install fastapi==0.115.0
```

### Customizing Agents

#### Researcher Agent
The researcher agent is configured in `research_studio_agents/researcher/agent.py`. It uses:
- **Tools**: Standard toolkit (web_search, log_event) + deep_scrape
- **Model**: gemini-2.0-flash
- **Instructions**: Defined in `research_studio_agents/researcher/prompt.md`

#### Writer Agent
The writer agent is configured in `research_studio_agents/writer/agent.py`. It uses:
- **Tools**: Standard toolkit (web_search, log_event)
- **Model**: gemini-2.0-flash
- **Instructions**: Defined in `research_studio_agents/writer/prompt.md`

## Development

### Running Tests

```bash
uv run pytest
```

### Code Quality

The project uses:
- **Ruff**: For linting and formatting (line length: 88)
- **MyPy**: For static type checking
- **Pytest**: For testing with async support

Run linting:
```bash
uv run ruff check .
```

Format code:
```bash
uv run ruff format .
```

### Git Hooks

A pre-commit hook is available to automatically run code quality checks before each commit. The hook runs:
- **Ruff linting** - Checks for code quality issues
- **Ruff format check** - Ensures code is properly formatted
- **MyPy type checking** - Validates type annotations (warnings only, non-blocking)

**Installation:**
```bash
cp scripts/pre-commit .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

The hook will automatically run on every commit and prevent commits if:
- Ruff linting finds errors
- Code is not properly formatted

To bypass the hook (not recommended), use:
```bash
git commit --no-verify
```

### Adding New Tools

1. Add tool functions to `tools/common.py` or create agent-specific tools
2. Import and include tools in agent definitions
3. Update tests in `tests/test_tools.py`

### Adding New Agents

1. Create a new directory under `research_studio_agents/`
2. Create `agent.py` with your agent definition
3. Create `prompt.md` with agent instructions
4. Add the agent to `root_agent`'s `sub_agents` list in `research_studio_agents/agent.py`

## Dependencies

### Core Dependencies
- `google-adk>=1.21.0`: Google Agent Development Kit
- `google-genai>=1.56.0`: Unified Google Gen AI SDK
- `python-dotenv>=1.0.1`: Environment variable management
- `pydantic>=2.10.0`: Data validation

### Development Dependencies
- `pytest>=8.3.0`: Testing framework
- `pytest-asyncio>=0.24.0`: Async test support
- `pytest-mock>=3.14.0`: Mocking utilities
- `ruff>=0.8.0`: Linting and formatting
- `mypy>=1.13.0`: Type checking

## Logging

Agent activities are logged to `agents.log` with the following format:
```
timestamp | agent_name | [event] detail
```

The log file rotates when it reaches 5MB, keeping up to 3 backup files.

## Architecture

### Agent Hierarchy

```
ChiefEditor (Root Agent)
├── Researcher Agent
│   ├── Tools: web_search, log_event, deep_scrape
│   └── Role: Fact-finding and research
└── Writer Agent
    ├── Tools: web_search, log_event
    └── Role: Report synthesis and documentation
```

### Workflow

1. User submits a research query
2. ChiefEditor receives the query and coordinates the workflow
3. Researcher Agent conducts research using available tools
4. Writer Agent synthesizes findings into a structured report
5. Final report is returned to the user

## Contributing

1. Follow the existing code style (Ruff formatting)
2. Add tests for new features
3. Update documentation as needed
4. Ensure all tests pass before submitting

## License

[Add your license here]

## Version

Current version: 0.1.0

## Support

For issues and questions, please [create an issue](link-to-issues) or refer to the [Google ADK documentation](https://google.github.io/adk-docs/).

