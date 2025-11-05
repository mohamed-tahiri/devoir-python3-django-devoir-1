# --- Med TAHIRI ---
from django.contrib import admin
from .models import Product, Categorie

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "price", "createdAt")
    
@admin.register(Categorie)
class CategorieAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "description", "createdAt")
