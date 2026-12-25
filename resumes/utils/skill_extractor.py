
import re


SKILLS = {
    "Python": ["python"],
    "Django": ["django"],
    "Django REST Framework": ["django rest framework", "drf"],
    "Machine Learning": ["machine learning"],
    "SQL": ["sql"],
    "PostgreSQL": ["postgresql", "postgres"],
    "MySQL": ["mysql"],
    "HTML": ["html"],
    "CSS": ["css"],
    "JavaScript": ["javascript"],
    "React": ["react"],
    "Pandas": ["pandas"],
    "NumPy": ["numpy"],
    "Scikit-learn": ["scikit-learn", "sklearn"],
    "Power BI": ["power bi"],
    "Excel": ["excel"],
    "Tableau": ["tableau"],
    "Git": ["git"],
    "Docker": ["docker"],
}


def extract_skills(text):

    found_skills = []

    text = text.lower()

    for skill, keywords in SKILLS.items():

        for keyword in keywords:

            pattern = r"(?<!\w)" + re.escape(keyword) + r"(?!\w)"

            if re.search(pattern, text):

                found_skills.append(skill)
                break

    return found_skills
