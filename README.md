# Gen AI Cold Email Generator

Generate personalized cold outreach emails for job applications using a job URL, an LLM (Groq), and a small project-matching retrieval system powered by ChromaDB.

## Overview

This project scrapes a job posting page, extracts structured job details, matches relevant portfolio/project links from a local dataset, and drafts a concise cold email in a professional format.

It includes:

- A Streamlit web app UI
- LLM chain for job extraction and email drafting
- ChromaDB-based semantic retrieval for project links
- Utility notebooks for experimentation

## Features

- Scrape job description content from a URL
- Extract role, experience, skills, and description as structured JSON
- Retrieve most relevant project links based on required skills
- Generate short, humanized cold emails with subject line + closing
- Lightweight local setup with Python and Streamlit

## Project Structure

```text
Gen AI Cold Email Generator/
├── app/
│   ├── main.py                  # Streamlit entry point
│   ├── chains.py                # LLM chains (extract + write email)
│   ├── projects.py              # ChromaDB loading and project retrieval
│   ├── utils.py                 # Text cleaning helpers
│   └── resource/
│       └── tech_projects.csv    # Portfolio/project metadata
├── chromadb_tutorial.ipynb
├── email_generator.ipynb
├── groq_tutorial.ipynb
├── requirements.txt
└── README.md
```

## Tech Stack

- Python 3.10+
- Streamlit
- LangChain + Groq API
- ChromaDB
- Pandas

## Setup

1. Clone the repository

```bash
git clone https://github.com/Himu2002/Gen-AI-Cold-Email-Generator.git
cd Gen-AI-Cold-Email-Generator
```

2. Create and activate a virtual environment

```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
```

3. Install dependencies

```bash
pip install -r requirements.txt
```

4. Create a `.env` file in project root

```env
GROQ_API_KEY=your_groq_api_key_here
MODEL_NAME=llama3-70b-8192
```

## Run the App

```bash
streamlit run .\app\main.py
```

Open the local URL shown in terminal (typically `http://localhost:8501`).

## How It Works

1. User submits a job posting URL in Streamlit.
2. `WebBaseLoader` fetches and parses page content.
3. `clean_text` normalizes content.
4. LLM chain (`extract_jobs`) returns structured job info.
5. Projects are loaded in ChromaDB from `tech_projects.csv`.
6. Relevant project links are retrieved via semantic query.
7. LLM chain (`write_mail`) drafts a concise cold email.

## Notes

- The local vector database directory is intentionally ignored in Git.
- Keep your API key in `.env` and never commit it.
- First run may take longer because project vectors are initialized.

## Future Improvements

- Add validation for invalid/blocked job URLs
- Add retry and fallback for parser/LLM failures
- Add tests for extraction and email prompt outputs
- Add Docker support for one-command deployment

## License

This project is for educational and portfolio purposes.
