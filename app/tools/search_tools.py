from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_community.tools.arxiv import ArxivQueryRun

async def get_search_tools():
    tavily_tool = TavilySearchResults(max_results=5)
    return [tavily_tool,]