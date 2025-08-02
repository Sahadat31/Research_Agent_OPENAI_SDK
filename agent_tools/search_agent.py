"""
    The job for this agent is to search for the planned search items bt planner agent.
    It produces a search result for each search item.
"""

from agents import Agent,WebSearchTool
from agents.model_settings import ModelSettings 
from dotenv import load_dotenv

load_dotenv(override=True)

search_instructions = """You are a helpful research assistant. Given a search term, your job is to perform the web search \
for that term an and return the results. The summary must have 2-3 paragraphs and less than 400 words.\
Capture main points. This summary will be consumed by someone who will synthesize a professional research paper \
so it's important you capture the essence and ignore any fluff. Do not include any additional information by yourself."""


search_agent = Agent(
    name="search-agent",
    instructions=search_instructions,
    tools=[
        WebSearchTool(search_context_size="low")
    ],
    model="gpt-4o-mini",
    model_settings=ModelSettings(
        tool_choice="required"
    )
)

search_tool = search_agent.as_tool(
    tool_name="search_tool",
    tool_description="A tool to perform web searches for a given query."
)
