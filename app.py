import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# ================== ENV SETUP ==================
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Use verified working model
model = genai.GenerativeModel("models/gemini-flash-latest")

# ================== PAGE CONFIG ==================
st.set_page_config(
    page_title="SmartResume Generator",
    layout="centered"
)

# ================== APP HEADER ==================
st.title("📄 SmartResume Generator")
st.write("Create professional, customized, ATS-friendly resumes using AI")

st.divider()

# ================== USER INPUT ==================
st.subheader("Enter Your Details")

name = st.text_input("Full Name")
job_title = st.text_input("Target Job Title")

experience_level = st.selectbox(
    "Experience Level",
    ["Student", "Fresher", "Experienced Professional"]
)

tone = st.selectbox(
    "Resume Tone",
    ["Professional", "Formal", "Creative"]
)

skills = st.text_area(
    "Skills",
    placeholder="Python, SQL, Machine Learning, Communication"
)

experience = st.text_area(
    "Experience / Projects",
    placeholder="Describe internships, projects, or work experience"
)

st.divider()

# ================== RESUME GENERATION ==================
if st.button("Generate Resume"):
    if not name or not job_title:
        st.warning("Please enter at least your Name and Job Title.")
    else:
        with st.spinner("Generating your resume..."):
            prompt = f"""
You are an expert career coach and professional resume writer.

Create a high-quality, ATS-friendly resume using the following details.

Candidate Name: {name}
Target Job Role: {job_title}
Experience Level: {experience_level}
Resume Tone: {tone}

Skills:
{skills}

Experience / Projects:
{experience}

Instructions:
- Use clear section headings
- Keep bullet points concise and achievement-focused
- Use strong action verbs
- Avoid emojis, markdown symbols, or special formatting
- Make the resume suitable for corporate recruiters

Resume Format:
PROFESSIONAL SUMMARY
SKILLS
EXPERIENCE
KEY ACHIEVEMENTS
"""

            response = model.generate_content(prompt)

            st.subheader("📄 Generated Resume")
            st.text_area(
                "You can copy this resume",
                response.text,
                height=450
            )
