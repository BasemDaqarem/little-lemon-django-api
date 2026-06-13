from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    BookingViewSet,
    HomeView,
    MenuItemDetailView,
    MenuItemListCreateView,
)


router = DefaultRouter()
router.register("booking/tables", BookingViewSet, basename="booking")

app_name = "restaurant"

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("menu/", MenuItemListCreateView.as_view(), name="menu-list"),
    path("menu/<int:pk>/", MenuItemDetailView.as_view(), name="menu-detail"),
    path("", include(router.urls)),
]

