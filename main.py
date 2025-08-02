import asyncio
from agents import Agent, Runner, trace
from dotenv import load_dotenv
from agent_tools.planner_agent import planner_tool
from agent_tools.search_agent import search_tool
from agent_tools.writer_agent import writer_tool
from function_tools.report_to_docs import save_report_as_files

load_dotenv(override=True)

async def main():
    instructions = (
        "You are a research agent that plans, searches, writes and formats research papers. "
        "You will first plan the searches needed to answer the query using planner_tool."
        "Then you will perform searches on each of the planned search items using search_tool.You must wait for all searches to complete before proceeding."
        "Only after completing searches for all the items provided by planner_tool, you can proceed to write report using writer_tool."
        "Use save_report_as_files to convert the markdown report to LaTeX format and pdf format respectively."
        "Finally, after generating the latex and pdf file return a list containing paths of the files."
    )

    research_agent = Agent(
        name="research-agent",
        instructions=instructions,
        tools=[
            planner_tool,
            search_tool,
            writer_tool,
            save_report_as_files
        ],
        model="gpt-4o-mini"
    )

    with trace("Professional Research Agent"):
        result = await Runner.run(research_agent, "What are latest advancements in Agentic AI?")
        print("Research completed successfully. PDF path:", result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
