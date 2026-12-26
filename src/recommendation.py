
from src.preprocessing import process_job_data


def recommend_jobs(candidate_skills, top_n=5):
    """
    Recommend job roles based on candidate skills.
    """

    jobs = process_job_data()

    # Normalize candidate skills
    candidate_skills = {
        skill.strip().lower()
        for skill in candidate_skills
        if isinstance(skill, str) and skill.strip()
    }

    if not candidate_skills:
        return []

    recommendations = []

    # Analyze each job posting
    for _, job in jobs.iterrows():

        required_skills = set(job["extracted_skills"])

        required_lower = {
            skill.lower() for skill in required_skills
        }

        matched = candidate_skills.intersection(
            required_lower
        )

        total_required = len(required_lower)

        percentage = (
            len(matched) / total_required * 100
            if total_required > 0 else 0
        )

        recommendations.append({
            "job_title": job["job_title"],
            "company": job["company"],
            "location": job["location"],
            "matched_skills": sorted(matched),
            "match_percentage": round(percentage, 2)
        })

    # Sort from highest match to lowest match
    recommendations.sort(
        key=lambda x: x["match_percentage"],
        reverse=True
    )

    return recommendations[:top_n]


if __name__ == "__main__":

    my_skills = [
        "Python",
        "SQL",
        "Excel",
        "Power BI",
        "Statistics"
    ]

    results = recommend_jobs(my_skills)

    print("\nJOB RECOMMENDATIONS")
    print("-------------------------")

    for index, job in enumerate(results, start=1):

        print(f"\n{index}. {job['job_title']}")

        print("Company:", job["company"])

        print("Location:", job["location"])

        print(
            "Matched Skills:",
            ", ".join(job["matched_skills"])
        )

        print(
            "Match Percentage:",
            str(job["match_percentage"]) + "%"
        )
