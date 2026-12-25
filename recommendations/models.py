from django.db import models
from django.conf import settings

from resumes.models import Resume
from jobs.models import Job


class JobRecommendation(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="recommendations"
    )

    resume = models.ForeignKey(
        Resume,
        on_delete=models.CASCADE,
        related_name="recommendations"
    )

    job = models.ForeignKey(
        Job,
        on_delete=models.CASCADE,
        related_name="recommendations"
    )

    similarity_score = models.FloatField()

    matched_skills = models.JSONField(default=list)

    missing_skills = models.JSONField(default=list)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.email} - {self.job.title}"
