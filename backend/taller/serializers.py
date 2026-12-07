from rest_framework import serializers
from .models import Cliente, Moto, Repuesto


class ClienteSerializer(serializers.ModelSerializer):
    """Serializa y valida los registros de clientes del taller."""

    class Meta:
        model = Cliente
        fields = "__all__"


class MotoSerializer(serializers.ModelSerializer):
    """Serializa y valida las motocicletas vinculadas a un cliente."""

    class Meta:
        model = Moto
        fields = "__all__"


class RepuestoSerializer(serializers.ModelSerializer):
    """Serializa repuestos e insumos, permitiendo moto opcional para ventas de mesón."""

    class Meta:
        model = Repuesto
        fields = "__all__"