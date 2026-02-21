# from graph.state import AppState


# def cover_letter_node(state: AppState) -> dict:
#     """
#     Node 3: Generate a personalized cover letter.
#     Phase 3 mein LLM call yahan aayega.
#     """
#     print(f"✉️  [Cover Letter Node] Writing cover letter for: {state['company_name']}")

#     # Placeholder — Phase 3 mein real implementation hogi
#     return {
#         "current_step": "cover_letter",
#         "cover_letter": "TO BE IMPLEMENTED IN PHASE 3",
#         "messages": [{"role": "system", "content": "Cover letter generation complete."}]
#     }



from graph.state import AppState
import os


def cover_letter_node(state: AppState) -> dict:
    """
    Node 3: Generate a personalized cover letter.

    Uses:
    - state["resume_text"]      → candidate background
    - state["job_description"]  → what the company needs
    - state["company_research"] → company culture/values for personalization
    - state["tailored_resume"]  → key highlights from Node 2

    Output:
    - state["cover_letter"]     → ready-to-send cover letter
    """
    try:
        from langchain_openai import ChatOpenAI
        from langchain_core.messages import SystemMessage, HumanMessage
    except ImportError as e:
        raise ImportError(f"Run: pip install -r requirements.txt | Error: {e}")

    print(f"✉️  [Cover Letter Node] Writing cover letter for: {state['company_name']}...")

    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.6,    # slightly higher for natural human-like writing
        api_key=os.getenv("OPENAI_API_KEY")
    )

    system_prompt = """You are an expert cover letter writer who crafts compelling, 
personalized cover letters that get interviews.

Rules:
1. Opening: Hook with genuine enthusiasm — reference something specific about the company
2. Body Para 1: Connect candidate's strongest relevant experience to the role's core need
3. Body Para 2: Show culture fit using company research — values, mission, recent news
4. Body Para 3: Highlight 1-2 specific projects/achievements with impact
5. Closing: Clear call to action, confident but not arrogant

Style:
- Conversational yet professional (not robotic)
- 3-4 paragraphs, under 400 words
- No clichés like "I am writing to apply" or "passion for excellence"
- Sound like a real human wrote it"""

    human_prompt = f"""Write a cover letter for this candidate applying to {state['company_name']}.

=== CANDIDATE RESUME ===
{state["resume_text"]}

=== JOB DESCRIPTION ===
{state["job_description"]}

=== COMPANY RESEARCH ===
{state["company_research"]}

=== KEY HIGHLIGHTS FROM TAILORED RESUME ===
{state["tailored_resume"][:800]}

Write a compelling, personalized cover letter. Make it feel genuine."""

    response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=human_prompt)
    ])

    cover_letter = response.content
    print(f"✅ [Cover Letter Node] Done for: {state['company_name']}")

    return {
        "current_step": "cover_letter",
        "cover_letter": cover_letter,
        "messages": [{"role": "assistant", "content": "Cover letter generation complete."}]
    }