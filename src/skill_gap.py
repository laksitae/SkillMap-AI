
from src.preprocessing import process_job_data


def analyze_skill_gap(candidate_skills, job_title):
    """
    Compare candidate skills with the requirements
    of a selected job role.
    """

    jobs = process_job_data()

    # Find jobs matching the selected role
    matching_jobs = jobs[
        jobs["job_title"].str.lower() == job_title.lower()
    ]

    if matching_jobs.empty:
        raise ValueError(
            f"No job found for role: {job_title}"
        )

    # Combine required skills across matching job postings
    required_skills = set()

    for skills in matching_jobs["extracted_skills"]:
        required_skills.update(skills)

    # Normalize candidate skills
    candidate_skills = {
        skill.strip().lower()
        for skill in candidate_skills
        if isinstance(skill, str) and skill.strip()
    }

    # Compare skills without case sensitivity
    matched_skills = sorted(
        skill for skill in required_skills
        if skill.lower() in candidate_skills
    )

    missing_skills = sorted(
        skill for skill in required_skills
        if skill.lower() not in candidate_skills
    )

    total_required = len(required_skills)

    match_percentage = (
        len(matched_skills) / total_required * 100
        if total_required > 0 else 0
    )

    return {
        "job_title": job_title,
        "required_skills": sorted(required_skills),
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "match_percentage": round(match_percentage, 2)
    }


if __name__ == "__main__":

    # Example candidate skills
    my_skills = [
        "Python",
        "SQL",
        "Excel",
        "Power BI"
    ]

    selected_role = "Data Scientist"

    result = analyze_skill_gap(
        my_skills,
        selected_role
    )

    print("\nSKILL GAP ANALYSIS")
    print("-------------------------")

    print("Selected Role:", result["job_title"])

    print("\nRequired Skills:")
    print(", ".join(result["required_skills"]))

    print("\nMatched Skills:")
    print(", ".join(result["matched_skills"]))

    print("\nMissing Skills:")
    print(", ".join(result["missing_skills"]))

    print(
        "\nSkill Match Percentage:",
        str(result["match_percentage"]) + "%"
    )
