
from langchain_ollama import ChatOllama


# Connect to local AI model
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0.7
)


def generate_learning_plan(missing_skills, job_role):

    skills = ", ".join(missing_skills)

    prompt = f"""
    You are an expert AI career advisor.

    Target Job Role: {job_role}

    Missing Skills:
    {skills}

    Create a beginner-friendly personalized learning plan.

    Include:
    1. Skills to learn
    2. Learning roadmap
    3. Weekly study schedule
    4. Practical projects
    5. Free learning resources

    Use simple English.
    """

    response = llm.invoke(prompt)

    return response.content


def generate_application_message(name, job_role, skills):

    prompt = f"""
    Write a professional internship application message.

    Applicant Name: {name}
    Job Role: {job_role}
    Applicant Skills: {", ".join(skills)}

    Write a short and professional message.
    Do not invent qualifications or experience.
    """

    response = llm.invoke(prompt)

    return response.content
