from rest_framework import viewsets
from .models import Invoice
from .serializers import InvoiceSerializer

class InvoiceViewSet(viewsets.ModelViewSet):
    """
    Provides CRUD functionality for Invoice records.
    """
    queryset = Invoice.objects.all()
    serializer_class = InvoiceSerializer
   