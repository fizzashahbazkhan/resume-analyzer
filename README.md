# AI Resume Analyzer

Upload a PDF resume to get skills, suggestions, an estimated ATS score and a job description match.

## Run locally
1. `pip install -r requirements.txt`
2. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and add your key from console.groq.com
3. `streamlit run app.py`

## Deploy
Push to GitHub, create an app at share.streamlit.io with `app.py`, and add `GROQ_API_KEY` under the app's Secrets.

## How the analysis works
1. PyPDF extracts the text.
2. The Groq model `openai/gpt-oss-120b` returns JSON: skills, suggestions and job keywords.
3. Python checks structure (contact details, sections, links, length, numbers) for up to 100 points.
4. With a job description, Python looks for each keyword in the resume. The score is the average of the structure points and the keyword match percentage.

The score is an estimate. Real ATS products work differently. Scanned PDFs are not supported.

## Screenshots
Add your screenshots here.
