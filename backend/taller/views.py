from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Cliente, Moto, Repuesto
from .serializers import ClienteSerializer, MotoSerializer, RepuestoSerializer


class ClienteViewSet(viewsets.ModelViewSet):
    """Expone GET, POST, PUT, PATCH y DELETE para Cliente."""
    queryset = Cliente.objects.all().order_by("id")
    serializer_class = ClienteSerializer
    permission_classes = [IsAuthenticated]


class MotoViewSet(viewsets.ModelViewSet):
    """Expone GET, POST, PUT, PATCH y DELETE para Moto."""
    queryset = Moto.objects.select_related("cliente").all().order_by("id")
    serializer_class = MotoSerializer
    permission_classes = [IsAuthenticated]


class RepuestoViewSet(viewsets.ModelViewSet):
    """Expone GET, POST, PUT, PATCH y DELETE para Repuesto."""
    queryset = Repuesto.objects.select_related("moto").all().order_by("id")
    serializer_class = RepuestoSerializer
    permission_classes = [IsAuthenticated]