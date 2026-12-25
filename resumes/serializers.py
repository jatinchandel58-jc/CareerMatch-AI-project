from rest_framework import serializers

from .models import Resume, ExtractedSkill


class ExtractedSkillSerializer(serializers.ModelSerializer):

    class Meta:
        model = ExtractedSkill
        fields = ["id", "name"]


class ResumeSerializer(serializers.ModelSerializer):

    skills = ExtractedSkillSerializer(
        many=True,
        read_only=True
    )

    class Meta:
        model = Resume

        fields = [
            "id",
            "title",
            "file",
            "extracted_text",
            "skills",
            "uploaded_at",
        ]

        read_only_fields = [
            "id",
            "extracted_text",
            "skills",
            "uploaded_at",
        ]

    def validate_file(self, value):

        if not value.name.lower().endswith(".pdf"):
            raise serializers.ValidationError(
                "Only PDF files are allowed."
            )

        if value.size > 5 * 1024 * 1024:
            raise serializers.ValidationError(
                "File size must not exceed 5 MB."
            )

        return value