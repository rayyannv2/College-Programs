
import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from io import BytesIO

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="EduAnalytics",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #F4F7FB;
}

[data-testid="stSidebar"] {
    background-color: #111C35;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

/* SEARCH BOX */

[data-testid="stSidebar"] input,
[data-testid="stSidebar"] textarea {
    color: #172B4D !important;
    background-color: #FFFFFF !important;
}

[data-testid="stSidebar"] input::placeholder {
    color: #94A3B8 !important;
    opacity: 1;
}

/* DROPDOWN */

[data-testid="stSidebar"] [data-baseweb="select"] * {
    color: #172B4D !important;
}

[data-testid="stSidebar"] [data-baseweb="select"] {
    background-color: #FFFFFF !important;
}

/* FILE UPLOADER */

[data-testid="stSidebar"] [data-testid="stFileUploader"] {
    color: #172B4D !important;
}

[data-testid="stSidebar"] [data-testid="stFileUploader"] * {
    color: #172B4D !important;
}

[data-testid="stSidebar"] [data-testid="stFileUploader"] section {
    background-color: #FFFFFF !important;
}

.main-title {
    font-size: 32px;
    font-weight: 800;
    color: #172B4D;
}

.subtitle {
    color: #718096;
    font-size: 15px;
}

.profile-card {
    background: white;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #E5EAF2;
    box-shadow: 0px 3px 12px rgba(0,0,0,0.04);
}

.profile-name {
    color: #172B4D;
    font-size: 27px;
    font-weight: 800;
}

.profile-label {
    color: #718096;
    font-size: 13px;
}

.profile-value {
    color: #172B4D;
    font-size: 25px;
    font-weight: 800;
}

/* STUDENT PROFILE DESIGN */

.profile-banner {
    background: white;
    border: 1px solid #E4EAF5;
    border-radius: 16px;
    padding: 25px;
    display: flex;
    align-items: center;
    gap: 28px;
    margin: 15px 0 20px 0;
    box-shadow: 0 3px 12px rgba(20,40,80,0.04);
}

.profile-avatar {
    width: 155px;
    height: 155px;
    border-radius: 50%;
    object-fit: cover;
    border: 5px solid #FCE7F3;
}

.profile-name {
    font-size: 34px;
    font-weight: 800;
    color: #172B4D;
}

.profile-subtitle {
    color: #718096;
    font-size: 17px;
    margin-top: 5px;
}

.status-pill {
    display: inline-block;
    padding: 9px 20px;
    border-radius: 30px;
    background: #DCFCE7;
    color: #15803D;
    font-weight: 700;
    margin-left: 12px;
}

.profile-card {
    background: white;
    border: 1px solid #E5EAF2;
    border-radius: 14px;
    padding: 22px;
    min-height: 130px;
    box-shadow: 0 3px 12px rgba(0,0,0,0.04);
}

.profile-card-label {
    color: #64748B;
    font-size: 15px;
    font-weight: 600;
}

.profile-card-value {
    color: #172B4D;
    font-size: 28px;
    font-weight: 800;
    margin-top: 10px;
}

.recommendation-box {
    background: #EAF2FF;
    border: 1px solid #D4E3FF;
    border-radius: 16px;
    padding: 22px;
    color: #172B4D;
}

.recommendation-title {
    font-size: 22px;
    font-weight: 800;
    margin-bottom: 12px;
}

.recommendation-item {
    font-size: 16px;
    margin: 9px 0;
}

/* DOWNLOAD BUTTON DESIGN */

div.stDownloadButton button {
    background-color: #172B4D !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 15px !important;
    font-weight: 900 !important;
    width: 100%;
    opacity: 1 !important;
}

div.stDownloadButton button * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    font-weight: 900 !important;
}

div.stDownloadButton button:hover {
    background-color: #29436C !important;
    color: #FFFFFF !important;
}

div.stDownloadButton > button:hover {
    background: #29436C;
    color: white;
}
/* BIGGER SIDEBAR BRAND */
[data-testid="stSidebar"] h1 {
    font-size: 32px !important;
    font-weight: 900 !important;
}

/* STUDENT PROFILE BANNER */
.profile-banner {
    background: white;
    border: 1px solid #E1E9F8;
    border-radius: 18px;
    padding: 25px;
    display: flex;
    align-items: center;
    gap: 25px;
    margin: 15px 0 20px 0;
    box-shadow: 0 4px 15px rgba(20,40,80,0.06);
}

.profile-avatar {
    width: 145px;
    height: 145px;
    border-radius: 50%;
    background: #FBCFE8;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 75px;
}

.profile-heading {
    font-size: 34px;
    font-weight: 850;
    color: #172B4D;
}

.profile-subtitle {
    font-size: 17px;
    color: #64748B;
}

.profile-average {
    font-size: 23px;
    font-weight: 800;
    color: #172B4D;
    margin-top: 12px;
}

.status-pill {
    display: inline-block;
    background: #DCFCE7;
    color: #15803D;
    padding: 9px 18px;
    border-radius: 30px;
    font-size: 15px;
    margin-left: 10px;
}

.profile-card {
    background: white;
    border: 1px solid #E1E9F8;
    border-radius: 16px;
    padding: 22px;
    min-height: 125px;
    box-shadow: 0 3px 12px rgba(0,0,0,0.04);
}

.profile-card-label {
    color: #64748B;
    font-size: 15px;
    font-weight: 600;
}

.profile-card-value {
    color: #172B4D;
    font-size: 27px;
    font-weight: 800;
    margin-top: 10px;
}

.recommendation-box {
    background: #EAF2FF;
    border: 1px solid #D4E3FF;
    border-radius: 16px;
    padding: 22px;
    color: #172B4D;
}

div.stDownloadButton > button {
    background: #172B4D;
    color: white;
    border-radius: 12px;
    padding: 15px;
    font-weight: 700;
    width: 100%;
}
/* EXTRA BOLD NAVY BLUE FONT */

[data-testid="stAppViewContainer"] h1,
[data-testid="stAppViewContainer"] h2,
[data-testid="stAppViewContainer"] h3,
[data-testid="stAppViewContainer"] h4 {
    color: #172B4D !important;
    font-weight: 900 !important;
}

[data-testid="stMetricLabel"] {
    font-size: 17px !important;
    font-weight: 800 !important;
    color: #172B4D !important;
}

[data-testid="stMetricValue"] {
    font-size: 38px !important;
    font-weight: 900 !important;
    color: #172B4D !important;
    letter-spacing: -1px !important;
}

[data-testid="stAppViewContainer"] p,
[data-testid="stAppViewContainer"] label {
    font-weight: 650 !important;
    color: #263D60 !important;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2 {
    font-weight: 900 !important;
}
/* SIDEBAR WHITE + BOLD TEXT */

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
    font-weight: 800 !important;
}

/* Sidebar captions */
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
    color: #FFFFFF !important;
    font-weight: 700 !important;
}

/* Keep search box readable */
[data-testid="stSidebar"] input {
    background: #FFFFFF !important;
    color: #172B4D !important;
    font-weight: 700 !important;
}

/* Dropdown text */
[data-testid="stSidebar"] [data-baseweb="select"] * {
    color: #172B4D !important;
    font-weight: 700 !important;
}
/* SIDEBAR WHITE + BOLD TEXT */

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
    font-weight: 800 !important;
}

/* Sidebar captions */
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
    color: #FFFFFF !important;
    font-weight: 700 !important;
}

/* Keep search box readable */
[data-testid="stSidebar"] input {
    background: #FFFFFF !important;
    color: #172B4D !important;
    font-weight: 700 !important;
}

/* Dropdown text */
[data-testid="stSidebar"] [data-baseweb="select"] * {
    color: #172B4D !important;
    font-weight: 700 !important;
}

/* ==========================================
   SIDEBAR VISIBILITY FIX
========================================== */

/* Force all sidebar text to white */
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] div,
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
    color: #FFFFFF !important;
}

/* Search box */
[data-testid="stSidebar"] input {
    background-color: #FFFFFF !important;
    color: #172B4D !important;
}

[data-testid="stSidebar"] input::placeholder {
    color: #94A3B8 !important;
    opacity: 1;
}

/* Dropdown */
[data-testid="stSidebar"] [data-baseweb="select"] {
    background-color: #FFFFFF !important;
}

[data-testid="stSidebar"] [data-baseweb="select"] span,
[data-testid="stSidebar"] [data-baseweb="select"] div {
    color: #172B4D !important;
}

/* File uploader */
[data-testid="stSidebar"] [data-testid="stFileUploader"] {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] [data-testid="stFileUploader"] section {
    background-color: #FFFFFF !important;
}

/* Navigation radio buttons */
[data-testid="stSidebar"] [data-testid="stRadio"] label p {
    color: #FFFFFF !important;
}

/* Sidebar captions */
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
    color: #FFFFFF !important;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown(
    """
    <div style="
        font-size:32px;
        font-weight:900;
        color:white;
        letter-spacing:-1px;
        padding:8px 0;
    ">
        🎓 EduAnalytics
    </div>
    """,
    unsafe_allow_html=True
)

    st.caption("STUDENT PERFORMANCE SYSTEM")
    st.divider()

    st.markdown("### 📁 Upload Dataset")

    uploaded_file = st.file_uploader(
        "Upload Student Marks CSV",
        type=["csv"]
    )

    st.divider()

    st.markdown("### 📊 Dashboard")

    page = st.radio(
        "Navigation",
        [
            "Overview",
            "Student Records",
            "Student Profiles",
            "Automated Insights"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.caption("EduAnalytics v3.0")
    st.caption("Powered by Python & Streamlit")

    st.markdown("### 🔎 Student Filters")

    search = st.text_input(
        "Search Student",
        placeholder="Enter student name..."
    )

    performance_filter = st.selectbox(
        "Performance Category",
        [
            "All",
            "Satisfactory",
            "Needs Improvement",
            "Needs Attention"
        ]
    )


# ==========================================
# MAIN HEADER
# ==========================================

st.markdown(
    '<div class="main-title">🎓 Student Performance Analytics</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Monitor academic performance, '
    'analyze student results and discover actionable insights.</div>',
    unsafe_allow_html=True
)


# ==========================================
# UPLOAD CHECK
# ==========================================

if uploaded_file is None:

    st.info("👈 Upload your student_marks_30.csv file from the sidebar.")

    st.markdown("### Welcome to EduAnalytics")

    st.write(
        "Your academic analytics platform helps you understand "
        "student performance through interactive visualizations "
        "and automated student profiles."
    )

    st.stop()


# ==========================================
# READ CSV
# ==========================================

try:
    data = pd.read_csv(uploaded_file)
except Exception as e:
    st.error(f"Unable to read CSV: {e}")
    st.stop()


# ==========================================
# VALIDATE DATA
# ==========================================

required_columns = [
    "Student",
    "Maths",
    "Python",
    "DBMS",
    "Attendance"
]

missing = [
    col for col in required_columns
    if col not in data.columns
]

if missing:
    st.error(f"Missing columns: {', '.join(missing)}")
    st.stop()

subjects = ["Maths", "Python", "DBMS"]

for col in subjects + ["Attendance"]:
    data[col] = pd.to_numeric(
        data[col],
        errors="coerce"
    )

data = data.dropna(
    subset=required_columns
).copy()

if data.empty:
    st.error("No valid student records found.")
    st.stop()

if (
    (data[subjects] < 0).any().any()
    or (data[subjects] > 100).any().any()
    or (data["Attendance"] < 0).any()
    or (data["Attendance"] > 100).any()
):
    st.error("Marks and attendance must be between 0 and 100.")
    st.stop()


# ==========================================
# PERFORMANCE CALCULATIONS
# ==========================================

data["Average"] = data[subjects].mean(axis=1)

def check_performance(avg):

    if avg < 40:
        return "Needs Attention"

    elif avg < 60:
        return "Needs Improvement"

    return "Satisfactory"


data["Performance"] = data["Average"].apply(
    check_performance
)

correlation = data["Attendance"].corr(
    data["Average"]
)


# ==========================================
# FILTERS
# ==========================================

filtered_data = data.copy()

if search:
    filtered_data = filtered_data[
        filtered_data["Student"].astype(str).str.contains(
            search,
            case=False,
            na=False
        )
    ]

if performance_filter != "All":

    filtered_data = filtered_data[
        filtered_data["Performance"] == performance_filter
    ]


# ==========================================
# KPI CARDS
# ==========================================

st.markdown("### 📊 Performance Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("👨‍🎓 Total Students", len(filtered_data))

with col2:
    st.metric(
        "📈 Average Marks",
        f"{filtered_data['Average'].mean():.2f}"
        if len(filtered_data) else "0"
    )

with col3:
    st.metric(
        "🏆 Highest Average",
        f"{filtered_data['Average'].max():.2f}"
        if len(filtered_data) else "0"
    )

with col4:
    st.metric(
        "⚠️ Needs Attention",
        len(filtered_data[
            filtered_data["Performance"] == "Needs Attention"
        ])
    )


if filtered_data.empty:
    st.warning("No students match your selected filters.")
    st.stop()


# ==========================================
# OVERVIEW PAGE
# ==========================================

if page == "Overview":

    st.divider()

    st.markdown("### 📚 Subject-wise Performance")

    averages = filtered_data[subjects].mean()

    col1, col2 = st.columns(2)

    with col1:

        fig, ax = plt.subplots(figsize=(7, 4))

        bars = ax.bar(
            subjects,
            averages.values,
            color=["#3B82F6", "#8B5CF6", "#06B6D4"]
        )

        ax.set_ylim(0, 100)
        ax.set_ylabel("Average Marks")
        ax.set_title("Average Marks by Subject")

        ax.bar_label(bars, fmt="%.1f")

        fig.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

    with col2:

        counts = filtered_data["Performance"].value_counts()

        fig, ax = plt.subplots(figsize=(7, 4))

        ax.pie(
            counts.values,
            labels=counts.index,
            autopct="%1.1f%%",
            startangle=90,
            colors=["#10B981", "#F59E0B", "#EF4444"][
                :len(counts)
            ],
            wedgeprops={"width": 0.45}
        )

        ax.set_title("Performance Distribution")

        fig.tight_layout()
        st.pyplot(fig)
        plt.close(fig)


    st.divider()

    st.markdown("### 🏆 Top Performing Students")

    top = filtered_data.nlargest(
        min(5, len(filtered_data)),
        "Average"
    )

    fig, ax = plt.subplots(figsize=(9, 4))

    bars = ax.barh(
        top["Student"].astype(str),
        top["Average"],
        color="#3B82F6"
    )

    ax.invert_yaxis()
    ax.set_xlim(0, 100)
    ax.set_xlabel("Average Marks")
    ax.set_title("Top 5 Students")

    ax.bar_label(bars, fmt="%.1f")

    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)


    st.markdown("### 📈 Attendance vs Performance")

    fig, ax = plt.subplots(figsize=(9, 4))

    ax.scatter(
        filtered_data["Attendance"],
        filtered_data["Average"],
        color="#3B82F6",
        s=60
    )

    ax.set_xlabel("Attendance (%)")
    ax.set_ylabel("Average Marks")
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 105)

    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)


# ==========================================
# STUDENT RECORDS PAGE
# ==========================================

elif page == "Student Records":

    st.markdown("### 👨‍🎓 Student Database")

    st.dataframe(
        filtered_data[
            [
                "Student",
                "Maths",
                "Python",
                "DBMS",
                "Attendance",
                "Average",
                "Performance"
            ]
        ].round(2),
        use_container_width=True,
        hide_index=True
    )

    csv = filtered_data.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        "⬇️ Download Student Records",
        csv,
        "student_records.csv",
        "text/csv"
    )


# ==========================================
# STUDENT PROFILE SYSTEM
# ==========================================

elif page == "Student Profiles":

    st.markdown("## 🔍 Select Student")

    student_names = sorted(
        filtered_data["Student"].astype(str).unique()
    )

    selected_student = st.selectbox(
        "Select Student",
        student_names,
        label_visibility="collapsed",
        key="profile_student"
    )

    student = filtered_data[
        filtered_data["Student"].astype(str) == selected_student
    ].iloc[0]

    student_average = student["Average"]

    strongest = student[subjects].idxmax()
    weakest = student[subjects].idxmin()


    
    # Student profile without photos
    # NEW STUDENT PROFILE BANNER

    status = student["Performance"]

    st.markdown(
    f"""
<div class="profile-banner">
<div class="profile-avatar">👩🏻‍🎓</div>
<div>
<div class="profile-heading">
{selected_student}
<span class="status-pill">✓ {status}</span>
</div>
<div class="profile-subtitle">
Individual Academic Performance Profile
</div>
<div class="profile-average">
Overall Average: {student_average:.2f} / 100
</div>
</div>
</div>
""",
        unsafe_allow_html=True
    )

    st.divider()

    # Four metric cards
    st.markdown("### 📊 Academic Summary")

    c1, c2, c3, c4 = st.columns(4)

    metrics = [
    (c1, "📊 Average Marks",
     f"{student_average:.2f} / 100"),

    (c2, "👥 Attendance",
     f"{student['Attendance']:.1f}%"),

    (c3, "🏆 Strongest Subject",
     strongest),

    (c4, "⚠️ Weakest Subject",
     weakest)
]

    for col, label, value in metrics:
        with col:
            st.markdown(
                f"""
                <div class="profile-card">
                    <div class="profile-card-label">{label}</div>
                    <div class="profile-card-value">{value}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.write("")
    st.divider()

    # Charts
    chart1, chart2 = st.columns([1.3, 1])

    with chart1:

        st.markdown("### 📊 Subject-wise Marks")

        fig, ax = plt.subplots(figsize=(8, 4))

        values = [student[s] for s in subjects]

        bars = ax.bar(
            subjects,
            values,
            color=["#438CF5", "#9360EF", "#13B5D1"],
            width=0.55
        )

        ax.set_ylim(0, 100)
        ax.set_ylabel("Marks (%)")
        ax.grid(axis="y", alpha=0.15)
        ax.set_axisbelow(True)

        ax.bar_label(
            bars,
            fmt="%.1f",
            padding=5
        )

        fig.tight_layout()
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

    with chart2:

        st.markdown("### 🟠 Performance Status")

        counts = data["Performance"].value_counts()

        categories = [
            "Satisfactory",
            "Needs Improvement",
            "Needs Attention"
        ]

        category_counts = [
            counts.get(category, 0)
            for category in categories
        ]

        colors = ["#36C99A", "#FFB536", "#F04444"]

        fig, ax = plt.subplots(figsize=(7, 4))

        if sum(category_counts) > 0:

            ax.pie(
                category_counts,
                labels=None,
                colors=colors,
                startangle=90,
                wedgeprops={
                    "width": 0.42,
                    "edgecolor": "white"
                }
            )

            ax.text(
                0, 0,
                f"{student_average:.1f}%\nAverage",
                ha="center",
                va="center",
                fontsize=15,
                fontweight="bold"
            )

            ax.legend(
                categories,
                loc="center left",
                bbox_to_anchor=(1, 0.5),
                frameon=False
            )

        fig.tight_layout()
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

    st.write("")
    st.divider()

    # Recommendations and PDF
    rec_col, pdf_col = st.columns([1.5, 0.65])

    with rec_col:

        st.markdown(
            '<div class="recommendation-box">'
            '<div class="recommendation-title">'
            '💡 Personalized Recommendations</div>',
            unsafe_allow_html=True
        )

        if student[weakest] < 40:
            st.markdown(
                f"🔵 Focus more on {weakest} and improve subject fundamentals."
            )
        elif student[weakest] < 60:
            st.markdown(
                f"🔵 Regular practice is recommended for {weakest}."
            )
        else:
            st.markdown(
                "🔵 Maintain the current subject performance."
            )

        if student["Attendance"] < 75:
            st.markdown(
                "🔵 Improve classroom attendance for better academic progress."
            )
        else:
            st.markdown(
                "🔵 Maintain good attendance for continued performance."
            )

        st.markdown("</div>", unsafe_allow_html=True)

    with pdf_col:

        st.write("")
        st.write("")
        st.markdown("### 📄 Student Report")

        # Reuse your existing PDF generator if available
        def make_profile_pdf():

            from reportlab.lib.pagesizes import A4
            from reportlab.platypus import (
                SimpleDocTemplate,
                Paragraph,
                Spacer,
                Table,
                TableStyle
            )
            from reportlab.lib import colors
            from reportlab.lib.styles import getSampleStyleSheet

            buffer = BytesIO()

            doc = SimpleDocTemplate(
                buffer,
                pagesize=A4
            )

            styles = getSampleStyleSheet()

            elements = [
                Paragraph(
                    "EduAnalytics - Student Report",
                    styles["Title"]
                ),  
                Spacer(1, 20),
                Paragraph(
                    f"Student: {selected_student}",
                    styles["Heading2"]
                ),
                Spacer(1, 15)
            ]

            table_data = [
                ["Academic Detail", "Result"],
                ["Maths", str(student["Maths"])],
                ["Python", str(student["Python"])],
                ["DBMS", str(student["DBMS"])],
                ["Attendance", f"{student['Attendance']:.1f}%"],
                ["Average", f"{student_average:.2f}"],
                ["Performance", status]
            ]

            table = Table(table_data)

            table.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0),
                 colors.HexColor("#172B4D")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                ("PADDING", (0, 0), (-1, -1), 10)
            ]))

            elements.append(table)
            doc.build(elements)

            buffer.seek(0)
            return buffer.getvalue()

        try:

            pdf = make_profile_pdf()

            safe_name = "".join(
                c if c.isalnum() else "_"
                for c in selected_student
            )

            st.download_button(
                "⬇️ Download Student PDF Report",
                data=pdf,
                file_name=f"{safe_name}_report.pdf",
                mime="application/pdf",
                use_container_width=True
            )

        except ImportError:

            st.warning(
                "Install PDF library: py -m pip install reportlab"
            )



# ==========================================
# AUTOMATED INSIGHTS
# ==========================================

elif page == "Automated Insights":

    st.markdown("## 💡 Automated Performance Insights")

    averages = filtered_data[subjects].mean()

    strongest = averages.idxmax()
    weakest = averages.idxmin()

    col1, col2 = st.columns(2)

    col1.metric(
        "Strongest Subject",
        strongest
    )

    col2.metric(
        "Weakest Subject",
        weakest
    )

    overall = filtered_data["Average"].mean()

    if overall < 40:

        st.error("Additional academic support is recommended.")

    elif overall < 60:

        st.warning("More practice and revision are recommended.")

    else:

        st.success("Overall student performance is satisfactory.")

    st.info(
        f"Focus additional practice sessions on {weakest}."
    )

    attention = filtered_data[
        filtered_data["Performance"] == "Needs Attention"
    ]

    st.markdown("### 🚨 Students Requiring Attention")

    if not attention.empty:

        st.dataframe(
            attention[
                ["Student", "Average", "Performance"]
            ].round(2),
            use_container_width=True,
            hide_index=True
        )

    else:

        st.success("No students require urgent attention.")


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <div style="text-align:center;color:#718096;padding:15px;">
        <b>EduAnalytics v3.0</b>
        <br>
        Student Performance Analytics System
        <br>
        Built with Python, Pandas, Matplotlib and Streamlit
        <br>
        © 2026 Academic Analytics Project
    </div>
    """,
    unsafe_allow_html=True
)
