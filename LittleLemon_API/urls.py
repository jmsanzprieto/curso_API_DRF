from django.urls import path, include
from rest_framework import routers
from . import views

router = routers.DefaultRouter()
router.register('orders', views.OrderViewSet)

urlpatterns = [
    # Endpoints para Menu Items
    path('menu-items/', views.MenuItemsView.as_view()),
    path('menu-items/<int:pk>', views.SingleMenuItemView.as_view()),

    # Endpoints para gestión de grupos de usuarios
    path('groups/manager/users/', views.managers_view),
    path('groups/manager/users/<int:pk>', views.single_manager_view),
    path('groups/delivery-crew/users/', views.delivery_crew_view),
    path('groups/delivery-crew/users/<int:pk>', views.single_delivery_crew_view),

    # Endpoints para el carrito
    path('cart/menu-items/', views.CartView.as_view()),
    path('cart/menu-items/delete/', views.CartDeleteView.as_view()),
    
    # Endpoints para los pedidos
    path('', include(router.urls)),
]