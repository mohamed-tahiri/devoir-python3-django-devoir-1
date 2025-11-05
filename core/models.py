# --- Med TAHIRI ---
from django.db import models

class Product(models.Model):
    name = models.CharField(unique=True, max_length=120)
    price = models.IntegerField(default=0) 
    createdAt = models.DateTimeField(auto_now_add=True) 
    
    def __str__(self):
        return self.name
    
class Categorie(models.Model):
    name = models.CharField(unique=True, max_length=50)
    description = models.CharField(max_length=250) 
    createdAt = models.DateTimeField(auto_now_add=True) 
    
    def __str__(self):
        return self.name