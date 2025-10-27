from rest_framework import serializers
from .models import Order, OrderItem
from products.serializers import ProductVariantSerializer


class OrderItemSerializer(serializers.ModelSerializer):
    variant = ProductVariantSerializer(read_only=True)

    class Meta:
        model = OrderItem
        fields = ['id', 'variant', 'quantity', 'price']


class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = '__all__'
        read_only_fields = ['id', 'user', 'razorpay_order_id', 'created_at']

    def update(self, instance, validated_data):
        instance.status = validated_data.get('status', instance.status)
        instance.razorpay_payment_id = validated_data.get('razorpay_payment_id', instance.razorpay_payment_id)
        instance.save()
        return instance

