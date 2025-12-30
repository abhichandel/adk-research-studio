import pytest
import asyncio
import sys
from pathlib import Path
from unittest.mock import MagicMock

# Add project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))


@pytest.fixture(scope="session")
def event_loop():
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture
def mock_runner(mocker):
    """Mocks the ADK Runner to prevent real LLM calls during tests."""

    # Mock the Runner class to avoid requiring session_service
    async def mock_run_async(*args, **kwargs):
        mock_event = MagicMock()
        mock_event.is_final_response.return_value = True
        mock_event.content.parts = [MagicMock(text="Mocked Agent Response")]
        yield mock_event

    mock_runner_instance = MagicMock()
    mock_runner_instance.run_async = mock_run_async
    mocker.patch("google.adk.runners.Runner", return_value=mock_runner_instance)
    return mock_runner_instance
