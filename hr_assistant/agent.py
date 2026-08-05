"""Build the agent that ties the LLM and search tool together."""

from langchain.agents import create_agent as create_langchain_agent
from hr_assistant import config


def create_agent(llm, tools):
    """Create an agent that combines the LLM and search tool for answering questions."""
    return create_langchain_agent(
        model=llm,
        tools=tools,
        system_prompt=config.SYSTEM_PROMPT,
    )
