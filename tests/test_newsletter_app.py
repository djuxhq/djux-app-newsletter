import pytest
from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework.test import APIClient

from newsletter.models import NewsletterSubscriber


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def user():
    User = get_user_model()
    return User.objects.create_user(username="ada", email="ada@example.com", password="password123")


@pytest.mark.django_db
def test_authenticated_user_can_create_and_list_newsletter(api_client, user):
    api_client.force_authenticate(user=user)

    response = api_client.post(
        reverse("newsletter-list"),
        {
            "name": "Launch item",
            "slug": "launch-item",
            "description": "Created by smoke test",
            "metadata": {"source": "pytest"},
        },
        format="json",
    )

    assert response.status_code == 201
    assert response.data["owner_id"] == user.id
    assert NewsletterSubscriber.objects.get(slug="launch-item").metadata["source"] == "pytest"

    listing = api_client.get(reverse("newsletter-list"))
    assert listing.status_code == 200
    assert listing.data[0]["slug"] == "launch-item"


@pytest.mark.django_db
def test_public_user_can_read_newsletter_detail(api_client, user):
    NewsletterSubscriber.objects.create(owner=user, name="Public item", slug="public-item")

    response = api_client.get(reverse("newsletter-detail", kwargs={"slug": "public-item"}))

    assert response.status_code == 200
    assert response.data["name"] == "Public item"


@pytest.mark.django_db
def test_status_filter_limits_newsletter_results(api_client):
    NewsletterSubscriber.objects.create(name="Active", slug="active")
    NewsletterSubscriber.objects.create(name="Archived", slug="archived", status=NewsletterSubscriber.STATUS_ARCHIVED)

    response = api_client.get(reverse("newsletter-list"), {"status": NewsletterSubscriber.STATUS_ARCHIVED})

    assert response.status_code == 200
    assert [item["slug"] for item in response.data] == ["archived"]
