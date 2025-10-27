from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import CategoryViewSet, ProductViewSet, ProductVariantViewSet, CartItemViewSet, WishlistItemViewSet

router = DefaultRouter()
router.register('categories', CategoryViewSet)
router.register('products', ProductViewSet)
router.register('variants', ProductVariantViewSet)
router.register('cart', CartItemViewSet, basename='cart')
router.register('wishlist', WishlistItemViewSet, basename='wishlist')

urlpatterns = [
    path('', include(router.urls)),
]
