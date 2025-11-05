# --- Med TAHIRI ---
import logging
from rest_framework import viewsets, permissions, status, filters
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from .models import Product, Categorie
from django_filters.rest_framework import DjangoFilterBackend
from .serializers import ProductSerializer, CategorieSerializer

logger = logging.getLogger(__name__)

# --- Pagination ---
class ProductPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'  
    max_page_size = 100 

class CategoriePagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 100


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.order_by("-id")
    serializer_class = ProductSerializer
    permission_classes = [permissions.AllowAny]
    pagination_class = ProductPagination 
    
    # --- Ajout des filtres ---
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['price', 'name']  
    search_fields = ['name']              
    ordering_fields = ['id', 'price', 'createdAt']  

    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        product = serializer.save()

        logger.info('A product is added: id=%s name=%s', product.id, product.name)

        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)


# --- Categorie ViewSet ---
class CategorieViewSet(viewsets.ModelViewSet):
    queryset = Categorie.objects.order_by("-id")
    serializer_class = CategorieSerializer
    permission_classes = [permissions.AllowAny]
    pagination_class = CategoriePagination

    # --- Ajout des filtres ---
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['name']     
    search_fields = ['name', 'description']  
    ordering_fields = ['id', 'createdAt']    


    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        categorie = serializer.save()

        logger.info('A category is added: id=%s name=%s', categorie.id, categorie.name)

        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)
