# SkillMap-AI 🚀
### AI-Powered Job Market Analysis & Skill Gap Recommendation System

## 📌 Overview

SkillMap-AI is an intelligent job market analysis and skill recommendation system designed to help students and job seekers understand current industry requirements.

The project analyzes job postings, identifies in-demand technical skills, evaluates skill gaps, and recommends relevant skills to improve career readiness.

It uses Python-based data analysis and machine learning techniques to transform job market data into meaningful insights.

## 🎯 Objectives

- Analyze job market trends using job posting datasets.
- Identify the most demanded technical skills.
- Extract relevant skills from job descriptions.
- Analyze skill gaps between existing and required skills.
- Recommend skills based on industry demand.
- Support informed career and learning decisions.

## ✨ Key Features

- **Job Market Analysis:** Identifies the most demanded skills across job postings.
- **Skill Extraction:** Extracts technical skills from job descriptions.
- **Skill Gap Analysis:** Identifies missing skills based on job requirements.
- **Skill Recommendations:** Suggests relevant skills for career development.
- **Data Processing:** Cleans and preprocesses job posting data.
- **Visual Analytics:** Presents meaningful insights through data analysis and visualizations.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning |
| Streamlit | Interactive web application |
| Plotly | Data visualization |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
SkillMap-AI/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── job_postings.csv
│
└── src/
    ├── __init__.py
    ├── analysis.py
    ├── data_loader.py
    ├── preprocessing.py
    ├── recommendation.py
    ├── skill_extractor.py
    └── skill_gap.py
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/laksitae/SkillMap-AI.git
```

### 2. Navigate to the project directory

```bash
cd SkillMap-AI
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

## 📊 Sample Analysis Results

The initial job market analysis identified the following in-demand skills:

| Skill | Job Count |
|---|---:|
| Python | 11 |
| SQL | 9 |
| Docker | 6 |
| Git | 5 |
| AWS | 5 |

*These are sample results from the current dataset and may change when the dataset is updated.*

## 🔍 How It Works

1. **Data Collection:** Loads job posting information from the dataset.
2. **Preprocessing:** Cleans and prepares job descriptions.
3. **Skill Extraction:** Identifies technical skills mentioned in job descriptions.
4. **Market Analysis:** Calculates skill demand across job postings.
5. **Skill Gap Identification:** Compares existing skills with required skills.
6. **Recommendation:** Suggests relevant skills based on the analysis.

## 🚀 Future Enhancements

- Integrate real-time job market APIs.
- Implement advanced NLP-based skill extraction.
- Add personalized career recommendations.
- Include interactive dashboards and visualizations.
- Expand the dataset with multiple job roles and industries.
- Improve recommendation accuracy using machine learning.

## 👩‍💻 Author

**Laksita E**

Data Science Student  
Vellore Institute of Technology (VIT), Vellore

GitHub: https://github.com/laksitae

---

⭐ If you find this project interesting, feel free to explore the repository!
