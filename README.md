# Research Agent (OpenAI Agents SDK)

An end-to-end OpenAI Agents SDK project that:

1. **Plans** web searches for a user query  
2. **Performs** the searches in parallel  
3. **Writes** a Markdown report summarizing results  
4. **Exports** the report to LaTeX and PDF  

All orchestration is done via the OpenAI Agents SDK’s `@function_tool` primitives—no LangChain or other frameworks required.

---

## 🚀 Quick Start

### 1. Clone this repo

```bash
git clone https://github.com/you/your-repo.git
cd your-repo
```

### 2. Install python dependencies

```bash
# install uv
pip install uv
uv sync
```

### 3. Create & activate virtual environment

```bash
python -m venv .venv
# Windows (cmd.exe):
.venv\Scripts\activate.bat
# PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate
```

### 4 . Install system tools

Pandoc (for Markdown ↔ LaTeX/PDF conversions)

macOS: brew install pandoc

Ubuntu: sudo apt install pandoc

Windows: download & installer from https://pandoc.org/installing.html

LaTeX engine (pdflatex)

MiKTeX (Windows)

Download & install from https://miktex.org/download

In “MiKTeX Console (Admin)” → Tasks → Refresh file name database & Update formats

Ensure %…\miktex\bin\x64% is in your PATH.

### 5. Configure your API key

create a .env file and set up OPENAI_API_KEY 
also set up a field PDF_LATEX_LOCAL_PATH for your latex exe in case your program fails to collect it 


### 6. Run the app
```bash
uv run python main.py
```

## How it works

Agents + Tools

Each step is a @function_tool-decorated async function.

The Runner loop calls the LLM to decide which tool to run next.

Parallel Searches

The search plan is fanned out into concurrent tasks.

Report Generation

The LLM writes the report in Markdown via writer_agent.py.

Export to LaTeX & PDF

We use pypandoc (with --standalone & --pdf-engine=pdflatex)

Requires both the Pandoc binary and a working pdflatex on your PATH.

### License
MIT © Sahadat Hossain
Feel free to adapt & reuse!