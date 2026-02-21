# from reportlab.lib.pagesizes import A4
# from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
# from reportlab.lib.units import mm
# from reportlab.lib import colors
# from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
# from reportlab.lib.enums import TA_LEFT, TA_CENTER
# import io


# def text_to_pdf(content: str, title: str = "Document") -> bytes:
#     """
#     Converts plain text content into a professionally formatted PDF.
#     Returns PDF as bytes (ready for Streamlit download button).
#     """
#     buffer = io.BytesIO()

#     doc = SimpleDocTemplate(
#         buffer,
#         pagesize=A4,
#         rightMargin=20 * mm,
#         leftMargin=20 * mm,
#         topMargin=20 * mm,
#         bottomMargin=20 * mm,
#     )

#     styles = getSampleStyleSheet()

#     # ── Custom Styles ────────────────────────────────
#     title_style = ParagraphStyle(
#         "CustomTitle",
#         parent=styles["Normal"],
#         fontSize=16,
#         fontName="Helvetica-Bold",
#         textColor=colors.HexColor("#1a1a2e"),
#         alignment=TA_CENTER,
#         spaceAfter=6,
#     )

#     section_style = ParagraphStyle(
#         "SectionHeader",
#         parent=styles["Normal"],
#         fontSize=11,
#         fontName="Helvetica-Bold",
#         textColor=colors.HexColor("#16213e"),
#         spaceBefore=10,
#         spaceAfter=4,
#         borderPadding=(0, 0, 2, 0),
#     )

#     body_style = ParagraphStyle(
#         "CustomBody",
#         parent=styles["Normal"],
#         fontSize=10,
#         fontName="Helvetica",
#         textColor=colors.HexColor("#2d2d2d"),
#         leading=15,
#         spaceAfter=3,
#     )

#     bullet_style = ParagraphStyle(
#         "CustomBullet",
#         parent=styles["Normal"],
#         fontSize=10,
#         fontName="Helvetica",
#         textColor=colors.HexColor("#2d2d2d"),
#         leading=15,
#         leftIndent=12,
#         spaceAfter=2,
#     )

#     # ── Build Content ────────────────────────────────
#     story = []

#     # Title
#     story.append(Paragraph(title, title_style))
#     story.append(Spacer(1, 4 * mm))

#     # Parse lines and style them
#     lines = content.split("\n")

#     for line in lines:
#         stripped = line.strip()

#         if not stripped:
#             story.append(Spacer(1, 2 * mm))
#             continue

#         # Section headers — ALL CAPS or ends with ":"
#         if (stripped.isupper() and len(stripped) > 3) or (stripped.endswith(":") and len(stripped) < 40):
#             story.append(Paragraph(stripped, section_style))

#         # Bullet points
#         elif stripped.startswith(("•", "-", "*")):
#             clean = stripped.lstrip("•-* ").strip()
#             # Escape special XML chars
#             clean = clean.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
#             story.append(Paragraph(f"• {clean}", bullet_style))

#         # Regular body text
#         else:
#             safe = stripped.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
#             story.append(Paragraph(safe, body_style))

#     doc.build(story)
#     buffer.seek(0)
#     return buffer.read()


# from reportlab.lib.pagesizes import LETTER
# from reportlab.lib.styles import ParagraphStyle
# from reportlab.lib.units import inch
# from reportlab.lib import colors
# from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable
# from reportlab.lib.enums import TA_LEFT, TA_CENTER
# import io
# import re


# def text_to_pdf(content: str, title: str = "Document") -> bytes:
#     """
#     Converts tailored resume text into a LaTeX-style professional PDF.
#     Mimics the clean academic resume format with section rules, bold headers etc.
#     """
#     buffer = io.BytesIO()

#     doc = SimpleDocTemplate(
#         buffer,
#         pagesize=LETTER,
#         rightMargin=0.6 * inch,
#         leftMargin=0.6 * inch,
#         topMargin=0.5 * inch,
#         bottomMargin=0.5 * inch,
#     )

#     # ── Styles ───────────────────────────────────────
#     name_style = ParagraphStyle(
#         "Name",
#         fontSize=22,
#         fontName="Helvetica-Bold",
#         textColor=colors.HexColor("#130810"),
#         alignment=TA_CENTER,
#         spaceAfter=2,
#     )

#     contact_style = ParagraphStyle(
#         "Contact",
#         fontSize=9,
#         fontName="Helvetica",
#         textColor=colors.HexColor("#2E2E2E"),
#         alignment=TA_CENTER,
#         spaceAfter=6,
#     )

#     section_style = ParagraphStyle(
#         "Section",
#         fontSize=11,
#         fontName="Helvetica-Bold",
#         textColor=colors.HexColor("#0F4539"),
#         spaceBefore=10,
#         spaceAfter=3,
#         leading=14,
#     )

#     job_title_style = ParagraphStyle(
#         "JobTitle",
#         fontSize=10,
#         fontName="Helvetica-Bold",
#         textColor=colors.HexColor("#130810"),
#         spaceAfter=0,
#         leading=14,
#     )

#     job_meta_style = ParagraphStyle(
#         "JobMeta",
#         fontSize=9,
#         fontName="Helvetica-Oblique",
#         textColor=colors.HexColor("#0F4539"),
#         spaceAfter=2,
#         leading=12,
#     )

#     bullet_style = ParagraphStyle(
#         "Bullet",
#         fontSize=9,
#         fontName="Helvetica",
#         textColor=colors.HexColor("#2E2E2E"),
#         leftIndent=14,
#         spaceAfter=2,
#         leading=13,
#     )

#     body_style = ParagraphStyle(
#         "Body",
#         fontSize=9,
#         fontName="Helvetica",
#         textColor=colors.HexColor("#2E2E2E"),
#         spaceAfter=2,
#         leading=13,
#     )

#     skills_label_style = ParagraphStyle(
#         "SkillLabel",
#         fontSize=9,
#         fontName="Helvetica-Bold",
#         textColor=colors.HexColor("#130810"),
#         spaceAfter=2,
#         leading=13,
#     )

#     # ── Parse and Build Story ─────────────────────────
#     story = []
#     lines = content.split("\n")

#     i = 0
#     in_experience = False

#     while i < len(lines):
#         line = lines[i]
#         stripped = line.strip()

#         if not stripped:
#             story.append(Spacer(1, 3))
#             i += 1
#             continue

#         # ── Candidate Name (first non-empty line) ────
#         if i == 0 or (i < 3 and stripped and not any(c in stripped for c in ["•", "-", "|", "@"])):
#             story.append(Paragraph(stripped, name_style))
#             i += 1
#             continue

#         # ── Contact line ─────────────────────────────
#         if i < 5 and any(c in stripped for c in ["+91", "@", "linkedin", "github", "noida", "delhi", "india"]):
#             safe = _safe(stripped)
#             story.append(Paragraph(safe, contact_style))
#             i += 1
#             continue

#         # ── Section Headers (ALL CAPS) ────────────────
#         if stripped.isupper() and len(stripped) > 3 and not stripped.startswith("•"):
#             story.append(Spacer(1, 4))
#             story.append(Paragraph(stripped, section_style))
#             story.append(HRFlowable(
#                 width="100%",
#                 thickness=0.8,
#                 color=colors.HexColor("#0E5484"),
#                 spaceAfter=4
#             ))
#             in_experience = stripped in ["EXPERIENCE", "PROJECTS", "EDUCATION"]
#             i += 1
#             continue

#         # ── Job/Project heading lines (contain | or dates) ──
#         if in_experience and (re.search(r'\d{4}', stripped) or "|" in stripped):
#             # Try to split company | date
#             safe = _safe(stripped)
#             story.append(Paragraph(safe, job_title_style))
#             i += 1
#             # Next line might be role/location
#             if i < len(lines) and lines[i].strip() and not lines[i].strip().startswith("•"):
#                 next_line = lines[i].strip()
#                 if not next_line.isupper():
#                     story.append(Paragraph(_safe(next_line), job_meta_style))
#                     i += 1
#             continue

#         # ── Bullet points ────────────────────────────
#         if stripped.startswith(("•", "-", "*")):
#             clean = stripped.lstrip("•-* ").strip()
#             clean = _apply_bold(clean)
#             story.append(Paragraph(f"• {clean}", bullet_style))
#             i += 1
#             continue

#         # ── Skills lines (Label: content) ────────────
#         if ":" in stripped and len(stripped.split(":")[0]) < 40:
#             parts = stripped.split(":", 1)
#             label = _safe(parts[0].strip()) + ":"
#             value = _safe(parts[1].strip()) if len(parts) > 1 else ""
#             combined = f"<b>{label}</b> {value}"
#             story.append(Paragraph(combined, body_style))
#             i += 1
#             continue

#         # ── Regular body text ─────────────────────────
#         safe = _apply_bold(_safe(stripped))
#         story.append(Paragraph(safe, body_style))
#         i += 1

#     doc.build(story)
#     buffer.seek(0)
#     return buffer.read()


# def _safe(text: str) -> str:
#     """Escape XML special characters for ReportLab."""
#     return (text
#             .replace("&", "&amp;")
#             .replace("<", "&lt;")
#             .replace(">", "&gt;")
#             .replace('"', "&quot;"))


# def _apply_bold(text: str) -> str:
#     """
#     Wraps text in **...** with <b> tags for ReportLab.
#     Also bolds common resume keywords automatically.
#     """
#     # Handle explicit **bold** markers
#     text = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', text)

#     # Auto-bold common tech keywords
#     keywords = [
#         "LangGraph", "LangChain", "FastAPI", "Azure", "AWS", "RAG",
#         "GPT-4", "GPT-3.5", "OpenAI", "Tavily", "Python", "vLLM",
#         "MLOps", "CI/CD", "Docker", "Redis", "FAISS", "Pinecone",
#         "PubMed", "Unsloth", "Streamlit", "PostgreSQL", "MongoDB",
#     ]
#     for kw in keywords:
#         text = re.sub(rf'\b({re.escape(kw)})\b', r'<b>\1</b>', text)

#     return text



from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable
from reportlab.lib.enums import TA_CENTER, TA_LEFT
import io
import re


def text_to_pdf(content: str, title: str = "Document") -> bytes:
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer, pagesize=LETTER,
        rightMargin=0.6*inch, leftMargin=0.6*inch,
        topMargin=0.5*inch, bottomMargin=0.5*inch,
    )

    # ── Styles ───────────────────────────────────────
    # Title style — smaller font so long titles don't overflow
    title_style = ParagraphStyle("Title", fontSize=14, fontName="Helvetica-Bold",
        textColor=colors.HexColor("#130810"), alignment=TA_CENTER,
        spaceAfter=8, leading=18, wordWrap='LTR')

    name_style = ParagraphStyle("Name", fontSize=20, fontName="Helvetica-Bold",
        textColor=colors.HexColor("#130810"), alignment=TA_CENTER,
        spaceAfter=1, leading=24)

    contact_style = ParagraphStyle("Contact", fontSize=9, fontName="Helvetica",
        textColor=colors.HexColor("#2E2E2E"), alignment=TA_CENTER, spaceAfter=6)

    section_style = ParagraphStyle("Section", fontSize=11, fontName="Helvetica-Bold",
        textColor=colors.HexColor("#0F4539"), spaceBefore=10, spaceAfter=3, leading=14)

    h3_style = ParagraphStyle("H3", fontSize=10, fontName="Helvetica-Bold",
        textColor=colors.HexColor("#130810"), spaceBefore=6, spaceAfter=2, leading=14)

    job_title_style = ParagraphStyle("JobTitle", fontSize=10, fontName="Helvetica-Bold",
        textColor=colors.HexColor("#130810"), spaceAfter=0, leading=14)

    bullet_style = ParagraphStyle("Bullet", fontSize=9, fontName="Helvetica",
        textColor=colors.HexColor("#2E2E2E"), leftIndent=14, spaceAfter=2, leading=13)

    body_style = ParagraphStyle("Body", fontSize=9, fontName="Helvetica",
        textColor=colors.HexColor("#2E2E2E"), spaceAfter=2, leading=13)

    # ── Build story ──────────────────────────────────
    story = []
    lines = content.split("\n")

    # Track if we've seen the first H1 (document title)
    title_done = False

    for raw_line in lines:
        stripped = raw_line.strip()
        if not stripped:
            story.append(Spacer(1, 3))
            continue

        # ── Strip ALL trailing/leading asterisks first ──
        stripped = re.sub(r'\*+$', '', stripped).strip()
        stripped = re.sub(r'^\*+\s*', '', stripped).strip()
        if not stripped:
            continue

        # ── H1: # ────────────────────────────────────
        if re.match(r'^#\s+', stripped) and not re.match(r'^##', stripped):
            text = re.sub(r'^#+\s*', '', stripped).strip()
            text = _clean(text)
            if not title_done:
                # Use title_style (smaller, wraps properly, no overflow)
                story.append(Paragraph(_s(text), title_style))
                title_done = True
            else:
                story.append(Spacer(1, 4))
                story.append(Paragraph(_s(text), section_style))
                story.append(HRFlowable(width="100%", thickness=0.8,
                    color=colors.HexColor("#0E5484"), spaceAfter=4))
            continue

        # ── H2: ## ───────────────────────────────────
        if re.match(r'^##\s+', stripped) and not re.match(r'^###', stripped):
            text = re.sub(r'^#+\s*', '', stripped).strip()
            text = _clean(text)
            story.append(Spacer(1, 4))
            story.append(Paragraph(_s(text), section_style))
            story.append(HRFlowable(width="100%", thickness=0.8,
                color=colors.HexColor("#0E5484"), spaceAfter=4))
            continue

        # ── H3: ### ──────────────────────────────────
        if re.match(r'^###\s+', stripped):
            text = re.sub(r'^#+\s*', '', stripped).strip()
            text = _clean(text)
            story.append(Paragraph(_ib(_s(text)), h3_style))
            continue

        # ── ALL CAPS section (resume) ─────────────────
        if stripped.isupper() and len(stripped) > 2 and not stripped.startswith("•"):
            story.append(Spacer(1, 4))
            story.append(Paragraph(_s(stripped), section_style))
            story.append(HRFlowable(width="100%", thickness=0.8,
                color=colors.HexColor("#0E5484"), spaceAfter=4))
            continue

        # ── Bullet ───────────────────────────────────
        if re.match(r'^[-*•]\s+', stripped):
            text = re.sub(r'^[-*•]\s+', '', stripped).strip()
            text = _clean(text)
            story.append(Paragraph(f"• {_ib(_s(text))}", bullet_style))
            continue

        # ── Contact line ─────────────────────────────
        if any(x in stripped.lower() for x in ["+91", "@gmail", "linkedin", "github",
                                                 "noida", "uttar pradesh", "delhi"]):
            story.append(Paragraph(_s(_clean(stripped)), contact_style))
            continue

        # ── Name line (short, after title, no special chars) ─
        if title_done and len(stripped) < 40 and not any(c in stripped for c in
                [".", ":", "|", "-", "•", "@", "/"]) and stripped[0].isupper():
            # Could be candidate name — use name style
            story.append(Paragraph(_s(_clean(stripped)), name_style))
            continue

        # ── Job line with date ────────────────────────
        if re.search(r'\d{4}', stripped) and "|" in stripped:
            story.append(Paragraph(_s(_clean(stripped)), job_title_style))
            continue

        # ── Skills: Label: value ──────────────────────
        colon = stripped.find(":")
        if 0 < colon < 40 and not stripped.startswith('"') and not stripped.startswith("•"):
            label = _clean(stripped[:colon].strip())
            value = _clean(stripped[colon+1:].strip())
            if value:
                story.append(Paragraph(
                    f"<b>{_s(label)}:</b> {_ib(_s(value))}", body_style))
            else:
                story.append(Paragraph(f"<b>{_s(label)}</b>", body_style))
            continue

        # ── Regular body ──────────────────────────────
        story.append(Paragraph(_ib(_s(_clean(stripped))), body_style))

    doc.build(story)
    buffer.seek(0)
    return buffer.read()


def _clean(text: str) -> str:
    """Remove ALL markdown symbols completely."""
    text = re.sub(r'\*\*(.+?)\*\*', r'\1', text)
    text = re.sub(r'\*(.+?)\*', r'\1', text)
    text = re.sub(r'__(.+?)__', r'\1', text)
    text = re.sub(r'`(.+?)`', r'\1', text)
    text = re.sub(r'^#+\s*', '', text)
    text = re.sub(r'\*+$', '', text)
    text = re.sub(r'^\*+\s*', '', text)
    text = re.sub(r'^>\s*', '', text)
    return text.strip()


def _ib(text: str) -> str:
    """Inline bold: **x** → <b>x</b> + auto-bold tech keywords."""
    parts = re.split(r'\*\*(.+?)\*\*', text)
    result = "".join(
        f"<b>{p}</b>" if i % 2 == 1 else p
        for i, p in enumerate(parts)
    )
    for kw in ["LangGraph","LangChain","FastAPI","Azure","AWS","RAG","GPT-4o",
               "GPT-4","OpenAI","vLLM","MLOps","CI/CD","Docker","Redis","FAISS",
               "Pinecone","PubMed","Unsloth","Streamlit","PostgreSQL","MongoDB",
               "Tavily","Python","GitHub Actions","FastAPI"]:
        result = re.sub(
            rf'(?<![>;])\b({re.escape(kw)})\b(?![^<]*<\/b>)',
            r'<b>\1</b>', result)
    return result


def _s(text: str) -> str:
    """XML escape."""
    return (text.replace("&","&amp;").replace("<","&lt;")
                .replace(">","&gt;").replace('"',"&quot;"))