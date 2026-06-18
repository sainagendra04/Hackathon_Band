import asyncio
import logging
import os

import yaml
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import InMemorySaver

# Replace with your actual package if 'thenvoi' is internal/private
from thenvoi import Agent
from thenvoi.adapters import LangGraphAdapter

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


async def main():
    load_dotenv()

    llm_api_key = os.environ.get("OPENAI_API_KEY")

    # 1. Load the YAML config file
    with open("agent_config.yaml", "r") as file:
        config = yaml.safe_load(file)

    # 2. Extract configuration safely
    agent_config = config.get("my_agent", {})
    api_key = agent_config.get("api_key")
    agent_id = agent_config.get("agent_id")

    # 3. Create the LangGraph Adapter
    adapter = LangGraphAdapter(
        llm=ChatOpenAI(
            model="Qwen/Qwen3.6-35B-A3B",
            api_key=llm_api_key,
            base_url="https://api.featherless.ai/v1",
            max_tokens=1024
        ),
        checkpointer=InMemorySaver(),
    )

    # 4. Create and run the agent
    agent = Agent.create(
        adapter=adapter,
        agent_id=agent_id,
        api_key=api_key,
    )

    logger.info("Agent is running! Press Ctrl+C to stop.")
    await agent.run()


if __name__ == "__main__":
    asyncio.run(main())