# AI Resume Critiquer

AI Resume Critiquer is a Streamlit web application that analyzes PDF or TXT resumes and produces structured, AI-powered feedback for a target role.

The app extracts resume text, sends it to Google's Gemini API, and presents recruiter-style analysis covering content, technical skills, experience, ATS compatibility, strengths, weaknesses, missing keywords, and actionable improvements.

## Features

- Upload resumes in PDF or TXT format
- Optionally specify a target job role
- Extract text from PDF documents with PyPDF2
- Generate structured resume feedback with Google GenAI
- Review technical skills, experience, education, projects, ATS compatibility, and overall score
- Receive practical, resume-specific suggestions

## Tech Stack

- Python 3.12+
- Streamlit
- Google Gen AI SDK
- PyPDF2
- python-dotenv
- uv

## Requirements

- Python 3.12 or newer
- A Google Gemini API key
- uv package manager

## Setup

1. Clone the repository:

```bash
git clone https://github.com/pradyumna106-ship-it/resume-critiquer.git
cd resume-critiquer
```

2. Install dependencies:

```bash
uv sync
```

3. Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

4. Start the application:

```bash
uv run streamlit run src/resume_critiquer/main.py
```

The Streamlit application will open in your browser, usually at `http://localhost:8501`.

## Usage

1. Upload a PDF or TXT resume.
2. Enter the target job role, if applicable.
3. Select **Analyze Resume**.
4. Review the generated feedback and overall resume score.

## Project Structure

```text
resume-critiquer/
├── src/resume_critiquer/
│   ├── __init__.py
│   └── main.py
├── pyproject.toml
├── uv.lock
└── README.md
```

## API Key Security

Keep your Gemini API key private. The project ignores `.env` files in Git through `.gitignore`, so API keys should not be committed to the repository.
