
from rest_framework.routers import DefaultRouter

from .views import JobViewSet, SkillViewSet


router = DefaultRouter()

router.register(
    "jobs",
    JobViewSet,
    basename="jobs"
)

router.register(
    "skills",
    SkillViewSet,
    basename="skills"
)

urlpatterns = router.urls
