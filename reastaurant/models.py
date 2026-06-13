from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models


class Menu(models.Model):
    title = models.CharField(max_length=100, unique=True)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    inventory = models.PositiveIntegerField(default=0)
    description = models.TextField(blank=True)
    featured = models.BooleanField(default=False)

    class Meta:
        ordering = ["title"]

    def __str__(self):
        return self.title


class Booking(models.Model):
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="bookings",
    )
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField()
    phone = models.CharField(max_length=25)
    booking_date = models.DateField()
    booking_time = models.TimeField()
    no_of_guests = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1)]
    )
    special_requests = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["booking_date", "booking_time"]
        indexes = [
            models.Index(
                fields=["booking_date", "booking_time"],
                name="booking_date_time_idx",
            ),
        ]

    def __str__(self):
        return (
            f"{self.first_name} {self.last_name} - "
            f"{self.booking_date} {self.booking_time}"
        )
