from django.contrib import admin

from .models import Booking, MenuItem


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ("title", "price", "inventory", "featured")
    list_filter = ("featured",)
    search_fields = ("title", "description")


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        "first_name",
        "last_name",
        "booking_date",
        "booking_time",
        "no_of_guests",
        "created_by",
    )
    list_filter = ("booking_date",)
    search_fields = ("first_name", "last_name", "email", "phone")

