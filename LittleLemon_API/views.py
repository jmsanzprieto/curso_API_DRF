from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.throttling import AnonRateThrottle, UserRateThrottle
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from .models import MenuItem, Cart, Order, OrderItem    
from .serializers import MenuItemSerializer, CartSerializer, CartItemSerializer, OrderSerializer, OrderItemSerializer
from django.contrib.auth.models import Group, User
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from .permissions import IsManager, IsDeliveryCrew, IsClient
from rest_framework import generics, status
from rest_framework.response import Response
from django.db import IntegrityError, transaction
from rest_framework import viewsets
import datetime
from datetime import datetime
from .throttles import FiveCallsPerMinuteThrottle, AnonFiveCallsPerMinuteThrottle
from rest_framework.filters import SearchFilter, OrderingFilter


# Vistas para los elementos del menú
# Este endpoint permite a gerentes, clientes y equipo de entrega listar y crear items
class MenuItemsView(generics.ListCreateAPIView):
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer
    filterset_fields = ['category', 'featured'] # Filtra por categoría y si es destacado
    search_fields = ['title', 'category__title'] # Permite buscar por título del menú o de la categoría
    ordering_fields = ['price', 'title'] # Permite ordenar por precio o título
    

    
    # Permisos
    def get_permissions(self):
        # Si la solicitud es un GET, permitimos a cualquiera autenticado
        if self.request.method == 'GET':
            return [IsAuthenticated()]
        # Si la solicitud es POST, solo permitimos a los gerentes
        return [IsManager()]

# Este endpoint permite a los gerentes actualizar o eliminar un item
class SingleMenuItemView(RetrieveUpdateDestroyAPIView):
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer
    lookup_field = 'pk'  # Por defecto es 'pk', pero es bueno ser explícito
    
    # Permisos
    def get_permissions(self):
        # Si la solicitud es un GET, permitimos a cualquiera autenticado
        if self.request.method == 'GET':
            return [IsAuthenticated()]
        # Si la solicitud es PUT, PATCH o DELETE, solo permitimos a los gerentes
        return [IsManager()]
    
# Endpoint para listar y asignar gerentes
@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated, IsManager])
def managers_view(request):
    managers_group = Group.objects.get(name='Manager')
    
    if request.method == 'GET':
        managers = managers_group.user_set.all()
        users_in_group = [user.username for user in managers]
        return Response({'managers': users_in_group})

    if request.method == 'POST':
        username = request.data.get('username')
        if username:
            try:
                user = User.objects.get(username=username)
                managers_group.user_set.add(user)
                return Response({'message': f'Usuario {username} agregado al grupo de gerentes.'}, status=status.HTTP_201_CREATED)
            except User.DoesNotExist:
                return Response({'error': 'Usuario no encontrado.'}, status=status.HTTP_404_NOT_FOUND)
        return Response({'error': 'Se requiere el nombre de usuario.'}, status=status.HTTP_400_BAD_REQUEST)

# Endpoint para eliminar un gerente
@api_view(['DELETE'])
@permission_classes([IsAuthenticated, IsManager])
def single_manager_view(request, pk):
    try:
        user = User.objects.get(pk=pk)
        managers_group = Group.objects.get(name='Manager')
        managers_group.user_set.remove(user)
        return Response({'message': f'Usuario {user.username} eliminado del grupo de gerentes.'}, status=status.HTTP_200_OK)
    except (User.DoesNotExist, Group.DoesNotExist):
        return Response({'error': 'Usuario o grupo no encontrado.'}, status=status.HTTP_404_NOT_FOUND)

# Endpoint para listar y asignar miembros del equipo de entrega
@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated, IsManager])
def delivery_crew_view(request):
    delivery_group = Group.objects.get(name='Delivery Crew')
    
    if request.method == 'GET':
        crew = delivery_group.user_set.all()
        users_in_group = [user.username for user in crew]
        return Response({'delivery_crew': users_in_group})

    if request.method == 'POST':
        username = request.data.get('username')
        if username:
            try:
                user = User.objects.get(username=username)
                delivery_group.user_set.add(user)
                return Response({'message': f'Usuario {username} agregado al equipo de entrega.'}, status=status.HTTP_201_CREATED)
            except User.DoesNotExist:
                return Response({'error': 'Usuario no encontrado.'}, status=status.HTTP_404_NOT_FOUND)
        return Response({'error': 'Se requiere el nombre de usuario.'}, status=status.HTTP_400_BAD_REQUEST)

# Endpoint para eliminar un miembro del equipo de entrega
@api_view(['DELETE'])
@permission_classes([IsAuthenticated, IsManager])
def single_delivery_crew_view(request, pk):
    try:
        user = User.objects.get(pk=pk)
        delivery_group = Group.objects.get(name='Delivery Crew')
        delivery_group.user_set.remove(user)
        return Response({'message': f'Usuario {user.username} eliminado del equipo de entrega.'}, status=status.HTTP_200_OK)
    except (User.DoesNotExist, Group.DoesNotExist):
        return Response({'error': 'Usuario o grupo no encontrado.'}, status=status.HTTP_404_NOT_FOUND)
    
class CartView(generics.ListCreateAPIView):
    serializer_class = CartItemSerializer
    permission_classes = [IsClient]
    
    def get_queryset(self):
        # Devuelve solo los artículos del carrito para el usuario autenticado
        return Cart.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        menu_item_id = self.request.data.get('menuitem_id')
        quantity = self.request.data.get('quantity', 1)

        try:
            menu_item = MenuItem.objects.get(id=menu_item_id)
            # Calcula el precio total del artículo
            unit_price = menu_item.price
            price = unit_price * quantity
            
            # Crea o actualiza el artículo en el carrito del usuario
            serializer.save(user=self.request.user, unit_price=unit_price, price=price)
            
        except MenuItem.DoesNotExist:
            return Response({'error': 'Artículo del menú no encontrado.'}, status=status.HTTP_404_NOT_FOUND)
        except IntegrityError:
            # Si el artículo ya está en el carrito, actualizamos la cantidad
            cart_item = Cart.objects.get(user=self.request.user, menuitem_id=menu_item_id)
            cart_item.quantity += int(quantity)
            cart_item.price = cart_item.quantity * cart_item.unit_price
            cart_item.save()
            return Response({'message': 'Cantidad del artículo actualizada en el carrito.'}, status=status.HTTP_200_OK)

class CartDeleteView(generics.DestroyAPIView):
    permission_classes = [IsClient]
    
    def get_queryset(self):
        # Solo permite al usuario eliminar sus propios artículos del carrito
        return Cart.objects.filter(user=self.request.user)
    
    def destroy(self, request, *args, **kwargs):
        # Elimina todos los artículos del carrito del usuario
        queryset = self.get_queryset()
        if queryset.exists():
            queryset.delete()
            return Response({'message': 'Carrito vaciado exitosamente.'}, status=status.HTTP_204_NO_CONTENT)
        return Response({'message': 'El carrito ya está vacío.'}, status=status.HTTP_404_NOT_FOUND)
    
class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    filterset_fields = ['status', 'delivery_crew'] # Filtra por estado y equipo de entrega
    search_fields = ['user__username', 'delivery_crew__username'] # Permite buscar por nombre de usuario
    ordering_fields = ['total', 'date'] # Permite ordenar por precio total o fecha

    
    def get_queryset(self):
        user = self.request.user
        # Lógica de permisos para la vista de pedidos
        if user.groups.filter(name='Manager').exists():
            # Los gerentes pueden ver todos los pedidos
            return Order.objects.all()
        elif user.groups.filter(name='Delivery Crew').exists():
            # El equipo de entrega solo puede ver sus pedidos asignados
            return Order.objects.filter(delivery_crew=user)
        # Los clientes solo pueden ver sus propios pedidos
        return Order.objects.filter(user=user)

    def get_permissions(self):
        # Lógica de permisos por acción
        if self.action in ['list', 'retrieve', 'create']:
            return [IsAuthenticated()]
        elif self.action in ['update', 'partial_update', 'destroy']:
            return [IsManager()]
        return []
    
    @transaction.atomic
    def create(self, request, *args, **kwargs):
        # Lógica para crear un pedido desde el carrito
        user_cart_items = Cart.objects.filter(user=self.request.user)
        if not user_cart_items.exists():
            return Response({'error': 'El carrito está vacío.'}, status=status.HTTP_400_BAD_REQUEST)

        # Crea el nuevo pedido
        order = Order.objects.create(user=self.request.user, total=0, date=datetime.now())
        total_price = 0
        for cart_item in user_cart_items:
            # Mueve los artículos del carrito a la tabla de artículos de pedido
            OrderItem.objects.create(
                order=order,
                menuitem=cart_item.menuitem,
                quantity=cart_item.quantity,
                unit_price=cart_item.unit_price,
                price=cart_item.price
            )
            total_price += cart_item.price
        
        order.total = total_price
        order.save()
        
        # Vacía el carrito del usuario
        user_cart_items.delete()
        
        serializer = self.get_serializer(order)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    def update(self, request, *args, **kwargs):
        # Lógica para que el equipo de entrega actualice solo el estado
        user = self.request.user
        if user.groups.filter(name='Delivery Crew').exists():
            order = self.get_object()
            status_value = request.data.get('status')
            if status_value is not None:
                order.status = status_value
                order.save()
                return Response({'message': 'Estado del pedido actualizado.'}, status=status.HTTP_200_OK)
            return Response({'error': 'Solo se puede actualizar el estado.'}, status=status.HTTP_400_BAD_REQUEST)
        return super().update(request, *args, **kwargs)