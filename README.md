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
<img width="1362" height="640" alt="image" src="https://github.com/user-attachments/assets/4fb29abc-895e-462a-aa0c-c27e801d8020" />
<img width="1364" height="695" alt="image" src="https://github.com/user-attachments/assets/c1476eac-40b4-401e-b24b-3e0db71fb79e" />
<img width="1361" height="684" alt="image" src="https://github.com/user-attachments/assets/efe51a48-f1f8-4ad4-94b2-2e70b14289ab" />


