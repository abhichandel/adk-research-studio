import asyncio
from dotenv import load_dotenv
from google.adk.runners import Runner
from research_studio_agents.agent import root_agent

# Load environment variables from .env file
load_dotenv()


async def main():
    runner = Runner(agent=root_agent)
    async for event in runner.run_async("Research AI 2025"):
        if event.is_final_response():
            print(event.content.parts[0].text)


if __name__ == "__main__":
    asyncio.run(main())
