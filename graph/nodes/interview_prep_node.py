from graph.state import AppState
import os


# def interview_prep_node(state: AppState) -> dict:
#     """
#     Node 4: Generate role-specific interview Q&A.
#     Phase 4 mein LLM call yahan aayega.
#     """
#     print(f"🎯 [Interview Prep Node] Generating questions for: {state['company_name']}")

#     # Placeholder — Phase 4 mein real implementation hogi
#     return {
#         "current_step": "interview_prep",
#         "interview_questions": ["TO BE IMPLEMENTED IN PHASE 4"],
#         "messages": [{"role": "system", "content": "Interview prep complete."}]
#     }


def interview_prep_node(state: AppState) -> dict:
    """
    Node 4: Generate role-specific interview Q&A.

    Uses ALL previous node outputs:
    - state["resume_text"]      → candidate background
    - state["job_description"]  → what will be tested
    - state["company_research"] → company-specific questions
    - state["tailored_resume"]  → highlights to defend
    - state["cover_letter"]     → talking points already established

    Output:
    - state["interview_questions"] → structured Q&A list
    """
    try:
        from langchain_openai import ChatOpenAI
        from langchain_core.messages import SystemMessage, HumanMessage
    except ImportError as e:
        raise ImportError(f"Run: pip install -r requirements.txt | Error: {e}")

    print(f"🎯 [Interview Prep Node] Generating questions for: {state['company_name']}...")

    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.4,
        api_key=os.getenv("OPENAI_API_KEY")
    )

    system_prompt = """You are an expert interview coach who prepares candidates for technical and behavioral interviews.

Generate a comprehensive interview prep guide with these sections:

1. TECHNICAL QUESTIONS (5 questions)
   - Role-specific, based on JD requirements
   - Include expected answer points

2. BEHAVIORAL QUESTIONS (5 questions)
   - STAR format (Situation, Task, Action, Result)
   - Based on candidate's actual experience from resume

3. COMPANY-SPECIFIC QUESTIONS (3 questions)
   - About the company's products, culture, recent news
   - Shows candidate did their research

4. QUESTIONS TO ASK THE INTERVIEWER (3 questions)
   - Smart, thoughtful questions that impress
   - Based on company research

For each question provide:
- The question
- Key points to cover in answer
- A sample strong answer (2-3 sentences)

Format clearly with headers and numbering."""

    human_prompt = f"""Prepare interview questions for this candidate applying to {state['company_name']}.

=== RESUME ===
{state["resume_text"]}

=== JOB DESCRIPTION ===
{state["job_description"]}

=== COMPANY RESEARCH ===
{state["company_research"]}

=== COVER LETTER TALKING POINTS ===
{state["cover_letter"][:600]}

Generate a complete interview prep guide tailored to this specific role and company."""

    response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=human_prompt)
    ])

    full_prep = response.content

    # Parse into list — each section becomes a list item
    questions = _parse_into_sections(full_prep)

    print(f"✅ [Interview Prep Node] {len(questions)} prep sections generated for: {state['company_name']}")

    return {
        "current_step": "interview_prep",
        "interview_questions": questions,
        "messages": [{"role": "assistant", "content": "Interview prep complete."}]
    }


def _parse_into_sections(content: str) -> list[str]:
    """
    Splits LLM output into sections by numbered headers.
    Returns list of strings, one per section.
    """
    import re
    # Split on numbered section headers like "1.", "2." etc.
    sections = re.split(r'\n(?=\d+\.)', content.strip())
    # Clean up empty sections
    return [s.strip() for s in sections if s.strip()]


