
from django.db import transaction

from jobs.models import Job
from recommendations.models import JobRecommendation

from .ml_engine import (
    calculate_similarity,
    analyze_skills,
    calculate_skill_score,
    calculate_final_score
)

MINIMUM_MATCH_SCORE = 40


@transaction.atomic
def recommend_jobs(resume):
    if not resume.extracted_text.strip():
        raise ValueError("Resume text is empty.")
    
    JobRecommendation.objects.filter(
    resume=resume
    ).delete()

    resume_skills = list(
        resume.skills.values_list("name", flat=True)
    )

    jobs = Job.objects.filter(
        is_active=True
    ).prefetch_related("skills")

    recommendations = []

    for job in jobs:

        job_skills = list(
            job.skills.values_list("name", flat=True)
        )

        job_text = f"""
        {job.title}
        {job.description}
        {' '.join(job_skills)}
        """

        # Calculate text similarity
        text_score = calculate_similarity(
            resume.extracted_text,
            job_text
        )

        # Calculate skill matching score
        skill_score = calculate_skill_score(
            resume_skills,
            job_skills
        )

        # Calculate final weighted score
        final_score = calculate_final_score(
            text_score,
            skill_score
        )
        if final_score < MINIMUM_MATCH_SCORE:
            continue

        # Find matched and missing skills
        matched, missing = analyze_skills(
            resume_skills,
            job_skills
        )

        # Save recommendation history
        JobRecommendation.objects.create(
            user=resume.user,
            resume=resume,
            job=job,
            similarity_score=final_score,
            matched_skills=matched,
            missing_skills=missing
        )

        recommendations.append({
            "job_id": job.id,
            "title": job.title,
            "company_name": job.company_name,
            "text_score": text_score,
            "skill_score": skill_score,
            "similarity_score": final_score,
            "matched_skills": matched,
            "missing_skills": missing
        })

    recommendations.sort(
        key=lambda item: item["similarity_score"],
        reverse=True
    )

    return recommendations
