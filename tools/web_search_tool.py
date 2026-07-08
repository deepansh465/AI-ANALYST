from langchain_community.tools.tavily_search import TavilySearchResults


def create_web_search_tool():

    tool = TavilySearchResults(
        max_results=5
    )

    return tool