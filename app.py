
import streamlit as st

from resume_analyzer import analyze_resume
from job_matcher import match_job
from career_agent import (
    generate_learning_plan,
    generate_application_message
)
from rag_pipeline import (
    add_to_knowledge_base,
    ask_career_question
)
from web_search import search_jobs


# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="Agentic AI Career & Job Analytics",
    page_icon="🚀",
    layout="wide"
)


# ----------------------------------
# SESSION STATE
# ----------------------------------

if "resume_data" not in st.session_state:
    st.session_state.resume_data = None

if "match_result" not in st.session_state:
    st.session_state.match_result = None

if "job_description" not in st.session_state:
    st.session_state.job_description = ""

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# ----------------------------------
# SIDEBAR
# ----------------------------------

st.sidebar.title("🚀 Career AI Assistant")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Resume Analysis",
        "Job Matching",
        "Career Learning Plan",
        "Job Search",
        "Application Message",
        "Ask AI Assistant"
    ]
)

st.sidebar.divider()

st.sidebar.info(
    "AI-powered career guidance using "
    "Python, LangChain, Ollama and ChromaDB."
)


# ----------------------------------
# DASHBOARD
# ----------------------------------

if page == "Dashboard":

    st.title("🚀 Agentic AI Career & Job Analytics")

    st.subheader("Welcome to AI Career Assistant")

    st.write(
        "Your personal AI-powered career assistant "
        "for resume analysis, job matching and career growth."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("AI Modules", "6")
    col2.metric("Language Model", "Llama 3.2")
    col3.metric("Vector Database", "ChromaDB")

    st.divider()

    st.subheader("Available Features")

    c1, c2 = st.columns(2)

    with c1:
        st.markdown("""
        ### 📄 Resume Analysis

        - Upload PDF resume
        - Extract technical skills
        - Read education and experience
        """)

        st.markdown("""
        ### 🎯 Job Matching

        - Compare resume with job descriptions
        - Calculate matching percentage
        - Identify missing skills
        """)

        st.markdown("""
        ### 📚 Career Learning Plan

        - Personalized learning roadmap
        - Weekly learning schedule
        - Project recommendations
        """)

    with c2:
        st.markdown("""
        ### 🌐 Job Search

        - Search job opportunities
        - Find internship listings
        - Explore relevant links
        """)

        st.markdown("""
        ### ✉️ Application Generator

        - Generate application messages
        - Create professional emails
        """)

        st.markdown("""
        ### 🤖 AI Career Chatbot

        - Ask questions about your resume
        - Retrieve job-related information
        - Get AI-generated answers
        """)

    st.divider()

    if st.session_state.resume_data:
        st.success("Resume uploaded and analyzed successfully!")
    else:
        st.info("Start by uploading your resume.")


# ----------------------------------
# RESUME ANALYSIS
# ----------------------------------

elif page == "Resume Analysis":

    st.title("📄 Resume Analyzer")

    st.write("Upload your resume in PDF format.")

    pdf_file = st.file_uploader(
        "Choose your PDF resume",
        type=["pdf"]
    )

    if st.button("Analyze Resume"):

        if pdf_file is None:

            st.warning("Please upload your resume first.")

        else:

            try:
                with st.spinner("Analyzing your resume..."):

                    result = analyze_resume(pdf_file)

                    if not result["resume_text"].strip():
                        st.error(
                            "No readable text found. "
                            "Please upload a text-based PDF."
                        )
                    else:
                        st.session_state.resume_data = result

                        # Save resume in ChromaDB
                        add_to_knowledge_base(
                            result["resume_text"],
                            source="uploaded_resume"
                        )

                        st.success(
                            "Resume analyzed and saved "
                            "to AI knowledge base!"
                        )

            except Exception as e:
                st.error(f"Resume analysis error: {e}")

    if st.session_state.resume_data:

        result = st.session_state.resume_data

        st.divider()

        st.subheader("Extracted Resume Skills")

        st.metric(
            "Total Skills Found",
            result["total_skills"]
        )

        if result["skills"]:
            st.write(", ".join(result["skills"]))
        else:
            st.warning("No matching technical skills found.")

        st.subheader("Resume Content")

        st.text_area(
            "Extracted Text",
            result["resume_text"],
            height=250
        )


# ----------------------------------
# JOB MATCHING
# ----------------------------------

elif page == "Job Matching":

    st.title("🎯 Resume and Job Matching")

    st.write(
        "Compare your resume skills with the "
        "requirements of a job or internship."
    )

    job_description = st.text_area(
        "Paste Job or Internship Description",
        value=st.session_state.job_description,
        height=200
    )

    if st.button("Match My Skills"):

        if not st.session_state.resume_data:

            st.warning("Please analyze your resume first.")

        elif not job_description.strip():

            st.warning("Please enter a job description.")

        else:

            try:
                with st.spinner("Comparing your skills..."):

                    result = match_job(
                        st.session_state.resume_data["skills"],
                        job_description
                    )

                    st.session_state.match_result = result
                    st.session_state.job_description = job_description

                    # Save job description in ChromaDB
                    add_to_knowledge_base(
                        job_description,
                        source="job_description"
                    )

                st.success(
                    "Job matching completed! "
                    "Job description saved to RAG database."
                )

            except Exception as e:
                st.error(f"Job matching error: {e}")

    if st.session_state.match_result:

        result = st.session_state.match_result

        st.divider()

        st.subheader("Job Match Result")

        percentage = result["match_percentage"]

        st.metric(
            "Resume Match Percentage",
            f"{percentage}%"
        )

        st.progress(int(percentage))

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("✅ Matched Skills")

            if result["matched_skills"]:
                for skill in result["matched_skills"]:
                    st.write(f"✓ {skill}")
            else:
                st.write("No matching skills found.")

        with col2:
            st.subheader("❌ Missing Skills")

            if result["missing_skills"]:
                for skill in result["missing_skills"]:
                    st.write(f"• {skill}")
            else:
                st.success("No missing skills identified.")

        st.subheader("Required Skills")

        st.write(result["required_skills"])


# ----------------------------------
# CAREER LEARNING PLAN
# ----------------------------------

elif page == "Career Learning Plan":

    st.title("📚 Personalized Career Learning Plan")

    st.write(
        "Generate an AI learning roadmap based on "
        "the skills required for your target job."
    )

    role = st.text_input(
        "Enter Target Job Role",
        placeholder="Example: Data Analyst"
    )

    default_missing = ""

    if st.session_state.match_result:
        default_missing = ", ".join(
            st.session_state.match_result["missing_skills"]
        )

    missing_skills = st.text_input(
        "Missing Skills",
        value=default_missing,
        placeholder="Example: SQL, Power BI, Excel"
    )

    if st.button("Generate Learning Plan"):

        if not role.strip() or not missing_skills.strip():

            st.warning("Enter the job role and missing skills.")

        else:

            skills = [
                skill.strip()
                for skill in missing_skills.split(",")
                if skill.strip()
            ]

            try:
                with st.spinner("AI is creating your learning plan..."):

                    plan = generate_learning_plan(
                        skills,
                        role
                    )

                st.subheader("Your Personalized Learning Roadmap")

                st.markdown(plan)

            except Exception as e:
                st.error(f"Learning plan error: {e}")


# ----------------------------------
# JOB SEARCH
# ----------------------------------

elif page == "Job Search":

    st.title("🌐 Job and Internship Search")

    role = st.text_input(
        "Enter Job Role",
        value="Python Developer Internship"
    )

    location = st.text_input(
        "Enter Location",
        value="India"
    )

    if st.button("Search Opportunities"):

        if not role.strip():

            st.warning("Please enter a job role.")

        else:

            try:
                with st.spinner("Searching for opportunities..."):

                    jobs = search_jobs(role, location)

                if jobs:

                    st.success(
                        f"Found {len(jobs)} search results."
                    )

                    for index, job in enumerate(jobs, 1):

                        with st.expander(
                            f"{index}. {job['title']}"
                        ):

                            st.write(job["description"])

                            if job["link"]:
                                st.markdown(
                                    f"[View Opportunity]({job['link']})"
                                )

                else:
                    st.warning("No search results found.")

            except Exception as e:
                st.error(f"Job search error: {e}")


# ----------------------------------
# APPLICATION MESSAGE
# ----------------------------------

elif page == "Application Message":

    st.title("✉️ Application Message Generator")

    name = st.text_input(
        "Your Name",
        placeholder="Enter your name"
    )

    role = st.text_input(
        "Job or Internship Role",
        placeholder="Example: Data Analyst Intern"
    )

    skills = st.text_input(
        "Your Skills",
        placeholder="Python, SQL, Excel"
    )

    if st.button("Generate Application Message"):

        if not name.strip() or not role.strip() or not skills.strip():

            st.warning("Please fill in all fields.")

        else:

            skill_list = [
                skill.strip()
                for skill in skills.split(",")
                if skill.strip()
            ]

            try:
                with st.spinner("Generating application message..."):

                    message = generate_application_message(
                        name,
                        role,
                        skill_list
                    )

                st.subheader("Your Application Message")

                st.markdown(message)

                st.download_button(
                    "Download Application Message",
                    data=message,
                    file_name="application_message.txt",
                    mime="text/plain"
                )

            except Exception as e:
                st.error(f"Message generation error: {e}")


# ----------------------------------
# AI CAREER CHATBOT WITH RAG
# ----------------------------------

elif page == "Ask AI Assistant":

    st.title("🤖 AI Career Assistant")

    st.write(
        "Ask questions about your uploaded resume, "
        "job descriptions and career information."
    )

    # Display previous conversation
    for chat in st.session_state.chat_history:

        with st.chat_message(chat["role"]):
            st.markdown(chat["content"])

    question = st.chat_input(
        "Ask your career-related question..."
    )

    if question:

        st.session_state.chat_history.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            try:
                with st.spinner("Searching career knowledge base..."):

                    answer = ask_career_question(question)

                st.markdown(answer)

                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:

                error_message = f"AI Assistant error: {e}"

                st.error(error_message)

                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": error_message
                })


# ----------------------------------
# FOOTER
# ----------------------------------

st.sidebar.divider()

st.sidebar.caption(
    "Agentic AI Career & Job Analytics | "
    "Built with Python, LangChain, Ollama, "
    "ChromaDB and Streamlit"
)
