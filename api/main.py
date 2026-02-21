from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
import tempfile
import os

load_dotenv()

from graph.workflow import build_workflow, get_initial_state
from tools.resume_parser import parse_resume_from_pdf, parse_resume_from_text

app = FastAPI(
    title="Multi-Agent Job Application Assistant",
    description="AI-powered job application assistant using LangGraph multi-agent pipeline",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Compile graph once at startup ────────────────────
workflow = build_workflow()


# ── Request / Response Models ────────────────────────
class TextResumeRequest(BaseModel):
    resume_text: str
    job_description: str
    company_name: str


class JobApplicationResponse(BaseModel):
    company_research: str
    tailored_resume: str
    cover_letter: str
    interview_questions: list[str]
    current_step: str


# ── Routes ───────────────────────────────────────────

@app.get("/")
def root():
    return {"message": "Multi-Agent Job Application Assistant API is running 🚀"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/run/text", response_model=JobApplicationResponse)
def run_with_text_resume(request: TextResumeRequest):
    """
    Run the full pipeline with a plain text resume.
    """
    if not request.resume_text.strip():
        raise HTTPException(status_code=400, detail="resume_text cannot be empty")
    if not request.job_description.strip():
        raise HTTPException(status_code=400, detail="job_description cannot be empty")
    if not request.company_name.strip():
        raise HTTPException(status_code=400, detail="company_name cannot be empty")

    try:
        resume = parse_resume_from_text(request.resume_text)
        initial_state = get_initial_state(
            resume_text=resume,
            job_description=request.job_description,
            company_name=request.company_name
        )
        result = workflow.invoke(initial_state)
        return JobApplicationResponse(
            company_research=result["company_research"],
            tailored_resume=result["tailored_resume"],
            cover_letter=result["cover_letter"],
            interview_questions=result["interview_questions"],
            current_step=result["current_step"]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/run/pdf", response_model=JobApplicationResponse)
async def run_with_pdf_resume(
    file: UploadFile = File(...),
    job_description: str = Form(...),
    company_name: str = Form(...)
):
    """
    Run the full pipeline with a PDF resume upload.
    """
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported")

    try:
        # Save uploaded PDF to temp file
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            content = await file.read()
            tmp.write(content)
            tmp_path = tmp.name

        resume = parse_resume_from_pdf(tmp_path)
        os.unlink(tmp_path)  # cleanup

        initial_state = get_initial_state(
            resume_text=resume,
            job_description=job_description,
            company_name=company_name
        )
        result = workflow.invoke(initial_state)

        return JobApplicationResponse(
            company_research=result["company_research"],
            tailored_resume=result["tailored_resume"],
            cover_letter=result["cover_letter"],
            interview_questions=result["interview_questions"],
            current_step=result["current_step"]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))