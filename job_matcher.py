
def match_job(resume_skills, job_description):

    # Common technical skills
    all_skills = [
        "Python", "Java", "C++", "SQL", "HTML", "CSS",
        "JavaScript", "Machine Learning", "Deep Learning",
        "Artificial Intelligence", "Data Analysis",
        "Power BI", "Excel", "Pandas", "NumPy",
        "Scikit-learn", "TensorFlow", "PyTorch",
        "Flask", "Streamlit", "LangChain",
        "Git", "GitHub", "AWS", "Docker"
    ]

    # Find required skills in job description
    required_skills = []

    for skill in all_skills:
        if skill.lower() in job_description.lower():
            required_skills.append(skill)

    # Find matching skills
    matched_skills = []

    for skill in required_skills:
        if skill.lower() in [s.lower() for s in resume_skills]:
            matched_skills.append(skill)

    # Find missing skills
    missing_skills = [
        skill for skill in required_skills
        if skill not in matched_skills
    ]

    # Calculate match percentage
    if len(required_skills) > 0:
        match_percentage = (
            len(matched_skills) / len(required_skills)
        ) * 100
    else:
        match_percentage = 0

    return {
        "required_skills": required_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "match_percentage": round(match_percentage, 2)
    }
