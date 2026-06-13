from datetime import date, timedelta

from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase

from reastaurant.models import Booking, Menu


User = get_user_model()


class IndexViewTests(APITestCase):
    def test_django_serves_index_template(self):
        response = self.client.get(reverse("reastaurant:index"))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTemplateUsed(response, "index.html")
        self.assertContains(response, "Little Lemon API")


class MenuViewSetTests(APITestCase):
    def setUp(self):
        self.admin = User.objects.create_superuser(
            username="admin",
            email="admin@example.com",
            password="AdminPass123!",
        )
        self.menu = Menu.objects.create(
            title="Greek Salad",
            price="12.50",
            inventory=20,
            description="Crisp vegetables, feta, and olives.",
        )

    def test_anyone_can_list_and_retrieve_menu_items(self):
        list_response = self.client.get(reverse("reastaurant:menu-list"))
        detail_response = self.client.get(
            reverse("reastaurant:menu-detail", args=[self.menu.pk])
        )

        self.assertEqual(list_response.status_code, status.HTTP_200_OK)
        self.assertEqual(detail_response.status_code, status.HTTP_200_OK)
        self.assertEqual(detail_response.data["title"], "Greek Salad")

    def test_only_admin_can_create_update_and_delete_menu_items(self):
        payload = {
            "title": "Lemon Dessert",
            "price": "8.00",
            "inventory": 10,
            "description": "House lemon cake.",
            "featured": True,
        }
        anonymous_response = self.client.post(
            reverse("reastaurant:menu-list"),
            payload,
            format="json",
        )
        self.client.force_authenticate(self.admin)
        create_response = self.client.post(
            reverse("reastaurant:menu-list"),
            payload,
            format="json",
        )
        detail_url = reverse(
            "reastaurant:menu-detail",
            args=[create_response.data["id"]],
        )
        update_response = self.client.patch(
            detail_url,
            {"inventory": 6},
            format="json",
        )
        delete_response = self.client.delete(detail_url)

        self.assertEqual(
            anonymous_response.status_code,
            status.HTTP_401_UNAUTHORIZED,
        )
        self.assertEqual(create_response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(update_response.status_code, status.HTTP_200_OK)
        self.assertEqual(delete_response.status_code, status.HTTP_204_NO_CONTENT)


class BookingViewSetTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="maya",
            email="maya@example.com",
            password="StrongPass123!",
        )
        self.other_user = User.objects.create_user(
            username="other",
            email="other@example.com",
            password="StrongPass123!",
        )
        self.token = Token.objects.create(user=self.user)
        self.url = reverse("reastaurant:booking-list")
        self.payload = {
            "first_name": "Maya",
            "last_name": "Patel",
            "email": "maya@example.com",
            "phone": "+1 312 555 0107",
            "booking_date": str(date.today() + timedelta(days=2)),
            "booking_time": "19:00:00",
            "no_of_guests": 4,
            "special_requests": "Window table if available.",
        }

    def test_booking_api_requires_token_authentication(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_authenticated_user_can_create_update_and_delete_own_booking(self):
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {self.token.key}")
        create_response = self.client.post(self.url, self.payload, format="json")
        detail_url = reverse(
            "reastaurant:booking-detail",
            args=[create_response.data["id"]],
        )
        update_response = self.client.patch(
            detail_url,
            {"no_of_guests": 5},
            format="json",
        )
        delete_response = self.client.delete(detail_url)

        self.assertEqual(create_response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(create_response.data["created_by"], "maya")
        self.assertEqual(update_response.data["no_of_guests"], 5)
        self.assertEqual(delete_response.status_code, status.HTTP_204_NO_CONTENT)

    def test_user_cannot_see_another_users_booking(self):
        Booking.objects.create(created_by=self.other_user, **self.payload)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {self.token.key}")

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 0)

    def test_booking_validation_returns_meaningful_errors(self):
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {self.token.key}")
        invalid_payload = {
            **self.payload,
            "booking_date": str(date.today() - timedelta(days=1)),
            "booking_time": "08:00:00",
            "no_of_guests": 13,
        }

        response = self.client.post(self.url, invalid_payload, format="json")

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("booking_date", response.data)
        self.assertIn("booking_time", response.data)
        self.assertIn("no_of_guests", response.data)


class AuthenticationViewTests(APITestCase):
    def test_user_registration_and_both_token_routes(self):
        registration_response = self.client.post(
            "/auth/users/",
            {
                "username": "newuser",
                "email": "newuser@example.com",
                "password": "StrongPass123!",
                "re_password": "StrongPass123!",
            },
            format="json",
        )
        djoser_response = self.client.post(
            "/auth/token/login/",
            {
                "username": "newuser",
                "password": "StrongPass123!",
            },
            format="json",
        )
        token_response = self.client.post(
            reverse("reastaurant:api-token-auth"),
            {
                "username": "newuser",
                "password": "StrongPass123!",
            },
            format="json",
        )

        self.assertEqual(
            registration_response.status_code,
            status.HTTP_201_CREATED,
        )
        self.assertEqual(djoser_response.status_code, status.HTTP_200_OK)
        self.assertIn("auth_token", djoser_response.data)
        self.assertEqual(token_response.status_code, status.HTTP_200_OK)
        self.assertIn("token", token_response.data)

