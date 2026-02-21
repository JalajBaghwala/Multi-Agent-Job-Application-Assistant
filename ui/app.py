# # import streamlit as st
# # import requests
# # import sys
# # import os

# # sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
# # from utils.pdf_generator import text_to_pdf

# # # ── Page Config ──────────────────────────────────────
# # st.set_page_config(
# #     page_title="Job Application Assistant",
# #     page_icon="🤖",
# #     layout="wide"
# # )

# # API_URL = "http://localhost:8000"

# # # ── Header ───────────────────────────────────────────
# # st.title("🤖 Multi-Agent Job Application Assistant")
# # st.markdown("Powered by **LangGraph** · GPT-4o-mini · Tavily Search")
# # st.divider()

# # # ── Sidebar — Inputs ─────────────────────────────────
# # with st.sidebar:
# #     st.header("📋 Your Details")

# #     company_name = st.text_input(
# #         "Company Name",
# #         placeholder="e.g. Google, OpenAI, Anthropic"
# #     )

# #     job_description = st.text_area(
# #         "Job Description",
# #         placeholder="Paste the full job description here...",
# #         height=250
# #     )

# #     st.subheader("Resume")
# #     input_mode = st.radio("Input Method", ["Upload PDF", "Paste Text"])

# #     resume_file = None
# #     resume_text = ""

# #     if input_mode == "Upload PDF":
# #         resume_file = st.file_uploader("Upload Resume PDF", type=["pdf"])
# #     else:
# #         resume_text = st.text_area(
# #             "Paste Resume Text",
# #             placeholder="Paste your resume here...",
# #             height=250
# #         )

# #     run_button = st.button("🚀 Generate Application", use_container_width=True, type="primary")

# # # ── Main Panel — Outputs ─────────────────────────────
# # if run_button:
# #     # Validation
# #     if not company_name.strip():
# #         st.error("Please enter a company name.")
# #         st.stop()
# #     if not job_description.strip():
# #         st.error("Please paste the job description.")
# #         st.stop()
# #     if input_mode == "Upload PDF" and resume_file is None:
# #         st.error("Please upload your resume PDF.")
# #         st.stop()
# #     if input_mode == "Paste Text" and not resume_text.strip():
# #         st.error("Please paste your resume text.")
# #         st.stop()

# #     # ── Call API ─────────────────────────────────────
# #     with st.spinner("🔍 Running multi-agent pipeline... this may take 30-60 seconds"):
# #         try:
# #             if input_mode == "Upload PDF":
# #                 response = requests.post(
# #                     f"{API_URL}/run/pdf",
# #                     files={"file": (resume_file.name, resume_file.getvalue(), "application/pdf")},
# #                     data={"job_description": job_description, "company_name": company_name},
# #                     timeout=120
# #                 )
# #             else:
# #                 response = requests.post(
# #                     f"{API_URL}/run/text",
# #                     json={
# #                         "resume_text": resume_text,
# #                         "job_description": job_description,
# #                         "company_name": company_name
# #                     },
# #                     timeout=120
# #                 )

# #             if response.status_code != 200:
# #                 st.error(f"API Error: {response.json().get('detail', 'Unknown error')}")
# #                 st.stop()

# #             data = response.json()

# #         except requests.exceptions.ConnectionError:
# #             st.error("❌ Cannot connect to API. Make sure FastAPI is running: `uvicorn api.main:app --reload`")
# #             st.stop()
# #         except Exception as e:
# #             st.error(f"Something went wrong: {str(e)}")
# #             st.stop()

# #     st.success("✅ Pipeline complete! All 4 agents finished.")
# #     st.divider()

# #     # ── Results Tabs ─────────────────────────────────
# #     tab1, tab2, tab3, tab4 = st.tabs([
# #         "🔍 Company Research",
# #         "📝 Tailored Resume",
# #         "✉️ Cover Letter",
# #         "🎯 Interview Prep"
# #     ])

# #     with tab1:
# #         st.subheader(f"Company Research: {company_name}")
# #         st.markdown(data["company_research"])
# #         st.download_button(
# #             "⬇️ Download Research (.txt)",
# #             data["company_research"],
# #             file_name=f"{company_name}_research.txt",
# #             mime="text/plain"
# #         )

# #     with tab2:
# #         st.subheader("ATS-Optimized Resume")
# #         st.text_area(
# #             "Tailored Resume",
# #             data["tailored_resume"],
# #             height=500,
# #             label_visibility="collapsed"
# #         )

# #         # ── PDF Download ──────────────────────────────
# #         resume_pdf = text_to_pdf(
# #             content=data["tailored_resume"],
# #             title=f"Resume — {company_name}"
# #         )
# #         st.download_button(
# #             "⬇️ Download Resume (.pdf)",
# #             data=resume_pdf,
# #             file_name=f"{company_name}_tailored_resume.pdf",
# #             mime="application/pdf",
# #         )

# #     with tab3:
# #         st.subheader("Personalized Cover Letter")
# #         st.markdown(data["cover_letter"])

# #         # ── PDF Download ──────────────────────────────
# #         cover_pdf = text_to_pdf(
# #             content=data["cover_letter"],
# #             title=f"Cover Letter — {company_name}"
# #         )
# #         st.download_button(
# #             "⬇️ Download Cover Letter (.pdf)",
# #             data=cover_pdf,
# #             file_name=f"{company_name}_cover_letter.pdf",
# #             mime="application/pdf",
# #         )

# #     with tab4:
# #         st.subheader("Interview Preparation Guide")
# #         questions = data["interview_questions"]
# #         if questions:
# #             for i, section in enumerate(questions):
# #                 with st.expander(f"Section {i+1}", expanded=(i == 0)):
# #                     st.markdown(section)

# #         full_prep = "\n\n".join(questions)

# #         # ── PDF Download ──────────────────────────────
# #         prep_pdf = text_to_pdf(
# #             content=full_prep,
# #             title=f"Interview Prep — {company_name}"
# #         )
# #         st.download_button(
# #             "⬇️ Download Interview Guide (.pdf)",
# #             data=prep_pdf,
# #             file_name=f"{company_name}_interview_prep.pdf",
# #             mime="application/pdf",
# #         )

# # else:
# #     # ── Empty State ───────────────────────────────────
# #     st.info("👈 Fill in your details in the sidebar and click **Generate Application** to start.")

# #     col1, col2, col3, col4 = st.columns(4)
# #     with col1:
# #         st.markdown("### 🔍\n**Company Research**\nDeep dive into company culture, tech stack & news")
# #     with col2:
# #         st.markdown("### 📝\n**Tailored Resume**\nATS-optimized for the specific JD")
# #     with col3:
# #         st.markdown("### ✉️\n**Cover Letter**\nPersonalized, human-sounding letter")
# #     with col4:
# #         st.markdown("### 🎯\n**Interview Prep**\nTechnical + Behavioral Q&A guide")





# import streamlit as st
# import requests
# import sys
# import os

# sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
# from utils.pdf_generator import text_to_pdf

# # ── Page Config ──────────────────────────────────────
# st.set_page_config(
#     page_title="Job Application Assistant",
#     page_icon="🤖",
#     layout="wide"
# )

# API_URL = "http://localhost:8000"

# # ── Session State Init ───────────────────────────────
# # This is the KEY fix — store results in session_state
# # so they survive page rerenders caused by download button clicks
# if "results" not in st.session_state:
#     st.session_state.results = None
# if "company_name_used" not in st.session_state:
#     st.session_state.company_name_used = ""

# # ── Header ───────────────────────────────────────────
# st.title("🤖 Multi-Agent Job Application Assistant")
# st.markdown("Powered by **LangGraph** · GPT-4o-mini · Tavily Search")
# st.divider()

# # ── Sidebar — Inputs ─────────────────────────────────
# with st.sidebar:
#     st.header("📋 Your Details")

#     company_name = st.text_input(
#         "Company Name",
#         placeholder="e.g. Google, OpenAI, Anthropic"
#     )

#     job_description = st.text_area(
#         "Job Description",
#         placeholder="Paste the full job description here...",
#         height=250
#     )

#     st.subheader("Resume")
#     input_mode = st.radio("Input Method", ["Upload PDF", "Paste Text"])

#     resume_file = None
#     resume_text = ""

#     if input_mode == "Upload PDF":
#         resume_file = st.file_uploader("Upload Resume PDF", type=["pdf"])
#     else:
#         resume_text = st.text_area(
#             "Paste Resume Text",
#             placeholder="Paste your resume here...",
#             height=250
#         )

#     run_button = st.button("🚀 Generate Application", use_container_width=True, type="primary")

# # ── On Run Button Click ───────────────────────────────
# if run_button:
#     # Validation
#     if not company_name.strip():
#         st.error("Please enter a company name.")
#         st.stop()
#     if not job_description.strip():
#         st.error("Please paste the job description.")
#         st.stop()
#     if input_mode == "Upload PDF" and resume_file is None:
#         st.error("Please upload your resume PDF.")
#         st.stop()
#     if input_mode == "Paste Text" and not resume_text.strip():
#         st.error("Please paste your resume text.")
#         st.stop()

#     # ── Call API ──────────────────────────────────────
#     with st.spinner("🔍 Running multi-agent pipeline... this may take 30-60 seconds"):
#         try:
#             if input_mode == "Upload PDF":
#                 response = requests.post(
#                     f"{API_URL}/run/pdf",
#                     files={"file": (resume_file.name, resume_file.getvalue(), "application/pdf")},
#                     data={"job_description": job_description, "company_name": company_name},
#                     timeout=120
#                 )
#             else:
#                 response = requests.post(
#                     f"{API_URL}/run/text",
#                     json={
#                         "resume_text": resume_text,
#                         "job_description": job_description,
#                         "company_name": company_name
#                     },
#                     timeout=120
#                 )

#             if response.status_code != 200:
#                 st.error(f"API Error: {response.json().get('detail', 'Unknown error')}")
#                 st.stop()

#             # ✅ Store in session_state — survives rerenders
#             st.session_state.results = response.json()
#             st.session_state.company_name_used = company_name

#         except requests.exceptions.ConnectionError:
#             st.error("❌ Cannot connect to API. Make sure FastAPI is running: `uvicorn api.main:app --reload`")
#             st.stop()
#         except Exception as e:
#             st.error(f"Something went wrong: {str(e)}")
#             st.stop()

# # ── Show Results (from session_state) ────────────────
# # This block runs on EVERY render — including after download button clicks
# # Because data is in session_state, it stays visible
# if st.session_state.results:
#     data = st.session_state.results
#     company = st.session_state.company_name_used

#     st.success(f"✅ Pipeline complete for **{company}**! All 4 agents finished.")
#     st.divider()

#     tab1, tab2, tab3, tab4 = st.tabs([
#         "🔍 Company Research",
#         "📝 Tailored Resume",
#         "✉️ Cover Letter",
#         "🎯 Interview Prep"
#     ])

#     with tab1:
#         st.subheader(f"Company Research: {company}")
#         st.markdown(data["company_research"])
#         st.download_button(
#             "⬇️ Download Research (.txt)",
#             data=data["company_research"],
#             file_name=f"{company}_research.txt",
#             mime="text/plain"
#         )

#     with tab2:
#         st.subheader("ATS-Optimized Resume")
#         st.text_area(
#             "resume_output",
#             data["tailored_resume"],
#             height=500,
#             label_visibility="collapsed"
#         )
#         resume_pdf = text_to_pdf(
#             content=data["tailored_resume"],
#             title=f"Resume — {company}"
#         )
#         st.download_button(
#             "⬇️ Download Resume (.pdf)",
#             data=resume_pdf,
#             file_name=f"{company}_tailored_resume.pdf",
#             mime="application/pdf",
#             key="dl_resume"         # unique key prevents conflicts
#         )

#     with tab3:
#         st.subheader("Personalized Cover Letter")
#         st.markdown(data["cover_letter"])
#         cover_pdf = text_to_pdf(
#             content=data["cover_letter"],
#             title=f"Cover Letter — {company}"
#         )
#         st.download_button(
#             "⬇️ Download Cover Letter (.pdf)",
#             data=cover_pdf,
#             file_name=f"{company}_cover_letter.pdf",
#             mime="application/pdf",
#             key="dl_cover"          # unique key
#         )

#     with tab4:
#         st.subheader("Interview Preparation Guide")
#         questions = data["interview_questions"]
#         if questions:
#             for i, section in enumerate(questions):
#                 with st.expander(f"Section {i+1}", expanded=(i == 0)):
#                     st.markdown(section)

#         full_prep = "\n\n".join(questions)
#         prep_pdf = text_to_pdf(
#             content=full_prep,
#             title=f"Interview Prep — {company}"
#         )
#         st.download_button(
#             "⬇️ Download Interview Guide (.pdf)",
#             data=prep_pdf,
#             file_name=f"{company}_interview_prep.pdf",
#             mime="application/pdf",
#             key="dl_prep"           # unique key
#         )

#     # ── Reset button ──────────────────────────────────
#     st.divider()
#     if st.button("🔄 Start New Application"):
#         st.session_state.results = None
#         st.session_state.company_name_used = ""
#         st.rerun()

# else:
#     # ── Empty State ───────────────────────────────────
#     st.info("👈 Fill in your details in the sidebar and click **Generate Application** to start.")

#     col1, col2, col3, col4 = st.columns(4)
#     with col1:
#         st.markdown("### 🔍\n**Company Research**\nDeep dive into company culture, tech stack & news")
#     with col2:
#         st.markdown("### 📝\n**Tailored Resume**\nATS-optimized for the specific JD")
#     with col3:
#         st.markdown("### ✉️\n**Cover Letter**\nPersonalized, human-sounding letter")
#     with col4:
#         st.markdown("### 🎯\n**Interview Prep**\nTechnical + Behavioral Q&A guide")



import streamlit as st
import sys
import os

# ── Path setup ───────────────────────────────────────
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from utils.pdf_generator import text_to_pdf

# ── Page Config ──────────────────────────────────────
st.set_page_config(
    page_title="Job Application Assistant",
    page_icon="🤖",
    layout="wide"
)

# ── Session State Init ───────────────────────────────
if "results" not in st.session_state:
    st.session_state.results = None
if "company_name_used" not in st.session_state:
    st.session_state.company_name_used = ""

# ── Header ───────────────────────────────────────────
st.title("🤖 Multi-Agent Job Application Assistant")
st.markdown("Powered by **LangGraph** · GPT-4o-mini · Tavily Search")
st.divider()

# ── Sidebar — Inputs ─────────────────────────────────
with st.sidebar:
    st.header("📋 Your Details")

    company_name = st.text_input("Company Name", placeholder="e.g. Google, OpenAI")
    job_description = st.text_area("Job Description",
        placeholder="Paste the full job description here...", height=250)

    st.subheader("Resume")
    input_mode = st.radio("Input Method", ["Upload PDF", "Paste Text"])

    resume_file = None
    resume_text = ""

    if input_mode == "Upload PDF":
        resume_file = st.file_uploader("Upload Resume PDF", type=["pdf"])
    else:
        resume_text = st.text_area("Paste Resume Text",
            placeholder="Paste your resume here...", height=250)

    # ── API Keys ──────────────────────────────────────
    # Auto-read from Streamlit secrets if available
    # Otherwise user can enter manually
    _openai_default = st.secrets.get("OPENAI_API_KEY", "") if hasattr(st, "secrets") else ""
    _tavily_default = st.secrets.get("TAVILY_API_KEY", "") if hasattr(st, "secrets") else ""

    if not _openai_default:
        st.divider()
        st.subheader("🔑 API Keys")
        st.caption("Or add them in Streamlit Cloud → App Settings → Secrets")
        openai_key = st.text_input("OpenAI API Key", type="password",
            placeholder="sk-proj-...")
        tavily_key = st.text_input("Tavily API Key", type="password",
            placeholder="tvly-...")
    else:
        openai_key = _openai_default
        tavily_key = _tavily_default

    run_button = st.button("🚀 Generate Application",
        use_container_width=True, type="primary")

# ── On Run ────────────────────────────────────────────
if run_button:
    # Validation
    if not company_name.strip():
        st.error("Please enter a company name.")
        st.stop()
    if not job_description.strip():
        st.error("Please paste the job description.")
        st.stop()
    if input_mode == "Upload PDF" and resume_file is None:
        st.error("Please upload your resume PDF.")
        st.stop()
    if input_mode == "Paste Text" and not resume_text.strip():
        st.error("Please paste your resume text.")
        st.stop()
    if not openai_key.strip() or not tavily_key.strip():
        st.error("Please enter both API keys in the sidebar.")
        st.stop()

    # ── Set API keys in environment ───────────────────
    os.environ["OPENAI_API_KEY"] = openai_key.strip()
    os.environ["TAVILY_API_KEY"] = tavily_key.strip()

    # ── Parse resume ──────────────────────────────────
    with st.spinner("🔍 Running multi-agent pipeline... this may take 30-60 seconds"):
        try:
            from tools.resume_parser import parse_resume_from_pdf, parse_resume_from_text
            from graph.workflow import build_workflow, get_initial_state

            if input_mode == "Upload PDF":
                import tempfile
                with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
                    tmp.write(resume_file.getvalue())
                    tmp_path = tmp.name
                resume = parse_resume_from_pdf(tmp_path)
                os.unlink(tmp_path)
            else:
                resume = parse_resume_from_text(resume_text)

            # ── Run pipeline directly ─────────────────
            app = build_workflow()
            initial_state = get_initial_state(
                resume_text=resume,
                job_description=job_description,
                company_name=company_name
            )
            result = app.invoke(initial_state)

            # ── Store in session_state ────────────────
            st.session_state.results = result
            st.session_state.company_name_used = company_name

        except Exception as e:
            st.error(f"Something went wrong: {str(e)}")
            st.stop()

# ── Show Results ──────────────────────────────────────
if st.session_state.results:
    data = st.session_state.results
    company = st.session_state.company_name_used

    st.success(f"✅ Pipeline complete for **{company}**! All 4 agents finished.")
    st.divider()

    tab1, tab2, tab3, tab4 = st.tabs([
        "🔍 Company Research",
        "📝 Tailored Resume",
        "✉️ Cover Letter",
        "🎯 Interview Prep"
    ])

    with tab1:
        st.subheader(f"Company Research: {company}")
        st.markdown(data["company_research"])
        st.download_button("⬇️ Download Research (.txt)",
            data=data["company_research"],
            file_name=f"{company}_research.txt", mime="text/plain")

    with tab2:
        st.subheader("ATS-Optimized Resume")
        st.text_area("resume_out", data["tailored_resume"],
            height=500, label_visibility="collapsed")
        resume_pdf = text_to_pdf(data["tailored_resume"], f"Resume — {company}")
        st.download_button("⬇️ Download Resume (.pdf)",
            data=resume_pdf,
            file_name=f"{company}_tailored_resume.pdf",
            mime="application/pdf", key="dl_resume")

    with tab3:
        st.subheader("Personalized Cover Letter")
        st.markdown(data["cover_letter"])
        cover_pdf = text_to_pdf(data["cover_letter"], f"Cover Letter — {company}")
        st.download_button("⬇️ Download Cover Letter (.pdf)",
            data=cover_pdf,
            file_name=f"{company}_cover_letter.pdf",
            mime="application/pdf", key="dl_cover")

    with tab4:
        st.subheader("Interview Preparation Guide")
        questions = data["interview_questions"]
        for i, section in enumerate(questions):
            with st.expander(f"Section {i+1}", expanded=(i == 0)):
                st.markdown(section)
        prep_pdf = text_to_pdf("\n\n".join(questions), f"Interview Prep — {company}")
        st.download_button("⬇️ Download Interview Guide (.pdf)",
            data=prep_pdf,
            file_name=f"{company}_interview_prep.pdf",
            mime="application/pdf", key="dl_prep")

    st.divider()
    if st.button("🔄 Start New Application"):
        st.session_state.results = None
        st.session_state.company_name_used = ""
        st.rerun()

else:
    st.info("👈 Fill in your details in the sidebar and click **Generate Application** to start.")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown("### 🔍\n**Company Research**\nDeep dive into culture, tech stack & news")
    with col2:
        st.markdown("### 📝\n**Tailored Resume**\nATS-optimized for the specific JD")
    with col3:
        st.markdown("### ✉️\n**Cover Letter**\nPersonalized, human-sounding letter")
    with col4:
        st.markdown("### 🎯\n**Interview Prep**\nTechnical + Behavioral Q&A guide")