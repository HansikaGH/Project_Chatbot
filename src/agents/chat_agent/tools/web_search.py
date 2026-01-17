from langchain_community.tools import DuckDuckGoSearchRun
from langchain.tools import tool

search = DuckDuckGoSearchRun()

@tool
def search_the_web(query: str) -> str:
    """
    Search the web for the given query and return the results.
    """
    return search.invoke(query)