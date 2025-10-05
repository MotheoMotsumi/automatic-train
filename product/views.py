from rest_framework import viewsets
from .models import Product
from .serializers import ProductSerializer

class ProductViewSet(viewsets.ModelViewSet):
    """
    Provides CRUD functionality for Product records.
    """
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    # Add permission classes here (e.g., IsAdminUser)