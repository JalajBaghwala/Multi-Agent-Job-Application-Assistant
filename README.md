# 🤖 Multi-Agent Job Application Assistant

An AI-powered job application assistant built with **LangGraph** that automates your entire job application process — from company research to interview prep — using a multi-agent pipeline.

---

## 🎯 What It Does

Paste your resume + job description + company name → get 4 outputs instantly:

| Agent | Output |
|-------|--------|
| 🔍 Company Research | Company overview, culture, tech stack, recent news |
| 📝 Tailored Resume | ATS-optimized resume rewritten for the specific JD |
| ✉️ Cover Letter | Personalized, human-sounding cover letter |
| 🎯 Interview Prep | Technical + Behavioral Q&A guide with sample answers |

All outputs downloadable as **PDF** in a professional resume format.

---

## 🏗️ Architecture

```
Your Resume + Job Description + Company Name
              ↓
   ┌─────────────────────────┐
   │   LangGraph Pipeline    │
   │                         │
   │  Node 1: research_company  │  ← Tavily Web Search + GPT-4o-mini
   │          ↓              │
   │  Node 2: tailor_resume  │  ← GPT-4o-mini (ATS optimization)
   │          ↓              │
   │  Node 3: write_cover_letter │  ← GPT-4o-mini (personalized writing)
   │          ↓              │
   │  Node 4: prep_interview │  ← GPT-4o-mini (Q&A generation)
   └─────────────────────────┘
              ↓
      FastAPI Backend
              ↓
      Streamlit UI
```

---

## 📁 Project Structure

```
job-application-assistant/
│
├── graph/
│   ├── state.py                     # Shared AppState (TypedDict)
│   ├── workflow.py                  # LangGraph graph wiring only
│   └── nodes/
│       ├── __init__.py
│       ├── company_research_node.py # Node 1 — Tavily + LLM summary
│       ├── resume_tailor_node.py    # Node 2 — ATS resume rewrite
│       ├── cover_letter_node.py     # Node 3 — Cover letter generation
│       └── interview_prep_node.py   # Node 4 — Interview Q&A
│
├── tools/
│   ├── resume_parser.py             # PDF + plain text resume parsing
│   └── web_search.py                # Tavily search wrapper (3 queries)
│
├── api/
│   └── main.py                      # FastAPI backend (2 endpoints)
│
├── ui/
│   └── app.py                       # Streamlit frontend
│
├── utils/
│   ├── helpers.py                   # get_env, validate_inputs, truncate_text, timer
│   └── pdf_generator.py             # LaTeX-style professional PDF generator
│
├── .env.example                     # API keys template
├── requirements.txt
├── run.sh                           # Start both services in one command
└── README.md
```

---

## ⚙️ Setup

### 1. Clone & Install

```bash
git clone https://github.com/your-username/job-application-assistant.git
cd job-application-assistant

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install -r requirements.txt
```

### 2. API Keys

```bash
cp .env.example .env
```

Open `.env` and fill in your keys:

```env
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxxxxx
TAVILY_API_KEY=tvly-xxxxxxxxxxxxxxxxxxxxxxxx
```

| Key | Where to get | Free tier |
|-----|-------------|-----------|
| `OPENAI_API_KEY` | https://platform.openai.com/api-keys | Pay per use (~$0.01-0.02/run) |
| `TAVILY_API_KEY` | https://app.tavily.com | 1000 searches/month free |

### 3. Run

**Option A — One command:**
```bash
chmod +x run.sh && ./run.sh
```

**Option B — Two terminals:**
```bash
# Terminal 1
uvicorn api.main:app --reload --port 8000

# Terminal 2
streamlit run ui/app.py
```

Then open:
- **UI** → http://localhost:8501
- **API Docs** → http://localhost:8000/docs

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Health check |
| `GET` | `/health` | Status |
| `POST` | `/run/text` | Run pipeline with plain text resume |
| `POST` | `/run/pdf` | Run pipeline with PDF resume upload |

### Example — Text Resume
```bash
curl -X POST http://localhost:8000/run/text \
  -H "Content-Type: application/json" \
  -d '{
    "resume_text": "Your resume here...",
    "job_description": "Job description here...",
    "company_name": "Google"
  }'
```

### Example — PDF Resume
```bash
curl -X POST http://localhost:8000/run/pdf \
  -F "file=@resume.pdf" \
  -F "job_description=Job description here..." \
  -F "company_name=Google"
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Multi-agent orchestration | LangGraph |
| LLM | GPT-4o-mini (OpenAI) |
| Web search | Tavily API |
| Backend | FastAPI |
| Frontend | Streamlit |
| PDF generation | ReportLab |
| Resume parsing | pypdf |

---

## 💡 Key Design Decisions

**Why separate `nodes/` folder?**
Each node is independently testable and maintainable. `workflow.py` only handles graph wiring — no business logic.

**Why `utils/helpers.py`?**
- `get_env()` — fails fast with clear error if API key missing
- `truncate_text()` — prevents token limit errors before LLM calls
- `validate_inputs()` — catches bad inputs at API layer before pipeline runs
- `@timer` decorator — logs how long each node takes (useful for optimization)

**Why node names differ from state keys?**
LangGraph restriction — node names cannot match `AppState` field names. e.g., node is `research_company` but state field is `company_research`.

---

## 📦 Requirements

- Python 3.11+
- OpenAI API key
- Tavily API key

---

## 🚀 Future Improvements

- [ ] Add LinkedIn job scraper to auto-fill JD
- [ ] Support multiple resume versions (aggressive/conservative tailoring)
- [ ] Add email draft agent as Node 5
- [ ] Deploy on Azure Web Apps with GitHub Actions CI/CD
- [ ] Add RAGAS-based output quality evaluation

---

## 👤 Author

**Jalaj Baghwala** — AI Developer
- GitHub: [@JalajBaghwala](https://github.com/JalajBaghwala)
- LinkedIn: [jalaj-baghwala](https://www.linkedin.com/in/jalaj-baghwala)
