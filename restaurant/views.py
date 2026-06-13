from django.views.generic import TemplateView
from rest_framework import filters, generics, permissions, viewsets

from .models import Booking, MenuItem
from .permissions import IsAdminOrReadOnly, IsBookingOwnerOrStaff
from .serializers import BookingSerializer, MenuItemSerializer


class HomeView(TemplateView):
    template_name = "restaurant/home.html"


class MenuItemListCreateView(generics.ListCreateAPIView):
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["title", "description"]
    ordering_fields = ["title", "price", "inventory"]


class MenuItemDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer
    permission_classes = [IsAdminOrReadOnly]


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

