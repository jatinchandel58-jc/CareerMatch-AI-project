from django.contrib import admin

from django.contrib import admin

from .models import Job, Skill


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):

    list_display = ["id", "name", "created_at"]

    search_fields = ["name"]


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):

    list_display = [
        "title",
        "company_name",
        "location",
        "experience",
        "job_type",
        "is_active",
    ]

    list_filter = [
        "experience",
        "job_type",
        "is_active",
    ]

    search_fields = [
        "title",
        "company_name",
        "location",
    ]

    filter_horizontal = ["skills"]