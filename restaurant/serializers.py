from datetime import time

from django.utils import timezone
from rest_framework import serializers

from .models import Booking, MenuItem


class MenuItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = MenuItem
        fields = [
            "id",
            "title",
            "price",
            "inventory",
            "description",
            "featured",
        ]


class BookingSerializer(serializers.ModelSerializer):
    created_by = serializers.ReadOnlyField(source="created_by.username")

    class Meta:
        model = Booking
        fields = [
            "id",
            "created_by",
            "first_name",
            "last_name",
            "email",
            "phone",
            "booking_date",
            "booking_time",
            "no_of_guests",
            "special_requests",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["created_at", "updated_at"]

    def validate_booking_date(self, value):
        if value < timezone.localdate():
            raise serializers.ValidationError("Booking date cannot be in the past.")
        return value

    def validate_booking_time(self, value):
        if not time(11, 0) <= value <= time(22, 0):
            raise serializers.ValidationError(
                "Booking time must be between 11:00 and 22:00."
            )
        return value

    def validate_no_of_guests(self, value):
        if value > 12:
            raise serializers.ValidationError(
                "Online bookings are limited to 12 guests."
            )
        return value

