import os
from langchain_community.tools.tavily_search import TavilySearchResults


def get_tavily_search_tool(max_results: int = 5) -> TavilySearchResults:
    """
    Returns a configured Tavily search tool.
    TAVILY_API_KEY must be set in .env
    """
    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key:
        raise EnvironmentError("TAVILY_API_KEY not set in environment variables.")

    return TavilySearchResults(
        max_results=max_results,
        search_depth="advanced",        # deeper, better results
        include_answer=True,            # returns a direct answer summary
        include_raw_content=False,
    )


def search_company(company_name: str, job_role: str) -> str:
    """
    Searches for company info relevant to a job application.

    Args:
        company_name: Name of the target company
        job_role: Role being applied for (to focus search)

    Returns:
        Formatted string of company research
    """
    tool = get_tavily_search_tool(max_results=5)

    queries = [
        f"{company_name} company overview mission culture 2024",
        f"{company_name} {job_role} team tech stack engineering",
        f"{company_name} recent news products funding 2024",
    ]

    all_results = []

    for query in queries:
        results = tool.invoke(query)
        if isinstance(results, list):
            for r in results:
                content = r.get("content", "")
                url = r.get("url", "")
                if content:
                    all_results.append(f"- {content.strip()} (source: {url})")

    if not all_results:
        return f"No information found for {company_name}."

    formatted = f"### Company Research: {company_name}\n\n"
    formatted += "\n".join(all_results[:10])   # top 10 snippets
    return formatted