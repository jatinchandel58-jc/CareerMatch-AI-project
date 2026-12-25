from rest_framework import serializers
from .models import JobRecommendation

class JobRecommendationSerializer(serializers.Serializer):

    job_id = serializers.IntegerField()
    title = serializers.CharField()
    company_name = serializers.CharField()
    text_score = serializers.FloatField()
    skill_score =  serializers.FloatField()
    similarity_score = serializers.FloatField()
    matched_skills = serializers.ListField(
        child=serializers.CharField()
    )
    missing_skills = serializers.ListField(
        child=serializers.CharField()
    )


class RecommendationHistorySerializer(serializers.ModelSerializer):

    job_title = serializers.CharField(
        source="job.title",
        read_only=True
    )

    company_name = serializers.CharField(
        source="job.company_name",
        read_only=True
    )

    class Meta:
        model = JobRecommendation

        fields = [
            "id",
            "resume",
            "job",
            "job_title",
            "company_name",
            "similarity_score",
            "matched_skills",
            "missing_skills",
            "created_at"
        ]

        read_only_fields = fields
