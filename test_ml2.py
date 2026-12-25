
# from recommendations.utils.ml_engine import calculate_similarity

# resume = """
# Python developer with Django, REST API,
# PostgreSQL and SQL knowledge.
# """

# job = """
# We are looking for a Python Django developer.
# Knowledge of REST API and PostgreSQL is required.
# """

# score = calculate_similarity(resume, job)

# print("Job Match Score:", score, "%")


from recommendations.utils.ml_engine import (
    calculate_similarity,
    calculate_skill_score,
    calculate_final_score
)

resume = """
Python developer with Django, SQL and PostgreSQL knowledge.
"""

job = """
Looking for Python Django developer with SQL,
Docker and AWS knowledge.
"""

resume_skills = ["Python", "Django", "SQL", "PostgreSQL"]

job_skills = ["Python", "Django", "SQL", "Docker", "AWS"]

text_score = calculate_similarity(resume, job)

skill_score = calculate_skill_score(
    resume_skills,
    job_skills
)

final_score = calculate_final_score(
    text_score,
    skill_score
)

print("Text Score:", text_score)
print("Skill Score:", skill_score)
print("Final Score:", final_score)
