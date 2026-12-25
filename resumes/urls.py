from django.urls import path

from .views import (
    ResumeUploadAPIView,
    ResumeListAPIView,
    ResumeDetailAPIView,
    ResumeDeleteAPIView,
)


urlpatterns = [

    path(
        "upload/",
        ResumeUploadAPIView.as_view(),
        name="resume_upload"
    ),

    path(
        "",
        ResumeListAPIView.as_view(),
        name="resume_list"
    ),

    path(
        "<int:pk>/",
        ResumeDetailAPIView.as_view(),
        name="resume_detail"
    ),

    path(
        "<int:pk>/delete/",
        ResumeDeleteAPIView.as_view(),
        name="resume_delete"
    ),

]