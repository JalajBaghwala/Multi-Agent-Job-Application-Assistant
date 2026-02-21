from typing import TypedDict, Annotated
import operator


class AppState(TypedDict):
    # Inputs
    resume_text: str
    job_description: str
    company_name: str

    # Agent Outputs
    company_research: str # Node 1: raw + summarized company info
    tailored_resume: str  # Node 2: resume rewritten for this JD
    cover_letter: str     # Node 3: personalized cover letter
    interview_questions: list[str]    # Node 4: role-specific Q&A

    # Control
    messages: Annotated[list, operator.add]  # accumulated across all nodes
    current_step: str # tracks which node last ran
    error: str