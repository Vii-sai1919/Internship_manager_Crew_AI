import os
import fitz  # PyMuPDF
from crewai_tools import SerperDevTool
from crewai.tools import BaseTool
from pydantic import BaseModel, Field


# ══════════════════════════════════════════════
# TOOL 1 — Web Search
# Requires SERPER_API_KEY in .env
# Free key at: https://serper.dev
# ══════════════════════════════════════════════
search_tool = SerperDevTool()


# ══════════════════════════════════════════════
# TOOL 2 — CV Reader (PyMuPDF)
# ══════════════════════════════════════════════
class CVReaderInput(BaseModel):
    cv_path: str = Field(
        default="my_cv.pdf",
        description="Path to the candidate's CV PDF file"
    )


class CVReaderTool(BaseTool):
    name: str = "CV Reader"
    description: str = (
        "Reads the candidate's CV from a PDF file and returns its full text. "
        "Use this to understand the candidate's skills, experience, education, "
        "and background before scoring fit against internship opportunities."
    )
    args_schema: type[BaseModel] = CVReaderInput

    def _run(self, cv_path: str = "my_cv.pdf") -> str:
        try:
            if not os.path.exists(cv_path):
                return (
                    f"Error: CV file not found at '{cv_path}'. "
                    f"Please save your CV as '{cv_path}' in the project root folder."
                )

            doc = fitz.open(cv_path)
            full_text = ""
            for page_num, page in enumerate(doc, start=1):
                text = page.get_text()
                if text.strip():
                    full_text += f"\n--- Page {page_num} ---\n{text}"
            doc.close()

            if not full_text.strip():
                return "Error: No text found in CV. The PDF may be image-based."

            return f"CV Content:\n{full_text}"

        except Exception as e:
            return f"Error reading CV: {str(e)}"


cv_reader_tool = CVReaderTool()
