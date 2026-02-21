from graph.state import AppState
from tools.web_search import search_company
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
import os


def company_research_node(state: AppState) -> dict:
    """
    Node 1: Research the target company using Tavily web search.
    
    Steps:
    1. Search company info via Tavily (3 targeted queries)
    2. Summarize findings using LLM into structured insights
    3. Return research summary into AppState
    """
    company_name = state["company_name"]
    job_description = state["job_description"]

    print(f"🔍 [Company Research Node] Researching: {company_name}...")

    # Step 1: Web search
    raw_research = search_company(
        company_name=company_name,
        job_role=_extract_role(job_description)
    )

    # Step 2: LLM summarizes the raw search results into structured insights
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.3,
        api_key=os.getenv("OPENAI_API_KEY")
    )

    system_prompt = """You are a research assistant helping a job applicant prepare for an interview.
Given raw web search results about a company, extract and structure the following:
1. Company Overview (what they do, mission, size)
2. Culture & Values
3. Recent News / Key Developments
4. Tech Stack / Engineering practices (if available)
5. Why this company is a good fit to mention in application

Be concise and factual. Use bullet points."""

    human_prompt = f"""Company: {company_name}

Raw Research Data:
{raw_research}

Job Description Context:
{job_description[:500]}

Please summarize the company research in a structured format."""

    response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=human_prompt)
    ])

    summary = response.content
    print(f"✅ [Company Research Node] Research complete for: {company_name}")

    return {
        "current_step": "company_research",
        "company_research": summary,
        "messages": [{"role": "assistant", "content": f"Company research for {company_name} complete."}]
    }


def _extract_role(job_description: str) -> str:
    """Quick helper to extract job role from JD for better search queries."""
    first_line = job_description.strip().split("\n")[0]
    return first_line[:80]   # first line usually has the role title