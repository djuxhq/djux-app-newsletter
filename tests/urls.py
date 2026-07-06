from django.urls import include, path


urlpatterns = [
    path("api/newsletter/", include("newsletter.urls")),
]
