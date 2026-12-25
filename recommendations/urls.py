from django.urls import path

from .views import (
    JobRecommendationAPIView,
    RecommendationHistoryListAPIView,
    RecommendationHistoryDetailAPIView,
    RecommendationHistoryDeleteAPIView
)


urlpatterns = [

    path(
        "jobs/",
        JobRecommendationAPIView.as_view(),
        name="job-recommendations"
    ),

    path(
        "history/",
        RecommendationHistoryListAPIView.as_view(),
        name="recommendation-history"
    ),

    path(
        "history/<int:pk>/",
        RecommendationHistoryDetailAPIView.as_view(),
        name="recommendation-history-detail"
    ),

    path(
        "history/<int:pk>/delete/",
        RecommendationHistoryDeleteAPIView.as_view(),
        name="recommendation-history-delete"
    ),

]
