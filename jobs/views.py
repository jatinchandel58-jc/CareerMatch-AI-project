from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.permissions import AllowAny, IsAdminUser

from .models import Job, Skill
from .serializers import JobSerializer, SkillSerializer


from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend


class JobViewSet(viewsets.ModelViewSet):

    serializer_class = JobSerializer

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    filterset_fields = [
        "location",
        "experience",
        "job_type",
        "is_active",
    ]

    search_fields = [
        "title",
        "company_name",
        "description",
        "skills__name",
    ]

    ordering_fields = [
        "created_at",
        "min_salary",
        "max_salary",
    ]

    def get_queryset(self):

        queryset = Job.objects.all()

        if not self.request.user.is_staff:
            queryset = queryset.filter(is_active=True)

        return queryset.prefetch_related(
            "skills"
        ).order_by("-created_at")

    def get_permissions(self):

        if self.action in ["list", "retrieve"]:
            permission_classes = [AllowAny]
        else:
            permission_classes = [IsAdminUser]

        return [permission() for permission in permission_classes]


class SkillViewSet(viewsets.ModelViewSet):

    queryset = Skill.objects.all().order_by("name")

    serializer_class = SkillSerializer

    def get_permissions(self):

        if self.action in ["list", "retrieve"]:
            permission_classes = [AllowAny]
        else:
            permission_classes = [IsAdminUser]

        return [permission() for permission in permission_classes]
