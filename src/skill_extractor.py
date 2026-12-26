
import re


# Technical skills dictionary
SKILL_KEYWORDS = [
    "Python",
    "Java",
    "C++",
    "JavaScript",
    "SQL",
    "HTML",
    "CSS",
    "React",
    "Node.js",
    "Django",
    "Flask",
    "Spring Boot",
    "REST APIs",
    "Excel",
    "Power BI",
    "Tableau",
    "Pandas",
    "NumPy",
    "Scikit-learn",
    "TensorFlow",
    "PyTorch",
    "Machine Learning",
    "Deep Learning",
    "Natural Language Processing",
    "NLP",
    "Data Science",
    "Data Analysis",
    "Data Visualization",
    "Statistics",
    "AWS",
    "Azure",
    "Docker",
    "Kubernetes",
    "Git",
    "Linux",
    "Apache Spark",
    "PostgreSQL",
    "MySQL",
    "MongoDB",
    "Cybersecurity",
    "Cloud Computing"
]


def extract_skills(text):
    """
    Extract technical skills from a job description.
    """

    if not isinstance(text, str):
        return []

    extracted_skills = []

    for skill in SKILL_KEYWORDS:

        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text, re.IGNORECASE):
            extracted_skills.append(skill)

    return extracted_skills


if __name__ == "__main__":

    sample_description = """
    Looking for a Data Analyst with Python, SQL,
    Excel, Power BI, Machine Learning and Statistics.
    """

    skills = extract_skills(sample_description)

    print("Job Description:")
    print(sample_description)

    print("\nExtracted Skills:")

    for skill in skills:
        print("-", skill)
