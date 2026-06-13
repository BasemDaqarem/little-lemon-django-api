from django.urls import include, path
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework.routers import DefaultRouter

from .views import BookingViewSet, MenuViewSet, index


router = DefaultRouter()
router.register("menu", MenuViewSet, basename="menu")
router.register("booking/tables", BookingViewSet, basename="booking")

app_name = "reastaurant"

urlpatterns = [
    path("", index, name="index"),
    path("api-token-auth/", obtain_auth_token, name="api-token-auth"),
    path("", include(router.urls)),
]
