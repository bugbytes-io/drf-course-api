from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class User(AbstractUser):
    pass

class Product(models.Model):
    description = models.TextField(max_length=512)
    image = models.ImageField()
    name = models.CharField(max_length=32, blank=False, null=True)
    price = models.DecimalField()
    stock = models.PositiveIntegerField()

class Order(models.Model):
    order_id = models.UUIDField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField()
    # status = models.CharField(choices=)

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()