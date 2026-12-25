
from rest_framework import serializers

from .models import Job, Skill


class SkillSerializer(serializers.ModelSerializer):

    class Meta:
        model = Skill
        fields = ["id", "name"]


class JobSerializer(serializers.ModelSerializer):

    skills = SkillSerializer(many=True, read_only=True)

    skill_ids = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Skill.objects.all(),
        write_only=True,
        source="skills"
    )

    class Meta:
        model = Job

        fields = [
            "id",
            "title",
            "company_name",
            "description",
            "location",
            "experience",
            "job_type",
            "min_salary",
            "max_salary",
            "skills",
            "skill_ids",
            "is_active",
            "created_at",
        ]

        read_only_fields = [
            "id",
            "created_at",
        ]

    def validate(self, attrs):

        min_salary = attrs.get(
            "min_salary",
            getattr(self.instance, "min_salary", None)
        )

        max_salary = attrs.get(
            "max_salary",
            getattr(self.instance, "max_salary", None)
        )

        if (
            min_salary is not None
            and max_salary is not None
            and min_salary > max_salary
        ):
            raise serializers.ValidationError(
                "Minimum salary cannot exceed maximum salary."
            )

        return attrs

    def create(self, validated_data):

        skills = validated_data.pop("skills", [])

        job = Job.objects.create(**validated_data)

        job.skills.set(skills)

        return job

    def update(self, instance, validated_data):

        skills = validated_data.pop("skills", None)

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        instance.save()

        if skills is not None:
            instance.skills.set(skills)

        return instance
