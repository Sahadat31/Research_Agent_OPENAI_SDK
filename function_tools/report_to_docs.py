"""
This tool takes research report data and generates both a LaTeX `.tex` file and a PDF file.
It uses Pandoc to convert Markdown content into standalone LaTeX and PDF, explicitly pointing at the system's `pdflatex` executable.
"""
from agents import function_tool
from pathlib import Path
from agent_tools.writer_agent import ReportData
from datetime import date
from pydantic import BaseModel, Field
import shutil
import pypandoc
import os

# Ensure output directories exist
TEX_DIR = Path("reports/tex")
PDF_DIR = Path("reports/pdf")
TEX_DIR.mkdir(parents=True, exist_ok=True)
PDF_DIR.mkdir(parents=True, exist_ok=True)

class FilePaths(BaseModel):
    tex_path: str = Field(description="Absolute path to the generated .tex file.")
    pdf_path: str = Field(description="Absolute path to the generated .pdf file.")

@function_tool
async def save_report_as_files(data: ReportData):
    """
    Expects `data = {"report": {...fields of ReportData...}}`.
    Returns a FilePaths model containing the paths to the generated files.
    """
    # 1. Extract and validate report data
    if not isinstance(data, ReportData):
        raw = data.get("report")
        if not isinstance(raw, dict):
            raise ValueError("Expected a dict under 'report' key")
        report = ReportData(**raw)
    else:
        report = data

    # 2. Locate pdflatex
    pdflatex_exe = shutil.which("pdflatex") or rf"{os.getenv('PDF_LATEX_LOCAL_PATH')}"
    if pdflatex_exe is None:
        raise RuntimeError("pdflatex not found on PATH. Install MiKTeX or TeX Live.")

    # 3. Generate standalone LaTeX via Pandoc
    tex_content = pypandoc.convert_text(
        report.content,
        to="latex",
        format="md",
        extra_args=["--standalone"]
    )
    if not tex_content.strip():
        raise RuntimeError("Pandoc produced empty LaTeX output.")

    # 4. Save .tex file with timestamp
    safe_title = "report"
    timestamp = date.today().strftime("%Y%m%d_%H%M%S")
    tex_filename = f"{safe_title}_{timestamp}.tex"
    tex_path = TEX_DIR / tex_filename
    tex_path.write_text(tex_content, encoding="utf-8")

    # 5. Generate PDF via Pandoc with explicit engine
    pdf_filename = f"{safe_title}_{timestamp}.pdf"
    pdf_path = PDF_DIR / pdf_filename
    extra_args = [
        "--standalone",
        f"--pdf-engine={pdflatex_exe}",
        f"--metadata=title:{report.title}",
        "--metadata=author:Automated Research Agent",
        f"--metadata=date:{date.today().strftime('%d-%m-%Y')}"
    ]
    pypandoc.convert_text(
        report.content,
        to="pdf",
        format="md",
        outputfile=str(pdf_path),
        extra_args=extra_args
    )
    if not pdf_path.exists():
        raise RuntimeError("Pandoc failed to produce PDF.")

    # 6. Return both paths
    return FilePaths(
        tex_path=str(tex_path.resolve()),
        pdf_path=str(pdf_path.resolve())
    )
