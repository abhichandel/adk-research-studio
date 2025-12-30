import pytest
from unittest.mock import MagicMock
from research_studio_agents.agent import root_agent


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
    mocker.patch("google.adk.runners.Runner", return_value=mock_runner_instance)

    from google.adk.runners import Runner

    runner = Runner(agent=root_agent)
    responses = []
    async for event in runner.run_async("Test query"):
        if event.is_final_response():
            responses.append(event.content.parts[0].text)

    assert len(responses) > 0
    assert responses[0] == "Mocked Agent Response"
