from rest_framework import serializers
from .models import Category, Product, ProductVariant, CartItem, WishlistItem

# ---------- Category ----------
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'description']


# ---------- Product ----------
class ProductSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)

    class Meta:
        model = Product
        fields = ['id', 'name', 'description', 'category', 'created_at']


# ---------- Product Variant ----------
class ProductVariantSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)

    class Meta:
        model = ProductVariant
        fields = ['id', 'variant_name', 'price', 'stock', 'product']


# ---------- Cart Item ----------
class CartItemSerializer(serializers.ModelSerializer):
    variant_id = serializers.PrimaryKeyRelatedField(
        queryset=ProductVariant.objects.all(), source='variant', write_only=True
    )
    variant = ProductVariantSerializer(read_only=True)

    class Meta:
        model = CartItem
        fields = ['id', 'variant_id', 'variant', 'quantity', 'added_at']
        read_only_fields = ['id', 'added_at', 'user']


class WishlistItemSerializer(serializers.ModelSerializer):
    # Write-only field for creating wishlist items
    product_id = serializers.PrimaryKeyRelatedField(
        queryset=Product.objects.all(), source='product', write_only=True
    )
    # Read-only nested product details for GET
    product = ProductSerializer(read_only=True)

    class Meta:
        model = WishlistItem
        fields = ['id', 'product_id', 'product', 'added_at']
        read_only_fields = ['id', 'added_at']