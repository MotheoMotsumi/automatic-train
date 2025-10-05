from rest_framework import viewsets
from .models import Order
from .serializers import OrderSerializer

class OrderViewSet(viewsets.ModelViewSet):
    """
    Provides CRUD functionality for Sales Order records.
    """
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
   