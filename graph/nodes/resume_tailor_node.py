# from graph.state import AppState


# def resume_tailor_node(state: AppState) -> dict:
#     """
#     Node 2: Tailor the resume based on JD and company research.
#     Phase 3 mein LLM call yahan aayega.
#     """
#     print(f"📝 [Resume Tailor Node] Tailoring resume for: {state['company_name']}")

#     # Placeholder — Phase 3 mein real implementation hogi
#     return {
#         "current_step": "resume_tailor",
#         "tailored_resume": "TO BE IMPLEMENTED IN PHASE 3",
#         "messages": [{"role": "system", "content": "Resume tailoring complete."}]
#     }


from graph.state import AppState
import os


def resume_tailor_node(state: AppState) -> dict:
    """
    Node 2: Tailor the resume to match the job description.

    Uses:
    - state["resume_text"]      → original resume
    - state["job_description"]  → target JD
    - state["company_research"] → company context from Node 1

    Output:
    - state["tailored_resume"]  → rewritten, ATS-optimized resume
    """
    try:
        from langchain_openai import ChatOpenAI
        from langchain_core.messages import SystemMessage, HumanMessage
    except ImportError as e:
        raise ImportError(f"Run: pip install -r requirements.txt | Error: {e}")

    print(f"📝 [Resume Tailor Node] Tailoring resume for: {state['company_name']}...")

    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.4,
        api_key=os.getenv("OPENAI_API_KEY")
    )

    system_prompt = """You are an expert resume writer and ATS optimization specialist.
Rewrite the candidate's resume to:
1. Mirror keywords and phrases from the job description (for ATS)
2. Highlight the most relevant experience first
3. Quantify achievements where possible
4. Keep it truthful — only restructure/rephrase, never fabricate
5. Maintain professional tone throughout

Output format:
- Return the full tailored resume as clean plain text
- Keep section headers: SUMMARY, EXPERIENCE, SKILLS, PROJECTS, EDUCATION
- Each bullet point should start with a strong action verb"""

    human_prompt = f"""Tailor this resume for the job below.

=== ORIGINAL RESUME ===
{state["resume_text"]}

=== JOB DESCRIPTION ===
{state["job_description"]}

=== COMPANY CONTEXT ===
{state["company_research"]}

Rewrite the resume to best match this role. Keep it honest but optimized."""

    response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=human_prompt)
    ])

    tailored = response.content
    print(f"✅ [Resume Tailor Node] Done for: {state['company_name']}")

    return {
        "current_step": "resume_tailor",
        "tailored_resume": tailored,
        "messages": [{"role": "assistant", "content": "Resume tailoring complete."}]
    }