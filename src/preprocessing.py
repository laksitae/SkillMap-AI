
from src.data_loader import load_job_data
from src.skill_extractor import extract_skills


def process_job_data():

    # Load job postings
    jobs = load_job_data()

    # Extract skills from every job description
    jobs["extracted_skills"] = jobs["description"].apply(
        extract_skills
    )

    # Count the number of skills in each job
    jobs["skill_count"] = jobs["extracted_skills"].apply(
        len
    )

    return jobs


if __name__ == "__main__":

    processed_jobs = process_job_data()

    print("Job skill extraction completed!")

    print("\nJob titles and extracted skills:")

    for _, job in processed_jobs.iterrows():

        print("\nJob Title:", job["job_title"])

        print("Skills:", ", ".join(job["extracted_skills"]))

        print("Total Skills:", job["skill_count"])

    print("\nTotal processed jobs:", len(processed_jobs))
