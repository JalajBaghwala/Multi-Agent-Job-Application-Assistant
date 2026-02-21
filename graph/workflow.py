from langgraph.graph import StateGraph, END

from graph.state import AppState
from graph.nodes import (
    company_research_node,
    resume_tailor_node,
    cover_letter_node,
    interview_prep_node,
)


def build_workflow() -> StateGraph:
    """
    Assembles the multi-agent LangGraph workflow.
    Nodes are imported from graph/nodes/ — workflow.py only handles graph wiring.
    """
    workflow = StateGraph(AppState)

    # ── Register Nodes ──────────────────────────────
    workflow.add_node("research_company", company_research_node)
    workflow.add_node("tailor_resume", resume_tailor_node)
    workflow.add_node("write_cover_letter", cover_letter_node)
    workflow.add_node("prep_interview", interview_prep_node)

    # ── Define Flow ─────────────────────────────────
    workflow.set_entry_point("research_company")
    workflow.add_edge("research_company", "tailor_resume")
    workflow.add_edge("tailor_resume", "write_cover_letter")
    workflow.add_edge("write_cover_letter", "prep_interview")
    workflow.add_edge("prep_interview", END)

    return workflow.compile()


def get_initial_state(resume_text: str, job_description: str, company_name: str) -> AppState:
    """
    Helper to build a clean initial state dict.
    Call this before invoking the workflow.
    """
    return AppState(
        resume_text=resume_text,
        job_description=job_description,
        company_name=company_name,
        company_research="",
        tailored_resume="",
        cover_letter="",
        interview_questions=[],
        messages=[],
        current_step="start",
        error="",
    )

# # ── Quick test ───────────────────────────────────────
# if __name__ == "__main__":
#     from tools.resume_parser import parse_resume_from_text

#     sample_resume = "Jalaj Baghwala - AI Developer. Skills: LangChain, LangGraph, FastAPI"
#     sample_jd = "Looking for AI Engineer with LLM and multi-agent experience."

#     initial_state: AppState = {
#         "resume_text": parse_resume_from_text(sample_resume),
#         "job_description": sample_jd,
#         "company_name": "TechCorp",
#         "company_research": "",
#         "tailored_resume": "",
#         "cover_letter": "",
#         "interview_questions": [],
#         "messages": [],
#         "current_step": "start",
#     }

#     app = build_workflow()
#     print("\n🚀 Running Multi-Agent Job Application Assistant...\n")
#     result = app.invoke(initial_state)

#     print("\n✅ Pipeline complete!")
#     print(f"Final step: {result['current_step']}")




# ── Quick smoke test ─────────────────────────────────
if __name__ == "__main__":
    from tools.resume_parser import parse_resume_from_pdf

    resume = parse_resume_from_pdf("../uploads/JALAJ_BAGHWALA__GU_2025_AI__1_.pdf")
    jd = """
    AI Engineer - Multi-Agent Systems
    We are looking for an AI Engineer with hands-on experience in LLMs,
    LangGraph, RAG pipelines, and production AI deployment on cloud platforms.
    """

    initial_state = get_initial_state(
        resume_text=resume,
        job_description=jd,
        company_name="OpenAI"
    )

    app = build_workflow()
    print("\n🚀 Running pipeline...\n")
    result = app.invoke(initial_state)

    print("\n✅ Pipeline complete!")
    print(f"Steps: company_research → resume_tailor → cover_letter → interview_prep")
    print(f"\n📋 Interview sections generated: {len(result['interview_questions'])}")
