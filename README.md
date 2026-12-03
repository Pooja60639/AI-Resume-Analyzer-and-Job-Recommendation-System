# AI Resume Analyzer and Job Recommendation System

An educational Streamlit application that reads PDF/DOCX resumes, extracts 40+ technical skills, compares them with 8 predefined roles using TF-IDF cosine similarity and skill coverage, recommends three roles, identifies missing skills, and generates a learning roadmap.

## Windows VS Code setup

```powershell
cd ai_resume_analyzer
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

If `py -3.10` is unavailable, use `python -m venv .venv` with Python 3.10 or newer. Open the local URL shown by Streamlit (usually http://localhost:8501).

## Test

```powershell
python -m unittest discover -s tests -v
```

## How it works

1. Upload a selectable-text PDF or DOCX up to 5 MB.
2. Parse all PDF pages or DOCX paragraphs/tables in memory.
3. Normalize text and match dictionary skills using token boundaries and aliases.
4. Compare detected job skills against role descriptions with TF-IDF cosine similarity.
5. Estimate score = 70% required-skill coverage + 30% TF-IDF cosine similarity; display top 3 roles.
6. List missing keywords and suggest up to four weekly learning activities.
7. Download a JSON analysis report; the app does not persist uploaded resumes.

## Deploy

Create a new GitHub repository, commit the project excluding `.env` and private resumes, then create a Streamlit Community Cloud app selecting `app.py` and `requirements.txt`. Publishing and a live URL require your own GitHub/Streamlit accounts; they are not created by this ZIP.

## Limitations and responsible use

Scores are educational heuristics, not employment probabilities. Keywords may miss synonyms, implicit ability or image-only PDFs. The tool does not assess proficiency and is not suitable for automated hiring or rejection. Protected characteristics are not extracted for matching. Never upload confidential resumes to public repositories. Sample resumes contain fictitious profiles.

## Project contents

`app.py`, `resume_parser.py`, `text_cleaner.py`, `skill_extractor.py`, `job_matcher.py`, `roadmap_generator.py`, `data/`, `sample_resumes/`, `tests/`, `reports/`, `PROJECT_REPORT.pdf`, `workflow.txt`, `test_cases.csv`.
