import streamlit as st
import os
import io
import PyPDF2
from google import genai
from dotenv import load_dotenv
from __init__ import main
load_dotenv()
st.set_page_config(page_title="AI Resume Critiquer", page_icon="📃", layout="centered")

st.title("AI Resume Critiquer")

st.markdown("Upload your resume and get AI-Powered feedback to your needs")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
uploaded_file = st.file_uploader("Upload your resume (PDF to TXT)", type=["pdf","txt"])
job_role = st.text_input("Enter the job role your're targeting (optional)")
analyze = st.button("Analyze Resume")
def extract_context_from_pdf(upload):
    pdf_reader = PyPDF2.PdfReader(upload)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text() + "\n"
    return text
    
def extract_context_from_file(upload):
    if upload.type == "application/pdf":
        return extract_context_from_pdf(io.BytesIO(upload.read()))
    return upload.read().decode("utf-8")
if analyze and uploaded_file:
    try:
        file_content = extract_context_from_file(upload=uploaded_file)
        if not file_content.strip():
            st.error("File does not have any content...")
            st.stop()
        prompt = f"""
            You are an expert technical recruiter and ATS resume reviewer.

            Analyse the following resume carefully.

            RESUME CONTENT:
            {file_content}

            Provide your analysis in the following sections:

            1. Professional Summary
            2. Technical Skills Assessment
            3. Education Analysis
            4. Internship and Experience Assessment
            5. Projects Evaluation
            6. ATS Compatibility
            7. Strengths
            8. Weaknesses
            9. Missing Skills and Keywords
            10. Actionable Improvement Suggestions
            11. Overall Resume Score (out of 100)

            Important instructions:
            - Analyse only the provided resume.
            - Do not invent qualifications or experience.
            - Give specific and practical feedback.
            - Consider the candidate's experience level.
            - Do not provide generic AI explanations.
            """
        client = genai.Client()
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
            config=genai.types.GenerateContentConfig(
                max_output_tokens=2000,
            ),
        )
        st.markdown("### Analysis Results")
        st.markdown(response.text)
    except Exception as e:
         print(e)
    finally:
        main()
              
    