import streamlit as st
import pymupdf
import re

# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ============================================================
# PROFESSIONAL BLUE CORPORATE DESIGN
# ============================================================

st.markdown("""
<style>

.stApp {
    background-color: #f4f7fb;
}

.main-header {
    background: linear-gradient(135deg, #0b3d91, #1565c0);
    padding: 30px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
    box-shadow: 0 8px 25px rgba(11, 61, 145, 0.18);
}

.main-header h1 {
    font-size: 38px;
    margin-bottom: 5px;
    font-weight: 700;
}

.main-header p {
    font-size: 17px;
    margin: 0;
    opacity: 0.92;
}

.section-title {
    color: #0b3d91;
    font-size: 24px;
    font-weight: 700;
    margin-top: 20px;
    margin-bottom: 12px;
}

.card {
    background: white;
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #e1e8f0;
    box-shadow: 0 4px 14px rgba(0, 0, 0, 0.05);
    margin-bottom: 18px;
}

.score-card {
    background: white;
    padding: 25px;
    border-radius: 16px;
    border: 1px solid #dce6f2;
    text-align: center;
    box-shadow: 0 5px 18px rgba(0, 0, 0, 0.06);
}

.score-number {
    font-size: 40px;
    font-weight: 800;
    color: #0b3d91;
}

.score-label {
    color: #667085;
    font-size: 14px;
}

.skill-tag {
    display: inline-block;
    background: #e8f1ff;
    color: #0b3d91;
    padding: 7px 12px;
    margin: 4px;
    border-radius: 20px;
    font-size: 13px;
    font-weight: 600;
}

.match-tag {
    display: inline-block;
    background: #e8f8ef;
    color: #147a42;
    padding: 7px 12px;
    margin: 4px;
    border-radius: 20px;
    font-size: 13px;
    font-weight: 600;
}

.missing-tag {
    display: inline-block;
    background: #fff0f0;
    color: #c62828;
    padding: 7px 12px;
    margin: 4px;
    border-radius: 20px;
    font-size: 13px;
    font-weight: 600;
}

.footer {
    text-align: center;
    padding: 25px;
    color: #667085;
    font-size: 13px;
}

.stButton > button {
    width: 100%;
    background: #0b3d91;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 12px;
    font-weight: 700;
    font-size: 16px;
}

.stButton > button:hover {
    background: #1565c0;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# HEADER
# ============================================================

st.markdown("""
<div class="main-header">
    <h1>📄 AI Resume Analyzer</h1>
    <p>
        Intelligent Resume Screening • ATS Matching •
        Skill Analysis • Career Recommendations
    </p>
</div>
""", unsafe_allow_html=True)


# ============================================================
# SKILLS DATABASE
# ============================================================

skills = [
    "Python",
    "Java",
    "C++",
    "JavaScript",
    "HTML",
    "CSS",
    "React",
    "Django",
    "Flask",
    "Machine Learning",
    "Artificial Intelligence",
    "Data Science",
    "Power BI",
    "Excel",
    "SQL",
    "Git",
    "GitHub",
    "Deep Learning",
    "NLP",
    "TensorFlow",
    "PyTorch",
    "MySQL",
    "MongoDB",
    "Data Analysis",
    "Pandas",
    "NumPy",
    "Scikit-learn",
    "Streamlit",
    "Azure",
    "AWS",
    "Cloud Computing",
    "Communication",
    "Leadership",
    "Problem Solving",
    "Data Visualization",
    "Natural Language Processing",
    "Computer Vision",
    "Statistics",
    "R",
    "Tableau",
    "PowerPoint",
    "Microsoft Office"
]


# ============================================================
# FUNCTION: FIND SKILLS
# ============================================================

def find_skills(text):
    """
    Detect skills from text.
    Uses exact matching with special handling
    for short skills such as C.
    """

    text_lower = text.lower()

    # Normalize special characters
    text_lower = text_lower.replace("-", " ")
    text_lower = text_lower.replace("/", " ")

    found = []

    for skill in skills:

        skill_lower = skill.lower()

        # Special handling for C
        if skill == "C":

            pattern = r"(?<![a-z])c(?![a-z])"

            if re.search(pattern, text_lower):
                found.append(skill)

        else:

            pattern = r"(?<![a-z0-9])" + re.escape(skill_lower) + r"(?![a-z0-9])"

            if re.search(pattern, text_lower):
                found.append(skill)

    return found


# ============================================================
# INPUT SECTION
# ============================================================

st.markdown(
    '<div class="section-title">📤 Resume & Job Information</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)


# ============================================================
# RESUME UPLOAD
# ============================================================

with col1:

    st.markdown(
        '<div class="card"><b>📄 Upload Resume</b></div>',
        unsafe_allow_html=True
    )

    resume = st.file_uploader(
        "Upload your resume PDF",
        type=["pdf"],
        label_visibility="collapsed"
    )


# ============================================================
# JOB DESCRIPTION
# ============================================================

with col2:

    st.markdown(
        '<div class="card"><b>💼 Job Description</b></div>',
        unsafe_allow_html=True
    )

    job_description = st.text_area(
        "Paste job description",
        height=180,
        placeholder=(
            "Example:\n"
            "We are looking for a Python developer with "
            "Machine Learning, SQL, Pandas, NumPy and "
            "Data Analysis skills."
        ),
        label_visibility="collapsed"
    )


# ============================================================
# ANALYZE BUTTON
# ============================================================

st.write("")

analyze = st.button(
    "🔍 ANALYZE RESUME",
    type="primary"
)


# ============================================================
# MAIN ANALYSIS
# ============================================================

if analyze:

    # --------------------------------------------------------
    # CHECK RESUME
    # --------------------------------------------------------

    if resume is None:

        st.error("❌ Please upload your resume PDF.")

        st.stop()


    # --------------------------------------------------------
    # EXTRACT PDF TEXT
    # --------------------------------------------------------

    try:

        pdf_bytes = resume.read()

        pdf = pymupdf.open(
            stream=pdf_bytes,
            filetype="pdf"
        )

        resume_text = ""

        for page in pdf:

            resume_text += page.get_text()

        pdf.close()

    except Exception as error:

        st.error("❌ Unable to read the PDF.")

        st.write(str(error))

        st.stop()


    # --------------------------------------------------------
    # CHECK TEXT
    # --------------------------------------------------------

    if not resume_text.strip():

        st.error(
            "❌ No readable text was found in this PDF."
        )

        st.info(
            "Please upload a text-based PDF instead of a scanned image PDF."
        )

        st.stop()


    # --------------------------------------------------------
    # FIND RESUME SKILLS
    # --------------------------------------------------------

    found_skills = find_skills(resume_text)


    # --------------------------------------------------------
    # RESUME SCORE
    # --------------------------------------------------------

    resume_score = min(
        len(found_skills) * 4,
        100
    )


    # --------------------------------------------------------
    # MISSING GENERAL SKILLS
    # --------------------------------------------------------

    missing_skills = [
        skill
        for skill in skills
        if skill not in found_skills
    ]


    # ========================================================
    # JOB DESCRIPTION ANALYSIS
    # ========================================================

    job_skills = []
    matching_skills = []
    missing_job_skills = []
    ats_score = None


    if job_description.strip():

        # Find skills in job description
        job_skills = find_skills(job_description)


        # Find matching skills
        matching_skills = [
            skill
            for skill in job_skills
            if skill in found_skills
        ]


        # Find missing job skills
        missing_job_skills = [
            skill
            for skill in job_skills
            if skill not in found_skills
        ]


        # ----------------------------------------------------
        # ATS SCORE
        # ----------------------------------------------------

        if len(job_skills) > 0:

            ats_score = round(
                (
                    len(matching_skills)
                    /
                    len(job_skills)
                )
                * 100
            )

        else:

            ats_score = 0


    # ========================================================
    # DASHBOARD
    # ========================================================

    st.divider()

    st.markdown(
        '<div class="section-title">📊 Resume Analysis Dashboard</div>',
        unsafe_allow_html=True
    )


    # ========================================================
    # SCORE CARDS
    # ========================================================

    c1, c2, c3, c4 = st.columns(4)


    # Resume score
    with c1:

        st.markdown(
            f"""
            <div class="score-card">
                <div class="score-number">
                    {resume_score}
                </div>
                <div class="score-label">
                    Resume Score / 100
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


    # ATS score
    with c2:

        if ats_score is None:

            ats_display = "--"

        else:

            ats_display = f"{ats_score}%"


        st.markdown(
            f"""
            <div class="score-card">
                <div class="score-number">
                    {ats_display}
                </div>
                <div class="score-label">
                    ATS Match Score
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


    # Skills found
    with c3:

        st.markdown(
            f"""
            <div class="score-card">
                <div class="score-number">
                    {len(found_skills)}
                </div>
                <div class="score-label">
                    Skills Found
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


    # Missing skills
    with c4:

        st.markdown(
            f"""
            <div class="score-card">
                <div class="score-number">
                    {len(missing_job_skills)}
                </div>
                <div class="score-label">
                    Missing Job Skills
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


    # ========================================================
    # RESUME STRENGTH
    # ========================================================

    st.markdown(
        '<div class="section-title">📈 Resume Strength</div>',
        unsafe_allow_html=True
    )

    st.progress(resume_score / 100)


    if resume_score >= 80:

        st.success(
            "🌟 Excellent! Your resume contains a strong skill profile."
        )

    elif resume_score >= 50:

        st.info(
            "👍 Good resume. Add more relevant skills, projects and certifications."
        )

    else:

        st.warning(
            "⚠️ Your resume needs improvement. Add more technical skills and projects."
        )


    # ========================================================
    # EXTRACTED RESUME
    # ========================================================

    st.markdown(
        '<div class="section-title">📃 Extracted Resume</div>',
        unsafe_allow_html=True
    )


    with st.expander("View extracted resume text"):

        st.text_area(
            "Resume Content",
            resume_text,
            height=300,
            label_visibility="collapsed"
        )


    # ========================================================
    # DETECTED SKILLS
    # ========================================================

    st.markdown(
        '<div class="section-title">🛠️ Skills Detected</div>',
        unsafe_allow_html=True
    )


    if found_skills:

        html = ""

        for skill in found_skills:

            html += (
                f'<span class="skill-tag">{skill}</span>'
            )

        st.markdown(
            html,
            unsafe_allow_html=True
        )

    else:

        st.warning(
            "No recognized skills were detected in your resume."
        )


    # ========================================================
    # ATS ANALYSIS
    # ========================================================

    st.divider()

    st.markdown(
        '<div class="section-title">🎯 ATS Job Match Analysis</div>',
        unsafe_allow_html=True
    )


    if not job_description.strip():

        st.info(
            "💼 Paste a job description above to calculate the ATS score."
        )


    else:

        # ----------------------------------------------------
        # JOB SKILLS FOUND
        # ----------------------------------------------------

        if not job_skills:

            st.warning(
                "⚠️ No recognized technical skills were detected "
                "in the job description."
            )

            st.info(
                "Try a job description containing skills such as "
                "Python, Java, SQL, Machine Learning, React, "
                "Data Science, etc."
            )

        else:

            # ------------------------------------------------
            # ATS PROGRESS
            # ------------------------------------------------

            st.progress(ats_score / 100)


            st.markdown(
                f"""
                <div class="score-card">
                    <div class="score-number">
                        {ats_score}%
                    </div>
                    <div class="score-label">
                        ATS Job Match
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )


            # ------------------------------------------------
            # ATS MESSAGE
            # ------------------------------------------------

            if ats_score >= 80:

                st.success(
                    "🚀 Excellent match! Your resume strongly matches this job."
                )

            elif ats_score >= 60:

                st.info(
                    "👍 Good match! Add the missing job skills to improve your score."
                )

            elif ats_score >= 40:

                st.warning(
                    "⚠️ Moderate match. Your resume needs more job-specific skills."
                )

            else:

                st.error(
                    "❌ Low match. Add relevant skills and keywords from the job description."
                )


            # =================================================
            # REQUIRED SKILLS
            # =================================================

            st.markdown(
                "### 💼 Skills Required by Job"
            )


            html = ""

            for skill in job_skills:

                html += (
                    f'<span class="skill-tag">{skill}</span>'
                )

            st.markdown(
                html,
                unsafe_allow_html=True
            )


            # =================================================
            # MATCHING / MISSING
            # =================================================

            a1, a2 = st.columns(2)


            # ------------------------------------------------
            # MATCHING
            # ------------------------------------------------

            with a1:

                st.markdown(
                    "### ✅ Matching Skills"
                )


                if matching_skills:

                    html = ""

                    for skill in matching_skills:

                        html += (
                            f'<span class="match-tag">✓ {skill}</span>'
                        )

                    st.markdown(
                        html,
                        unsafe_allow_html=True
                    )

                else:

                    st.warning(
                        "No matching skills found."
                    )


            # ------------------------------------------------
            # MISSING
            # ------------------------------------------------

            with a2:

                st.markdown(
                    "### ❌ Missing Job Skills"
                )


                if missing_job_skills:

                    html = ""

                    for skill in missing_job_skills:

                        html += (
                            f'<span class="missing-tag">✗ {skill}</span>'
                        )

                    st.markdown(
                        html,
                        unsafe_allow_html=True
                    )

                else:

                    st.success(
                        "🎉 You have all detected job skills!"
                    )


            # =================================================
            # ATS BREAKDOWN
            # =================================================

            st.markdown(
                "### 📊 ATS Score Breakdown"
            )


            total_required = len(job_skills)
            total_matching = len(matching_skills)
            total_missing = len(missing_job_skills)


            st.write(
                f"**Required skills:** {total_required}"
            )

            st.write(
                f"**Matching skills:** {total_matching}"
            )

            st.write(
                f"**Missing skills:** {total_missing}"
            )

            st.write(
                f"**Calculation:** "
                f"{total_matching} ÷ {total_required} × 100 = {ats_score}%"
            )


    # ========================================================
    # GENERAL MISSING SKILLS
    # ========================================================

    st.divider()

    st.markdown(
        '<div class="section-title">⚠️ General Missing Skills</div>',
        unsafe_allow_html=True
    )


    if missing_skills:

        html = ""

        for skill in missing_skills[:15]:

            html += (
                f'<span class="missing-tag">{skill}</span>'
            )

        st.markdown(
            html,
            unsafe_allow_html=True
        )

    else:

        st.success(
            "🎉 Your resume contains all skills in our database."
        )


    # ========================================================
    # AI RECOMMENDATIONS
    # ========================================================

    st.divider()

    st.markdown(
        '<div class="section-title">💡 AI Recommendations</div>',
        unsafe_allow_html=True
    )


    recommendations = []


    if missing_job_skills:

        recommendations.append(
            "Add these job-specific skills to your resume if you genuinely have them: "
            + ", ".join(missing_job_skills[:6])
        )


    if "Python" not in found_skills:

        recommendations.append(
            "Consider learning Python for AI, Machine Learning and software development roles."
        )


    if "SQL" not in found_skills:

        recommendations.append(
            "Add SQL experience if you are targeting Data Analyst, Data Science or backend roles."
        )


    if "Machine Learning" not in found_skills:

        recommendations.append(
            "Consider adding a Machine Learning project to strengthen your AI profile."
        )


    if "GitHub" not in found_skills:

        recommendations.append(
            "Add your GitHub projects to demonstrate practical programming experience."
        )


    if not recommendations:

        recommendations.append(
            "Your resume has a strong skill profile. Continue adding projects, "
            "certifications and measurable achievements."
        )


    for recommendation in recommendations:

        st.markdown(
            f"""
            <div class="card">
                💡 {recommendation}
            </div>
            """,
            unsafe_allow_html=True
        )


    # ========================================================
    # RECOMMENDED SKILLS TO LEARN
    # ========================================================

    st.markdown(
        '<div class="section-title">📚 Recommended Skills to Learn</div>',
        unsafe_allow_html=True
    )


    if missing_job_skills:

        recommended_skills = missing_job_skills[:5]

    else:

        recommended_skills = missing_skills[:5]


    if recommended_skills:

        for skill in recommended_skills:

            st.write(
                f"📌 **{skill}**"
            )

    else:

        st.success(
            "Your current skill profile is strong."
        )


    # ========================================================
    # CAREER SUGGESTIONS
    # ========================================================

    st.markdown(
        '<div class="section-title">🎯 Suggested Career Roles</div>',
        unsafe_allow_html=True
    )


    roles = []


    if (
        "Python" in found_skills
        and "Machine Learning" in found_skills
    ):

        roles.append(
            "🤖 Machine Learning Engineer"
        )


    if (
        "Python" in found_skills
        and "Data Science" in found_skills
    ):

        roles.append(
            "📊 Data Scientist"
        )


    if (
        "Python" in found_skills
        and "Data Analysis" in found_skills
    ):

        roles.append(
            "📈 Data Analyst"
        )


    if (
        "Python" in found_skills
        and "Artificial Intelligence" in found_skills
    ):

        roles.append(
            "🧠 AI Engineer"
        )


    if (
        "JavaScript" in found_skills
        and "React" in found_skills
    ):

        roles.append(
            "💻 Frontend Developer"
        )


    if "Java" in found_skills:

        roles.append(
            "☕ Java Developer"
        )


    if "Power BI" in found_skills:

        roles.append(
            "📊 Power BI Developer"
        )


    if "Python" in found_skills:

        roles.append(
            "🐍 Python Developer"
        )


    if not roles:

        roles.append(
            "💼 Software Developer"
        )


    for role in roles:

        st.markdown(
            f"""
            <div class="card">
                <h4>{role}</h4>
            </div>
            """,
            unsafe_allow_html=True
        )


    # ========================================================
    # FINAL MESSAGE
    # ========================================================

    st.divider()

    st.success(
        "✅ Resume analysis completed successfully!"
    )


# ============================================================
# FOOTER
# ============================================================

st.markdown("""
<div class="footer">
    <b>AI Resume Analyzer</b><br>
    Intelligent Resume Screening & ATS Job Matching System<br><br>
    Developed using Python • Streamlit • NLP • AI/ML
</div>
""", unsafe_allow_html=True)