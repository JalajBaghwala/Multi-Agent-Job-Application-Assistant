import os
import time
import functools
from dotenv import load_dotenv

load_dotenv()


# ── Environment ──────────────────────────────────────

def get_env(key: str) -> str:
    """
    Fetch env variable. Raises clear error if missing.
    Use this instead of os.getenv() everywhere.
    """
    value = os.getenv(key)
    if not value:
        raise EnvironmentError(
            f"❌ Missing required environment variable: '{key}'\n"
            f"   Add it to your .env file and restart."
        )
    return value


# ── Input Validation ─────────────────────────────────

def validate_inputs(resume_text: str, job_description: str, company_name: str) -> None:
    """
    Validates all required pipeline inputs before running.
    Raises ValueError with clear message if anything is missing.
    """
    errors = []

    if not resume_text or not resume_text.strip():
        errors.append("resume_text is empty")
    elif len(resume_text.strip()) < 100:
        errors.append("resume_text is too short (minimum 100 characters)")

    if not job_description or not job_description.strip():
        errors.append("job_description is empty")
    elif len(job_description.strip()) < 50:
        errors.append("job_description is too short (minimum 50 characters)")

    if not company_name or not company_name.strip():
        errors.append("company_name is empty")

    if errors:
        raise ValueError(f"Input validation failed:\n" + "\n".join(f"  - {e}" for e in errors))


# ── Text Utilities ────────────────────────────────────

def truncate_text(text: str, max_chars: int = 3000) -> str:
    """
    Truncates text to max_chars to avoid hitting LLM token limits.
    Cuts at last complete sentence to avoid mid-sentence truncation.
    """
    if len(text) <= max_chars:
        return text

    truncated = text[:max_chars]
    # Cut at last period to avoid mid-sentence truncation
    last_period = truncated.rfind(".")
    if last_period > max_chars * 0.8:   # only if period is in last 20%
        truncated = truncated[:last_period + 1]

    return truncated + "\n... [truncated]"


def format_output(label: str, content: str) -> str:
    """
    Wraps content in a clean labeled block for logging/display.
    """
    border = "─" * 60
    return f"\n{border}\n{label}\n{border}\n{content}\n"


# ── Logging / Timing ──────────────────────────────────

def log_step(step_name: str, message: str) -> None:
    """
    Structured logger for pipeline steps.
    """
    print(f"[{step_name.upper()}] {message}")


def timer(func):
    """
    Decorator that logs how long each node takes to run.
    Usage: @timer above any node function.
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        log_step("TIMER", f"▶ Starting: {func.__name__}")
        result = func(*args, **kwargs)
        elapsed = time.time() - start
        log_step("TIMER", f"✅ Done: {func.__name__} — {elapsed:.2f}s")
        return result
    return wrapper