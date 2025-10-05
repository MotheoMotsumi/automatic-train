from django.db import models
from customer.models import Customer
from product.models import Product

class Order(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.PROTECT) # Link to the customer who made the purchase
    order_date = models.DateTimeField(auto_now_add=True)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    is_completed = models.BooleanField(default=False)

    def __str__(self):
        return f"Order #{self.id} for {self.customer}"

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.PROTECT) # Link to the product sold
    quantity = models.IntegerField(default=1)
    price_at_sale = models.DecimalField(max_digits=10, decimal_places=2) # Price at time of sale

    def subtotal(self):
        return self.quantity * self.price_at_sale

    def __str__(self):
        return f"{self.quantity} x {self.product.name}"