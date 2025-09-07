from rest_framework import permissions
from django.contrib.auth.models import Group

class IsManager(permissions.BasePermission):
    def has_permission(self, request, view):
        # Revisa si el usuario pertenece al grupo 'Manager'
        return request.user.groups.filter(name='Manager').exists()

class IsDeliveryCrew(permissions.BasePermission):
    def has_permission(self, request, view):
        # Revisa si el usuario pertenece al grupo 'Delivery Crew'
        return request.user.groups.filter(name='Delivery Crew').exists()

class IsClient(permissions.BasePermission):
    def has_permission(self, request, view):
        # Un usuario es considerado 'Cliente' si no pertenece a 'Manager' ni a 'Delivery Crew'
        is_manager = request.user.groups.filter(name='Manager').exists()
        is_delivery = request.user.groups.filter(name='Delivery Crew').exists()
        return not is_manager and not is_delivery