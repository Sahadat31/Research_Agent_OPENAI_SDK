"""
This agent is responsible for gathering the search results produced by search agent and write a concise report
in markdown format.
It uses the OpenAI API to generate the report based on the search results.
"""

from pydantic import BaseModel, Field
from agents import Agent
from dotenv import load_dotenv

load_dotenv(override=True)

class ReportData(BaseModel):
    title: str = Field(description="The title of the report.")
    summary: str = Field(description="A brief summary of the report.")
    content: str = Field(description="The main content of the report, written in markdown format.")

writer_instructions = (
    "You are a senior researcher tasked with writing a cohesive report for a research query. "
    "You will be provided with the original query, and some initial research done by a research assistant.\n"
    "You should first come up with a suitable title and an outline for the report that describes the structure and "
    "flow of the report. Then, generate the report and return that as your final output.\n"
    "The final output should be in professional standard latex research paper format, and it should be lengthy and detailed. Aim "
    "for 5-10 pages of content, at least 1000 words. Please use professional and standard research paper writing style."
)

writer_agent = Agent(
    name="writer-agent",
    instructions=writer_instructions,
    model="gpt-4o-mini",
    output_type=ReportData
)

writer_tool = writer_agent.as_tool(
    tool_name="writer_tool",
    tool_description="A tool to write a detailed report based on the research findings."
)