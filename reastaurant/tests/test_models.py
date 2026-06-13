from datetime import date, time, timedelta

from django.contrib.auth import get_user_model
from django.test import TestCase

from reastaurant.models import Booking, Menu


User = get_user_model()


class MenuModelTests(TestCase):
    def test_menu_string_representation(self):
        menu = Menu.objects.create(
            title="Greek Salad",
            price="12.50",
            inventory=20,
        )

        self.assertEqual(str(menu), "Greek Salad")


class BookingModelTests(TestCase):
    def test_booking_string_representation(self):
        user = User.objects.create_user(
            username="maya",
            password="StrongPass123!",
        )
        booking = Booking.objects.create(
            created_by=user,
            first_name="Maya",
            last_name="Patel",
            email="maya@example.com",
            phone="+1 312 555 0107",
            booking_date=date.today() + timedelta(days=2),
            booking_time=time(19, 0),
            no_of_guests=4,
        )

        self.assertIn("Maya Patel", str(booking))
