from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.http import HttpResponse
from django.views import View

from .models import Product
from .serializers import ProductSerializer
from .filters import ProductFilter

class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    filter_backends = [
        SearchFilter,
        OrderingFilter,
        DjangoFilterBackend,
    ]
    search_fields = ['name', 'description']
    filterset_class = ProductFilter
    ordering_fields = ['price', 'created_at', 'updated_at']
    ordering = ['-created_at']
    
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
    
    @action(detail=True, methods=['post'], url_path='unban')
    def unban_product(self, request, pk=None):
        product = self.get_object()
        if product.status != 'banned':
            return Response({
                'detail': 'Product is not banned'
            }, status=400)
        
        product.status = 'active'
        product.save()
        
        return Response({
            'id': product.id,
            'name': product.name,
            'status': product.status,
            'message': 'Product has been unbanned'
        }, status=200)
    def update(self, request, *args, **kwargs):

        if 'status' in request.data:
            request.data.pop('status')
        return super().update(request, *args, **kwargs)
    
    def partial_update(self, request, *args, **kwargs):
        
        if 'status' in request.data:
            request.data.pop('status')
        return super().partial_update(request, *args, **kwargs)