from rest_framework import serializers
from .models import Category, Product

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'description']

class ProductSerializer(serializers.ModelSerializer):
    owner_username = serializers.ReadOnlyField(source='owner.username')
    category_name = serializers.ReadOnlyField(source='category.name')
    
    class Meta:
        model = Product
        fields = [
            'id',
            'owner',
            'owner_username',
            'category',
            'category_name',
            'name',
            'description',
            'price',
            'status',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['owner', 'status', 'created_at', 'updated_at']
    
    def update(self, instance, validated_data):
        if 'status' in validated_data:
            validated_data.pop('status')
        return super().update(instance, validated_data)