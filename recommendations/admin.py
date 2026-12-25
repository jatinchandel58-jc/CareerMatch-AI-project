from django.contrib import admin
from .models import JobRecommendation


@admin.register(JobRecommendation)
class JobRecommendationAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "user",
        "resume",
        "job",
        "similarity_score",
        "created_at"
    )

    list_filter = ("created_at",)

    search_fields = (
        "user__email",
        "job__title",
        "job__company_name"
    )