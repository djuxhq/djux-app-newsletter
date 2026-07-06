from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import NewsletterSubscriberViewSet


router = DefaultRouter()
router.register("newsletter", NewsletterSubscriberViewSet, basename="newsletter")

urlpatterns = [
    path("", include(router.urls)),
]
