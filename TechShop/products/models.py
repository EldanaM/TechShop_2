from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    
    def __str__(self):
        return self.name

class Product(models.Model):
    STATUS_CHOICES = [
        ("active", "Active"),
        ("banned", "Banned"),
        ("out_of_stock", "Out of Stock"),
        ("draft", "Draft"),
    ]
    
    owner = models.ForeignKey(User, on_delete=models.CASCADE, 
                              related_name="products")
    category = models.ForeignKey(Category, on_delete=models.PROTECT,
                                 related_name="products")
    
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    
    price = models.DecimalField(max_digits=12, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, 
                              default="draft")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name