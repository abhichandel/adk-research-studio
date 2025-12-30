import pytest
from tools.common import web_search, get_current_time


@pytest.mark.asyncio
async def test_web_search_returns_list():
    results = await web_search("AI")
    assert isinstance(results, list)
    assert "Global info" in results[0]


@pytest.mark.asyncio
async def test_get_current_time_format():
    time_str = await get_current_time()
    # Basic check for YYYY-MM-DD format
    assert len(time_str) >= 10
    assert "-" in time_str
