import sys
import re
import pymupdf

from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QTextEdit,
    QProgressBar,
    QFileDialog,
    QFrame,
    QScrollArea,
    QMessageBox,
    QGridLayout,
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont


# ============================================================
# SKILLS DATABASE
# ============================================================

SKILLS = [
    "Python",
    "Java",
    "C",
    "C++",
    "HTML",
    "CSS",
    "JavaScript",
    "React",
    "Django",
    "Flask",
    "Machine Learning",
    "Artificial Intelligence",
    "Data Science",
    "Data Analysis",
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
    "Natural Language Processing",
    "Computer Vision",
    "Cybersecurity",
    "Tableau",
    "R",
    "Statistics",
    "PowerPoint",
]


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def contains_skill(text, skill):
    """
    Check whether a skill exists in text.
    Handles special characters such as C++, C#, etc.
    """
    text = text.lower()
    skill = skill.lower()

    pattern = r"(?<![a-z0-9])" + re.escape(skill) + r"(?![a-z0-9])"

    return re.search(pattern, text) is not None


def find_skills(text):
    """
    Return all detected skills.
    """
    detected = []

    for skill in SKILLS:
        if contains_skill(text, skill):
            detected.append(skill)

    return detected


def calculate_resume_score(found_skills):
    """
    Basic resume score based on detected skills.
    Maximum 100.
    """
    return min(len(found_skills) * 5, 100)


def calculate_ats_score(resume_skills, job_skills):
    """
    Calculate ATS match percentage.
    """
    if not job_skills:
        return 0

    matching = [
        skill
        for skill in job_skills
        if skill in resume_skills
    ]

    return round((len(matching) / len(job_skills)) * 100)


def career_suggestions(found_skills):

    roles = []

    if (
        "Python" in found_skills
        and "Machine Learning" in found_skills
    ):
        roles.append("Machine Learning Engineer")

    if (
        "Python" in found_skills
        and "Data Science" in found_skills
    ):
        roles.append("Data Scientist")

    if (
        "Python" in found_skills
        and "Data Analysis" in found_skills
    ):
        roles.append("Data Analyst")

    if (
        "Python" in found_skills
        and "Artificial Intelligence" in found_skills
    ):
        roles.append("AI Engineer")

    if (
        "JavaScript" in found_skills
        and "React" in found_skills
    ):
        roles.append("Frontend Developer")

    if "Java" in found_skills:
        roles.append("Java Developer")

    if "Python" in found_skills:
        roles.append("Python Developer")

    if "Power BI" in found_skills:
        roles.append("Power BI Developer")

    if (
        "HTML" in found_skills
        and "CSS" in found_skills
        and "JavaScript" in found_skills
    ):
        roles.append("Web Developer")

    if "SQL" in found_skills:
        roles.append("SQL / Database Developer")

    if "NLP" in found_skills:
        roles.append("NLP Engineer")

    if "Computer Vision" in found_skills:
        roles.append("Computer Vision Engineer")

    if not roles:
        roles.append("Software Developer")

    return list(dict.fromkeys(roles))


# ============================================================
# MAIN WINDOW
# ============================================================

class ResumeAnalyzer(QMainWindow):

    def __init__(self):
        super().__init__()

        self.resume_text = ""
        self.resume_skills = []
        self.job_skills = []

        self.setWindowTitle("AI Resume Analyzer")
        self.setMinimumSize(1100, 750)
        self.resize(1250, 850)

        self.create_interface()

    # ========================================================
    # INTERFACE
    # ========================================================

    def create_interface(self):

        # Main background
        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QVBoxLayout(central)
        main_layout.setContentsMargins(25, 20, 25, 20)
        main_layout.setSpacing(15)

        # ----------------------------------------------------
        # HEADER
        # ----------------------------------------------------

        header = QFrame()
        header.setObjectName("header")

        header_layout = QVBoxLayout(header)

        title = QLabel("AI Resume Analyzer")
        title.setObjectName("title")

        subtitle = QLabel(
            "Intelligent Resume Screening • ATS Matching • Career Insights"
        )
        subtitle.setObjectName("subtitle")

        header_layout.addWidget(title)
        header_layout.addWidget(subtitle)

        main_layout.addWidget(header)

        # ----------------------------------------------------
        # SCROLL AREA
        # ----------------------------------------------------

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)

        content = QWidget()
        content_layout = QVBoxLayout(content)

        scroll.setWidget(content)

        main_layout.addWidget(scroll)

        # ----------------------------------------------------
        # UPLOAD + JOB DESCRIPTION
        # ----------------------------------------------------

        top_grid = QGridLayout()
        top_grid.setSpacing(15)

        # Resume card
        resume_card = self.create_card()

        resume_layout = QVBoxLayout(resume_card)

        resume_title = QLabel("📄 Resume")
        resume_title.setObjectName("sectionTitle")

        resume_layout.addWidget(resume_title)

        self.file_label = QLabel(
            "No resume selected"
        )
        self.file_label.setObjectName("fileLabel")

        resume_layout.addWidget(self.file_label)

        upload_button = QPushButton(
            "📂 Upload Resume PDF"
        )
        upload_button.setObjectName("primaryButton")

        upload_button.clicked.connect(
            self.upload_resume
        )

        resume_layout.addWidget(upload_button)

        top_grid.addWidget(
            resume_card,
            0,
            0
        )

        # Job description card
        job_card = self.create_card()

        job_layout = QVBoxLayout(job_card)

        job_title = QLabel("💼 Job Description")
        job_title.setObjectName("sectionTitle")

        job_layout.addWidget(job_title)

        self.job_input = QTextEdit()

        self.job_input.setPlaceholderText(
            "Paste the job description here...\n\n"
            "Example:\n"
            "We are looking for a Python developer "
            "with Machine Learning, SQL, Pandas and "
            "Data Analysis skills."
        )

        self.job_input.setMinimumHeight(130)

        job_layout.addWidget(self.job_input)

        top_grid.addWidget(
            job_card,
            0,
            1
        )

        content_layout.addLayout(top_grid)

        # ----------------------------------------------------
        # ANALYZE BUTTON
        # ----------------------------------------------------

        self.analyze_button = QPushButton(
            "🔍  ANALYZE RESUME"
        )

        self.analyze_button.setObjectName(
            "analyzeButton"
        )

        self.analyze_button.clicked.connect(
            self.analyze_resume
        )

        content_layout.addWidget(
            self.analyze_button
        )

        # ----------------------------------------------------
        # DASHBOARD
        # ----------------------------------------------------

        dashboard_title = QLabel(
            "📊 Resume Analysis Dashboard"
        )

        dashboard_title.setObjectName(
            "sectionTitle"
        )

        content_layout.addWidget(
            dashboard_title
        )

        dashboard = QGridLayout()
        dashboard.setSpacing(12)

        # Resume score
        self.resume_score_card = self.create_metric_card(
            "Resume Score",
            "0/100"
        )

        dashboard.addWidget(
            self.resume_score_card,
            0,
            0
        )

        # ATS
        self.ats_card = self.create_metric_card(
            "ATS Match Score",
            "0%"
        )

        dashboard.addWidget(
            self.ats_card,
            0,
            1
        )

        # Skills
        self.skills_card = self.create_metric_card(
            "Skills Found",
            "0"
        )

        dashboard.addWidget(
            self.skills_card,
            0,
            2
        )

        # Missing
        self.missing_card = self.create_metric_card(
            "Missing Job Skills",
            "0"
        )

        dashboard.addWidget(
            self.missing_card,
            0,
            3
        )

        content_layout.addLayout(
            dashboard
        )

        # ----------------------------------------------------
        # RESUME STRENGTH
        # ----------------------------------------------------

        strength_card = self.create_card()

        strength_layout = QVBoxLayout(
            strength_card
        )

        strength_title = QLabel(
            "📈 Resume Strength"
        )

        strength_title.setObjectName(
            "sectionTitle"
        )

        strength_layout.addWidget(
            strength_title
        )

        self.resume_progress = QProgressBar()

        self.resume_progress.setRange(
            0,
            100
        )

        self.resume_progress.setValue(
            0
        )

        strength_layout.addWidget(
            self.resume_progress
        )

        self.strength_label = QLabel(
            "Upload a resume to begin analysis."
        )

        strength_layout.addWidget(
            self.strength_label
        )

        content_layout.addWidget(
            strength_card
        )

        # ----------------------------------------------------
        # EXTRACTED RESUME
        # ----------------------------------------------------

        extracted_card = self.create_card()

        extracted_layout = QVBoxLayout(
            extracted_card
        )

        extracted_title = QLabel(
            "📃 Extracted Resume Text"
        )

        extracted_title.setObjectName(
            "sectionTitle"
        )

        extracted_layout.addWidget(
            extracted_title
        )

        self.resume_text_box = QTextEdit()

        self.resume_text_box.setReadOnly(
            True
        )

        self.resume_text_box.setMinimumHeight(
            180
        )

        extracted_layout.addWidget(
            self.resume_text_box
        )

        content_layout.addWidget(
            extracted_card
        )

        # ----------------------------------------------------
        # SKILLS
        # ----------------------------------------------------

        skills_card = self.create_card()

        skills_layout = QVBoxLayout(
            skills_card
        )

        skills_title = QLabel(
            "🛠️ Skills Detected"
        )

        skills_title.setObjectName(
            "sectionTitle"
        )

        skills_layout.addWidget(
            skills_title
        )

        self.skills_box = QTextEdit()

        self.skills_box.setReadOnly(
            True
        )

        self.skills_box.setMinimumHeight(
            90
        )

        skills_layout.addWidget(
            self.skills_box
        )

        content_layout.addWidget(
            skills_card
        )

        # ----------------------------------------------------
        # ATS RESULTS
        # ----------------------------------------------------

        ats_result_card = self.create_card()

        ats_layout = QVBoxLayout(
            ats_result_card
        )

        ats_title = QLabel(
            "🎯 ATS Job Matching"
        )

        ats_title.setObjectName(
            "sectionTitle"
        )

        ats_layout.addWidget(
            ats_title
        )

        self.ats_status = QLabel(
            "Paste a job description to check compatibility."
        )

        self.ats_status.setWordWrap(
            True
        )

        ats_layout.addWidget(
            self.ats_status
        )

        # Matching
        matching_title = QLabel(
            "✅ Matching Skills"
        )

        matching_title.setObjectName(
            "subTitle"
        )

        ats_layout.addWidget(
            matching_title
        )

        self.matching_box = QTextEdit()

        self.matching_box.setReadOnly(
            True
        )

        self.matching_box.setMinimumHeight(
            90
        )

        ats_layout.addWidget(
            self.matching_box
        )

        # Missing
        missing_title = QLabel(
            "❌ Missing Job Skills"
        )

        missing_title.setObjectName(
            "subTitle"
        )

        ats_layout.addWidget(
            missing_title
        )

        self.missing_box = QTextEdit()

        self.missing_box.setReadOnly(
            True
        )

        self.missing_box.setMinimumHeight(
            90
        )

        ats_layout.addWidget(
            self.missing_box
        )

        content_layout.addWidget(
            ats_result_card
        )

        # ----------------------------------------------------
        # RECOMMENDATIONS
        # ----------------------------------------------------

        recommendation_card = self.create_card()

        recommendation_layout = QVBoxLayout(
            recommendation_card
        )

        recommendation_title = QLabel(
            "💡 AI Recommendations"
        )

        recommendation_title.setObjectName(
            "sectionTitle"
        )

        recommendation_layout.addWidget(
            recommendation_title
        )

        self.recommendation_box = QTextEdit()

        self.recommendation_box.setReadOnly(
            True
        )

        self.recommendation_box.setMinimumHeight(
            130
        )

        recommendation_layout.addWidget(
            self.recommendation_box
        )

        content_layout.addWidget(
            recommendation_card
        )

        # ----------------------------------------------------
        # CAREER ROLES
        # ----------------------------------------------------

        career_card = self.create_card()

        career_layout = QVBoxLayout(
            career_card
        )

        career_title = QLabel(
            "🎯 Suggested Career Roles"
        )

        career_title.setObjectName(
            "sectionTitle"
        )

        career_layout.addWidget(
            career_title
        )

        self.career_box = QTextEdit()

        self.career_box.setReadOnly(
            True
        )

        self.career_box.setMinimumHeight(
            100
        )

        career_layout.addWidget(
            self.career_box
        )

        content_layout.addWidget(
            career_card
        )

        # ----------------------------------------------------
        # FOOTER
        # ----------------------------------------------------

        footer = QLabel(
            "AI Resume Analyzer • Python • PySide6 • NLP • ATS Matching"
        )

        footer.setAlignment(
            Qt.AlignCenter
        )

        footer.setObjectName(
            "footer"
        )

        content_layout.addWidget(
            footer
        )

        # Apply design
        self.apply_styles()

    # ========================================================
    # CREATE CARD
    # ========================================================

    def create_card(self):

        card = QFrame()

        card.setObjectName(
            "card"
        )

        return card

    # ========================================================
    # METRIC CARD
    # ========================================================

    def create_metric_card(
        self,
        title,
        value
    ):

        card = QFrame()

        card.setObjectName(
            "metricCard"
        )

        layout = QVBoxLayout(card)

        title_label = QLabel(
            title
        )

        title_label.setAlignment(
            Qt.AlignCenter
        )

        title_label.setObjectName(
            "metricTitle"
        )

        value_label = QLabel(
            value
        )

        value_label.setAlignment(
            Qt.AlignCenter
        )

        value_label.setObjectName(
            "metricValue"
        )

        layout.addWidget(
            title_label
        )

        layout.addWidget(
            value_label
        )

        # Save reference
        card.value_label = value_label

        return card

    # ========================================================
    # UPLOAD RESUME
    # ========================================================

    def upload_resume(self):

        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select Resume",
            "",
            "PDF Files (*.pdf)"
        )

        if not file_path:
            return

        try:

            document = pymupdf.open(
                file_path
            )

            text = ""

            for page in document:
                text += page.get_text()

            document.close()

            if not text.strip():

                QMessageBox.warning(
                    self,
                    "No Text Found",
                    "This PDF does not contain readable text."
                )

                return

            self.resume_text = text

            self.file_label.setText(
                "📄 " + file_path.split("/")[-1]
            )

            self.resume_text_box.setPlainText(
                text
            )

            # Detect skills
            self.resume_skills = find_skills(
                text
            )

            self.display_resume_skills()

            # Calculate score
            score = calculate_resume_score(
                self.resume_skills
            )

            self.resume_score_card.value_label.setText(
                f"{score}/100"
            )

            self.resume_progress.setValue(
                score
            )

            if score >= 80:

                message = (
                    "Excellent resume! "
                    "Your technical skills are strongly represented."
                )

            elif score >= 50:

                message = (
                    "Good resume, but adding more relevant "
                    "skills and projects can improve it."
                )

            else:

                message = (
                    "Your resume needs improvement. "
                    "Consider adding relevant technical skills, "
                    "projects and certifications."
                )

            self.strength_label.setText(
                message
            )

            # Career suggestions
            self.display_careers()

            # Recommendations
            self.generate_recommendations()

        except Exception as error:

            QMessageBox.critical(
                self,
                "PDF Error",
                f"Could not read the PDF.\n\n{error}"
            )

    # ========================================================
    # DISPLAY RESUME SKILLS
    # ========================================================

    def display_resume_skills(self):

        if not self.resume_skills:

            self.skills_box.setPlainText(
                "No recognized skills detected."
            )

        else:

            text = "\n".join(
                "✓ " + skill
                for skill in self.resume_skills
            )

            self.skills_box.setPlainText(
                text
            )

        self.skills_card.value_label.setText(
            str(len(self.resume_skills))
        )

    # ========================================================
    # ANALYZE RESUME
    # ========================================================

    def analyze_resume(self):

        if not self.resume_text:

            QMessageBox.warning(
                self,
                "Resume Required",
                "Please upload your resume PDF first."
            )

            return

        job_description = (
            self.job_input
            .toPlainText()
            .strip()
        )

        if not job_description:

            QMessageBox.warning(
                self,
                "Job Description Required",
                "Please paste the job description."
            )

            return

        # Find job skills
        self.job_skills = find_skills(
            job_description
        )

        # Matching
        matching_skills = [
            skill
            for skill in self.job_skills
            if skill in self.resume_skills
        ]

        # Missing
        missing_skills = [
            skill
            for skill in self.job_skills
            if skill not in self.resume_skills
        ]

        # ATS
        ats_score = calculate_ats_score(
            self.resume_skills,
            self.job_skills
        )

        # Update ATS card
        self.ats_card.value_label.setText(
            f"{ats_score}%"
        )

        self.missing_card.value_label.setText(
            str(len(missing_skills))
        )

        # Matching skills
        if matching_skills:

            self.matching_box.setPlainText(
                "\n".join(
                    "✓ " + skill
                    for skill in matching_skills
                )
            )

        else:

            self.matching_box.setPlainText(
                "No matching skills found."
            )

        # Missing skills
        if missing_skills:

            self.missing_box.setPlainText(
                "\n".join(
                    "✗ " + skill
                    for skill in missing_skills
                )
            )

        else:

            self.missing_box.setPlainText(
                "Excellent! No detected job skills are missing."
            )

        # ATS message
        if ats_score >= 80:

            message = (
                f"Excellent match! Your resume matches "
                f"{ats_score}% of the detected job skills."
            )

        elif ats_score >= 60:

            message = (
                f"Good match! Your resume matches "
                f"{ats_score}% of the detected job skills. "
                f"Add the missing skills to improve your ATS score."
            )

        elif ats_score >= 40:

            message = (
                f"Moderate match. Your resume matches "
                f"{ats_score}% of the detected job skills."
            )

        else:

            message = (
                f"Low match. Your resume matches "
                f"{ats_score}% of the detected job skills."
            )

        self.ats_status.setText(
            message
        )

        # Recommendations
        self.generate_recommendations(
            missing_skills
        )

    # ========================================================
    # RECOMMENDATIONS
    # ========================================================

    def generate_recommendations(
        self,
        missing_job_skills=None
    ):

        recommendations = []

        if not self.resume_text:
            return

        score = calculate_resume_score(
            self.resume_skills
        )

        if score < 50:

            recommendations.append(
                "• Add more relevant technical skills to your resume."
            )

        if score < 70:

            recommendations.append(
                "• Add 2–3 strong AI/ML or software projects."
            )

        recommendations.append(
            "• Use keywords that appear in the target job description."
        )

        recommendations.append(
            "• Add measurable achievements to your project descriptions."
        )

        recommendations.append(
            "• Keep your resume concise and ATS-friendly."
        )

        recommendations.append(
            "• Include relevant certifications and technical tools."
        )

        if missing_job_skills:

            recommendations.append(
                "\nRecommended job-specific skills:"
            )

            for skill in missing_job_skills[:8]:

                recommendations.append(
                    f"  → {skill}"
                )

        self.recommendation_box.setPlainText(
            "\n".join(recommendations)
        )

    # ========================================================
    # CAREER SUGGESTIONS
    # ========================================================

    def display_careers(self):

        roles = career_suggestions(
            self.resume_skills
        )

        text = "\n".join(
            "🎯 " + role
            for role in roles
        )

        self.career_box.setPlainText(
            text
        )

    # ========================================================
    # STYLES
    # ========================================================

    def apply_styles(self):

        self.setStyleSheet(

            """
            QMainWindow {
                background-color: #f4f7fb;
            }

            QWidget {
                font-family: "Segoe UI";
                font-size: 14px;
                color: #1f2937;
            }

            #header {
                background-color: #0b4ea2;
                border-radius: 14px;
                padding: 15px;
            }

            #title {
                color: white;
                font-size: 30px;
                font-weight: bold;
            }

            #subtitle {
                color: #dbeafe;
                font-size: 14px;
            }

            #card {
                background-color: white;
                border: 1px solid #dbe4f0;
                border-radius: 12px;
                padding: 12px;
            }

            #metricCard {
                background-color: white;
                border: 1px solid #dbe4f0;
                border-radius: 12px;
                padding: 15px;
            }

            #sectionTitle {
                color: #0b4ea2;
                font-size: 18px;
                font-weight: bold;
                padding: 5px;
            }

            #subTitle {
                color: #174ea6;
                font-size: 15px;
                font-weight: bold;
                margin-top: 8px;
            }

            #metricTitle {
                color: #64748b;
                font-size: 13px;
            }

            #metricValue {
                color: #0b4ea2;
                font-size: 28px;
                font-weight: bold;
                padding: 8px;
            }

            #fileLabel {
                color: #475569;
                padding: 10px;
                background-color: #f8fafc;
                border-radius: 8px;
            }

            #primaryButton {
                background-color: #0b4ea2;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 12px;
                font-weight: bold;
            }

            #primaryButton:hover {
                background-color: #083b7a;
            }

            #analyzeButton {
                background-color: #1261c9;
                color: white;
                border: none;
                border-radius: 9px;
                padding: 15px;
                font-size: 15px;
                font-weight: bold;
            }

            #analyzeButton:hover {
                background-color: #0b4ea2;
            }

            QTextEdit {
                background-color: #ffffff;
                border: 1px solid #cbd5e1;
                border-radius: 8px;
                padding: 8px;
                selection-background-color: #bfdbfe;
            }

            QTextEdit:focus {
                border: 1px solid #1261c9;
            }

            QProgressBar {
                border: none;
                background-color: #e2e8f0;
                border-radius: 6px;
                height: 12px;
                text-align: center;
            }

            QProgressBar::chunk {
                background-color: #1261c9;
                border-radius: 6px;
            }

            QScrollArea {
                border: none;
            }

            #footer {
                color: #64748b;
                padding: 15px;
            }

            QPushButton {
                cursor: pointer;
            }
            """
        )


# ============================================================
# APPLICATION START
# ============================================================

if __name__ == "__main__":

    app = QApplication(sys.argv)

    app.setApplicationName(
        "AI Resume Analyzer"
    )

    app.setOrganizationName(
        "AI Resume Analyzer"
    )

    window = ResumeAnalyzer()

    window.show()

    sys.exit(
        app.exec()
    )