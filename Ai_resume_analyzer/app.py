import streamlit as st
import pdfplumber
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Analyzer")

uploaded_file = st.file_uploader(
    "Upload Resume PDF",
    type=["pdf"]
)

st.subheader("💼 Job Description")

job_description = st.text_area(
    "Paste Job Description Here",
    height=200
)

if uploaded_file:

    text = ""

    with pdfplumber.open(uploaded_file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text

    st.subheader("📄 Resume Content")

    with st.expander("View Resume Text"):
        st.write(text[:3000])

    skills = [
        "Python",
        "Java",
        "C++",
        "SQL",
        "Git",
        "GitHub",
        "Machine Learning",
        "Artificial Intelligence",
        "n8n",
        "VS Code",
        "HTML",
        "CSS",
        "JavaScript",
        "React",
        "Node.js",
        "Docker",
        "AWS"
    ]

    found_skills = []

    for skill in skills:
        if skill.lower() in text.lower():
            found_skills.append(skill)

    st.subheader("✅ Skills Found")

    if found_skills:
        for skill in found_skills:
            st.success(skill)
    else:
        st.warning("No skills detected.")

    total_skills = len(skills)
    found_count = len(found_skills)

    score = int((found_count / total_skills) * 100)

    st.subheader("📊 Resume Score")

    st.progress(score)
    st.write(f"Score: {score}/100")

    missing_skills = []

    for skill in skills:
        if skill not in found_skills:
            missing_skills.append(skill)

    st.subheader("⚠ Missing Skills")

    for skill in missing_skills:
        st.warning(skill)

    st.subheader("📈 Skills Analysis")

    labels = ["Found Skills", "Missing Skills"]
    values = [len(found_skills), len(missing_skills)]

    fig, ax = plt.subplots()
    ax.pie(
        values,
        labels=labels,
        autopct="%1.1f%%"
    )

    st.pyplot(fig)

    if job_description:

        jd_skills = []

        for skill in skills:
            if skill.lower() in job_description.lower():
                jd_skills.append(skill)

        matched_skills = []

        for skill in found_skills:
            if skill in jd_skills:
                matched_skills.append(skill)

        if len(jd_skills) > 0:
            match_percentage = int(
                (len(matched_skills) / len(jd_skills)) * 100
            )
        else:
            match_percentage = 0

        st.subheader("🎯 JD Match Percentage")

        st.progress(match_percentage)
        st.write(f"Match Percentage: {match_percentage}%")

        missing_jd_skills = []

        for skill in jd_skills:
            if skill not in found_skills:
                missing_jd_skills.append(skill)

        st.subheader("🚀 Skills Missing For This Job")

        if missing_jd_skills:
            for skill in missing_jd_skills:
                st.error(skill)
        else:
            st.success(
                "No missing skills found!"
            )

        st.subheader("🤖 AI Suggestions")

        if match_percentage >= 80:
            st.success(
                "Excellent match! Your resume aligns very well with the job requirements."
            )

        elif match_percentage >= 60:
            st.info(
                "Good match. Add a few more skills and projects to improve your chances."
            )

        else:
            st.warning(
                "Low match. Consider learning the missing skills and updating your resume."
            )

        if missing_jd_skills:
            st.write(
                "Recommended Skills to Learn:"
            )

            for skill in missing_jd_skills:
                st.write(f"• {skill}")
               
            st.subheader("📋 ATS Score")

            ats_score = int(
            (score * 0.5) +
            (match_percentage * 0.5)
            )

        st.progress(ats_score)
        st.write(f"ATS Score: {ats_score}/100")