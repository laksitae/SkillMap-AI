
import streamlit as st
import plotly.express as px

from src.data_loader import load_job_data
from src.preprocessing import process_job_data
from src.skill_gap import analyze_skill_gap
from src.recommendation import recommend_jobs
from src.analysis import (
    get_skill_demand,
    get_role_distribution,
    get_location_distribution,
    get_salary_analysis
)


# -----------------------------------
# PAGE CONFIGURATION
# -----------------------------------

st.set_page_config(
    page_title="SkillMap AI",
    page_icon="🎯",
    layout="wide"
)


# -----------------------------------
# CUSTOM STYLING
# -----------------------------------

st.markdown("""
<style>

.main-title {
    font-size: 40px;
    font-weight: bold;
    color: #4F46E5;
}

.subtitle {
    font-size: 18px;
    color: #64748b;
}

</style>
""", unsafe_allow_html=True)


# -----------------------------------
# LOAD DATA
# -----------------------------------

@st.cache_data
def load_data():
    return process_job_data()


try:
    jobs = load_data()

except Exception as error:
    st.error(f"Unable to load job data: {error}")
    st.stop()


# -----------------------------------
# SIDEBAR
# -----------------------------------

st.sidebar.title("🎯 SkillMap AI")

st.sidebar.caption("Job Market & Skill Gap Analyzer")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Job Market Analysis",
        "Skill Gap Analyzer",
        "Job Recommendations"
    ]
)


# -----------------------------------
# DASHBOARD
# -----------------------------------

if page == "Dashboard":

    st.markdown(
        '<div class="main-title">SkillMap AI</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'Discover your skills. Explore career opportunities.'
        '</div>',
        unsafe_allow_html=True
    )

    st.divider()

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Job Postings",
        len(jobs)
    )

    col2.metric(
        "Unique Job Roles",
        jobs["job_title"].nunique()
    )

    col3.metric(
        "Locations",
        jobs["location"].nunique()
    )

    st.subheader("Job Postings Overview")

    role_data = get_role_distribution(jobs)

    fig = px.bar(
        role_data,
        x="job_title",
        y="Job_Count",
        title="Job Postings by Role",
        labels={
            "job_title": "Job Role",
            "Job_Count": "Number of Postings"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

    st.info(
        "This application currently uses synthetic demo job data."
    )


# -----------------------------------
# JOB MARKET ANALYSIS
# -----------------------------------

elif page == "Job Market Analysis":

    st.title("📊 Job Market Analysis")

    st.write(
        "Explore skill demand, job roles, locations and salaries."
    )

    skill_data = get_skill_demand(jobs)

    st.subheader("Most Demanded Skills")

    fig1 = px.bar(
        skill_data.head(10),
        x="Job_Count",
        y="Skill",
        orientation="h",
        title="Top 10 Technical Skills"
    )

    st.plotly_chart(fig1, use_container_width=True)

    st.subheader("Job Distribution by Location")

    location_data = get_location_distribution(jobs)

    fig2 = px.pie(
        location_data,
        names="location",
        values="Job_Count",
        title="Job Postings by Location"
    )

    st.plotly_chart(fig2, use_container_width=True)

    st.subheader("Salary Analysis")

    salary_data = get_salary_analysis(jobs)

    st.dataframe(
        salary_data,
        use_container_width=True
    )


# -----------------------------------
# SKILL GAP ANALYZER
# -----------------------------------

elif page == "Skill Gap Analyzer":

    st.title("🔍 Skill Gap Analyzer")

    st.write(
        "Compare your current skills with job requirements."
    )

    candidate_input = st.text_area(
        "Enter your skills separated by commas",
        placeholder="Python, SQL, Excel, Power BI"
    )

    available_roles = sorted(
        jobs["job_title"].unique().tolist()
    )

    selected_role = st.selectbox(
        "Select your target job role",
        available_roles
    )

    if st.button("Analyze My Skills"):

        if not candidate_input.strip():

            st.warning("Please enter your skills.")

        else:

            candidate_skills = [
                skill.strip()
                for skill in candidate_input.split(",")
                if skill.strip()
            ]

            result = analyze_skill_gap(
                candidate_skills,
                selected_role
            )

            st.subheader("Analysis Results")

            st.metric(
                "Skill Match Percentage",
                f"{result['match_percentage']}%"
            )

            st.progress(
                result["match_percentage"] / 100
            )

            col1, col2 = st.columns(2)

            with col1:

                st.success("Matched Skills")

                for skill in result["matched_skills"]:
                    st.write("✅", skill)

            with col2:

                st.warning("Missing Skills")

                for skill in result["missing_skills"]:
                    st.write("📌", skill)


# -----------------------------------
# JOB RECOMMENDATIONS
# -----------------------------------

elif page == "Job Recommendations":

    st.title("💼 Job Recommendations")

    st.write(
        "Find job postings that match your existing skills."
    )

    candidate_input = st.text_area(
        "Enter your skills",
        placeholder="Python, SQL, Excel, Power BI"
    )

    top_n = st.slider(
        "Number of recommendations",
        min_value=1,
        max_value=15,
        value=5
    )

    if st.button("Find Matching Jobs"):

        if not candidate_input.strip():

            st.warning("Please enter your skills.")

        else:

            candidate_skills = [
                skill.strip()
                for skill in candidate_input.split(",")
                if skill.strip()
            ]

            results = recommend_jobs(
                candidate_skills,
                top_n
            )

            st.subheader("Recommended Jobs")

            for index, job in enumerate(results, start=1):

                with st.expander(
                    f"{index}. {job['job_title']} "
                    f"— {job['match_percentage']}% match"
                ):

                    st.write("Company:", job["company"])

                    st.write("Location:", job["location"])

                    st.write(
                        "Matched Skills:",
                        ", ".join(job["matched_skills"])
                    )

                    st.progress(
                        job["match_percentage"] / 100
                    )


# -----------------------------------
# FOOTER
# -----------------------------------

st.sidebar.divider()

st.sidebar.caption(
    "SkillMap AI | Built with Python and Streamlit"
)

st.sidebar.caption(
    "Synthetic demo data — not live job listings."
)
