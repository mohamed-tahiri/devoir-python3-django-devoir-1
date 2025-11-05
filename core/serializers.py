# --- Med TAHIRI ---
from rest_framework import serializers
from .models import Product, Categorie

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ["id", "name", "price", "createdAt"]
        read_only_fields = ["id", "createdAt"]
        
class CategorieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categorie
        fields = ["id", "name", "description", "createdAt"]
        read_only_fields = ["id", "createdAt"]