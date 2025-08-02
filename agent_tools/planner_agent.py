'''
    The job for this agent is to plan the searches for the next search agent in the
    format of WebSearchPlan -> List [WebSearchItem].
'''
from agents import Agent
from pydantic import BaseModel,Field
from typing import List
from dotenv import load_dotenv

load_dotenv(override=True)

class WebSearchItem(BaseModel):
    description: str = Field(description="Your reason for why this search is important to the query.")
    query: str = Field(description="The search query you want to use for the web search.")

class WebSearchPlan(BaseModel):
    items: List[WebSearchItem] = Field(description="A list of search items to perform the best possible search for the query.")


planner_instructions = """
 You are a helpful research assitant. Given a query, your job is to come up with a list of \
 web searches that will help answer the query in best possible way. \
 Output 3 top terms to query for the web search. 
"""


planner_agent = Agent(
    name="planner-agent",
    instructions=planner_instructions,
    model="gpt-4o-mini"
)

planner_tool = planner_agent.as_tool(
    tool_name="planner_tool",
    tool_description="A tool to plan web searches for a given query."
)


