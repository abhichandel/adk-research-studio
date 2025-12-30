import logging
from logging.handlers import RotatingFileHandler
from datetime import datetime

# Centralized Logger Setup
log_file = "agents.log"
handler = RotatingFileHandler(log_file, maxBytes=5 * 1024 * 1024, backupCount=3)
handler.setFormatter(logging.Formatter("%(asctime)s | %(name)s | %(message)s"))
logger = logging.getLogger("Studio")
logger.setLevel(logging.INFO)
logger.addHandler(handler)


async def log_event(agent: str, event: str, detail: str):
    """Logs agent actions to a central file."""
    logger.info(f"{agent:10} | [{event}] {detail}")
    return "Logged."


async def web_search(query: str):
    """Standard search tool."""
    return [f"Global info: Results for {query}"]


async def get_current_time():
    """Returns the current time in ISO format."""
    return datetime.now().isoformat()
