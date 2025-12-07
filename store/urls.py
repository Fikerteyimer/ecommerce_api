from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProductViewSet, CartItemViewSet, RegisterView, LoginView

router = DefaultRouter()
router.register('products', ProductViewSet)
router.register('cart', CartItemViewSet, basename='cart')

urlpatterns = [
    path('', include(router.urls)),
    path('auth/register/', RegisterView.as_view()),
    path('auth/login/', LoginView.as_view()),
]
