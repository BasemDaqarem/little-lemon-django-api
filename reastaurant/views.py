from django.shortcuts import render
from rest_framework import filters, permissions, viewsets

from .models import Booking, Menu
from .permissions import IsAdminOrReadOnly, IsBookingOwnerOrStaff
from .serializers import BookingSerializer, MenuSerializer


def index(request):
    return render(request, "index.html")


class MenuViewSet(viewsets.ModelViewSet):
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["title", "description"]
    ordering_fields = ["title", "price", "inventory"]


class BookingViewSet(viewsets.ModelViewSet):
    serializer_class = BookingSerializer
    permission_classes = [
        permissions.IsAuthenticated,
        IsBookingOwnerOrStaff,
    ]

    def get_queryset(self):
        queryset = Booking.objects.select_related("created_by")
        if self.request.user.is_staff:
            return queryset
        return queryset.filter(created_by=self.request.user)

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)
