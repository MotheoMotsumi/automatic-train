from rest_framework import serializers
from .models import Order, OrderItem

class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ['product', 'quantity', 'price_at_sale', 'subtotal']
        read_only_fields = ['subtotal'] # Calculated field

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True) # Nested items
    
    class Meta:
        model = Order
        fields = ['id', 'customer', 'order_date', 'total_amount', 'is_completed', 'items']
        read_only_fields = ['total_amount'] # Calculated in the business logic