from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from rest_framework.generics import (
    ListAPIView,
    RetrieveAPIView,
    DestroyAPIView
)

from resumes.models import Resume
from .models import JobRecommendation

from .serializers import RecommendationHistorySerializer
from .serializers import JobRecommendationSerializer

from .utils.recommendation_service import recommend_jobs


class JobRecommendationAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        resume_id = request.data.get("resume_id")

        if not resume_id:
            return Response(
                {"message": "Resume ID is required."},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            resume = Resume.objects.get(
                id=resume_id,
                user=request.user
            )

        except Resume.DoesNotExist:
            return Response(
                {"message": "Resume not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        results = recommend_jobs(resume)

        serializer = JobRecommendationSerializer(
            results,
            many=True
        )

        return Response(
            {
                "message": "Job recommendations generated successfully.",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )



class RecommendationHistoryListAPIView(ListAPIView):

    serializer_class = RecommendationHistorySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        queryset = JobRecommendation.objects.filter(
            user=self.request.user
        ).select_related(
            "resume",
            "job"
        ).order_by("-created_at")

        resume_id = self.request.query_params.get("resume_id")

        if resume_id:
            queryset = queryset.filter(resume_id=resume_id)

        return queryset


class RecommendationHistoryDetailAPIView(RetrieveAPIView):

    serializer_class = RecommendationHistorySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        return JobRecommendation.objects.filter(
            user=self.request.user
        ).select_related("resume", "job")


class RecommendationHistoryDeleteAPIView(DestroyAPIView):

    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        return JobRecommendation.objects.filter(
            user=self.request.user
        )
