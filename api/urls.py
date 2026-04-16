from django.urls import include, path
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token

from .views import (
    CartViewSet,
    CategoryViewSet,
    CustomObtainAuthToken,
    OrderViewSet,
    ProductViewSet,
    RegisterView,
    ReviewViewSet,
    UserProfileView,
    VendorViewSet,
)

router = DefaultRouter()
router.register(r'carts', CartViewSet)
router.register(r'categories', CategoryViewSet)
router.register(r'vendors', VendorViewSet)
router.register(r'products', ProductViewSet)
router.register(r'orders', OrderViewSet)
router.register(r'reviews', ReviewViewSet)

urlpatterns = [
    path('auth/register/', RegisterView.as_view(), name='api_register'),
    path('auth/login/', CustomObtainAuthToken.as_view(), name='api_token_auth'),
    path('auth/profile/', UserProfileView.as_view(), name='api_profile'),
    path('', include(router.urls)),
]