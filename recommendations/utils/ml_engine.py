
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_similarity(resume_text, job_text):

    documents = [resume_text, job_text]

    vectorizer = TfidfVectorizer(stop_words="english")

    vectors = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(
        vectors[0],
        vectors[1]
    )

    score = similarity[0][0] * 100

    return round(float(score), 2)


def analyze_skills(resume_skills, job_skills):
    # Convert both lists into lowercase sets.
    resume_set = {skill.lower() for skill in resume_skills}
    job_set = {skill.lower() for skill in job_skills}

    # Find skills present in both lists.
    matched_skills = resume_set & job_set

    # Find skills required by the job
    # but missing from the resume.
    missing_skills = job_set - resume_set

    # Return matched and missing skills.
    return sorted(matched_skills), sorted(missing_skills)



# resume = ["Python", "SQL", "Machine Learning", "Git"]
# job = ["python", "SQL", "Docker", "AWS"]

# matched, missing = analyze_skills(resume, job)
# print("Matched:", matched)  # Output: {'python', 'sql'}
# print("Missing:", missing)  # Output: {'docker', 'aws'}


def calculate_skill_score(resume_skills, job_skills):

    resume_set = {
        skill.lower() for skill in resume_skills
    }

    job_set = {
        skill.lower() for skill in job_skills
    }

    if not job_set:
        return 0.0

    matched_skills = resume_set & job_set

    score = (
        len(matched_skills) / len(job_set)
    ) * 100

    return round(score, 2)


def calculate_final_score(text_score, skill_score):

    final_score = (
        text_score * 0.4
    ) + (
        skill_score * 0.6
    )

    return round(final_score, 2)

