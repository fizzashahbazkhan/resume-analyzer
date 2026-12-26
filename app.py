import os

import streamlit as st

from analysis import ai_analysis, ats_checks, extract_text, final_score, keyword_match


def get_api_key():
    try:
        return st.secrets["GROQ_API_KEY"]
    except Exception:
        return os.getenv("GROQ_API_KEY")


st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄")
st.title("📄 AI Resume Analyzer")
st.caption("Your resume text is sent to Groq for analysis. The ATS score is an estimate.")

pdf = st.file_uploader("Upload your resume (PDF)", type="pdf")
job = st.text_area("Paste a job description (optional)", height=180)

if st.button("Analyze", type="primary", disabled=pdf is None):
    try:
        text = extract_text(pdf)
    except Exception:
        st.error("This PDF could not be read. Try exporting it again.")
        st.stop()
    if not text:
        st.error("No text found. Scanned or image-only resumes are not supported.")
        st.stop()

    key = get_api_key()
    if not key:
        st.error("GROQ_API_KEY is not set. See the README.")
        st.stop()

    try:
        from groq import Groq

        with st.spinner("Analyzing..."):
            result = ai_analysis(Groq(api_key=key), text, job)
    except Exception as error:
        st.error(f"AI analysis failed: {error}")
        st.stop()

    checks = ats_checks(text)
    found, missing = keyword_match(text, result.get("jd_keywords", []) if job.strip() else [])
    score = final_score(checks, found, missing)

    st.metric("Estimated ATS score", f"{score}/100")
    st.progress(score / 100)
    with st.expander("How the score was built"):
        for name, passed, points in checks:
            st.write(f"{'✅' if passed else '❌'} {name} ({points} points)")

    left, right = st.columns(2)
    left.subheader("Technical skills")
    left.write(", ".join(result.get("technical_skills", [])) or "None found")
    right.subheader("Soft skills")
    right.write(", ".join(result.get("soft_skills", [])) or "None found")

    if job.strip():
        st.subheader("Job description match")
        st.write(result.get("fit_summary", ""))
        st.success("Found: " + (", ".join(found) or "none"))
        st.warning("Missing: " + (", ".join(missing) or "none"))

    st.subheader("Suggestions")
    for tip in result.get("suggestions", []):
        st.markdown(f"- {tip}")

    with st.expander("Extracted text"):
        st.text(text)
