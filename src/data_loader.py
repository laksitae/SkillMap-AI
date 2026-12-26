
import pandas as pd
from pathlib import Path


# Get the project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Dataset location
DATA_FILE = PROJECT_ROOT / "data" / "job_postings.csv"


def load_job_data():
    """
    Load job postings from the CSV dataset.
    """

    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_FILE}"
        )

    df = pd.read_csv(DATA_FILE)

    return df


def validate_job_data(df):
    """
    Validate the job dataset.
    """

    required_columns = [
        "job_id",
        "job_title",
        "company",
        "location",
        "experience",
        "salary_min",
        "salary_max",
        "description"
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing columns: {missing_columns}"
        )

    if df.empty:
        raise ValueError("The dataset is empty.")

    return True


if __name__ == "__main__":

    jobs = load_job_data()

    validate_job_data(jobs)

    print("Dataset loaded successfully!")
    print("Total job postings:", len(jobs))

    print("\nAvailable columns:")
    print(jobs.columns.tolist())

    print("\nFirst five job postings:")
    print(jobs.head())
