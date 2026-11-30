
import re
from pypdf import PdfReader


def extract_resume_text(pdf_file):
    """Extract text from an uploaded PDF resume."""
    reader = PdfReader(pdf_file)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


def analyze_resume(pdf_file):
    """Extract basic information and skills from a resume."""

    text = extract_resume_text(pdf_file)

    skills_list = [
        "Python", "Java", "C++", "SQL", "HTML", "CSS",
        "JavaScript", "Machine Learning", "Deep Learning",
        "Artificial Intelligence", "Data Analysis",
        "Power BI", "Excel", "Pandas", "NumPy",
        "Scikit-learn", "TensorFlow", "PyTorch",
        "Flask", "Streamlit", "LangChain",
        "Git", "GitHub", "AWS", "Docker"
    ]

    found_skills = []

    for skill in skills_list:
        pattern = r"\b" + re.escape(skill) + r"\b"

        if re.search(pattern, text, re.IGNORECASE):
            found_skills.append(skill)

    return {
        "resume_text": text,
        "skills": found_skills,
        "total_skills": len(found_skills)
    }
