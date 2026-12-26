
import pandas as pd

from src.preprocessing import process_job_data


def get_skill_demand(jobs):
    """
    Count how many job postings mention each skill.
    """

    skill_counts = {}

    for skills in jobs["extracted_skills"]:

        for skill in skills:

            skill_counts[skill] = (
                skill_counts.get(skill, 0) + 1
            )

    result = pd.DataFrame(
        list(skill_counts.items()),
        columns=["Skill", "Job_Count"]
    )

    return result.sort_values(
        by="Job_Count",
        ascending=False
    ).reset_index(drop=True)


def get_role_distribution(jobs):
    """
    Count job postings for each job role.
    """

    return jobs["job_title"].value_counts().reset_index(
        name="Job_Count"
    ).rename(columns={"index": "Job_Title"})


def get_location_distribution(jobs):
    """
    Count job postings by location.
    """

    return jobs["location"].value_counts().reset_index(
        name="Job_Count"
    ).rename(columns={"index": "Location"})


def get_salary_analysis(jobs):
    """
    Calculate average salary ranges by job role.

    Salary values are annual INR amounts.
    """

    salary_data = jobs.copy()

    salary_data["average_salary"] = (
        salary_data["salary_min"] +
        salary_data["salary_max"]
    ) / 2

    result = salary_data.groupby("job_title").agg(
        average_min_salary=("salary_min", "mean"),
        average_max_salary=("salary_max", "mean"),
        average_salary=("average_salary", "mean"),
        posting_count=("job_id", "count")
    ).reset_index()

    return result.round(2)


if __name__ == "__main__":

    # Load processed job data
    jobs = process_job_data()

    print("\nJOB MARKET ANALYSIS")
    print("============================")

    # 1. Skill demand
    print("\n1. MOST DEMANDED SKILLS")

    skill_demand = get_skill_demand(jobs)

    print(skill_demand.head(10).to_string(index=False))

    # 2. Job role distribution
    print("\n2. JOB ROLE DISTRIBUTION")

    role_distribution = get_role_distribution(jobs)

    print(role_distribution.to_string(index=False))

    # 3. Location distribution
    print("\n3. LOCATION DISTRIBUTION")

    location_distribution = get_location_distribution(jobs)

    print(location_distribution.to_string(index=False))

    # 4. Salary analysis
    print("\n4. SALARY ANALYSIS")

    salary_analysis = get_salary_analysis(jobs)

    print(salary_analysis.to_string(index=False))

    print("\nAnalysis completed successfully!")
