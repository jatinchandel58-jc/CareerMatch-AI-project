from django.shortcuts import render
from django.db import transaction

from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import ValidationError

from .models import Resume, ExtractedSkill
from .serializers import ResumeSerializer

from .utils.pdf_extractor import extract_text_from_pdf
from .utils.skill_extractor import extract_skills


class ResumeUploadAPIView(generics.CreateAPIView):

    serializer_class = ResumeSerializer
    permission_classes = [IsAuthenticated]

    @transaction.atomic
    def perform_create(self, serializer):

        resume = serializer.save(
            user=self.request.user
        )

        try:
            resume.file.open("rb")

            try:
                extracted_text = extract_text_from_pdf(
                    resume.file
                )
            finally:
                resume.file.close()

            if not extracted_text.strip():
                raise ValidationError(
                    "No readable text found in PDF."
                )

            skills = extract_skills(extracted_text)

            resume.extracted_text = extracted_text
            resume.save(update_fields=["extracted_text"])

            ExtractedSkill.objects.bulk_create([
                ExtractedSkill(
                    resume=resume,
                    name=skill
                )
                for skill in skills
            ])

        except ValidationError:
            raise

        except Exception:
            raise ValidationError(
                "Unable to process this PDF. Please upload a valid PDF."
            )


class ResumeListAPIView(generics.ListAPIView):

    serializer_class = ResumeSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        return Resume.objects.filter(
            user=self.request.user
        ).order_by("-uploaded_at")


class ResumeDetailAPIView(generics.RetrieveAPIView):

    serializer_class = ResumeSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        return Resume.objects.filter(
            user=self.request.user
        )


class ResumeDeleteAPIView(generics.DestroyAPIView):

    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        return Resume.objects.filter(
            user=self.request.user
        )

