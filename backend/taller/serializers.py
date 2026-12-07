from rest_framework import serializers
from .models import Cliente, Moto, Repuesto


class ClienteSerializer(serializers.ModelSerializer):
    """Serializa y valida datos de Cliente."""
    class Meta:
        model = Cliente
        fields = "__all__"


class MotoSerializer(serializers.ModelSerializer):
    """Serializa Moto e incluye el nombre del cliente para lectura."""
    cliente_nombre = serializers.ReadOnlyField(source="cliente.nombre")

    class Meta:
        model = Moto
        fields = [
            "id",
            "cliente",
            "cliente_nombre",
            "marca",
            "modelo",
            "anio",
            "cilindrada",
            "patente",
        ]


class RepuestoSerializer(serializers.ModelSerializer):
    """Serializa Repuesto e incluye la patente de la moto para lectura."""
    moto_patente = serializers.ReadOnlyField(source="moto.patente")

    class Meta:
        model = Repuesto
        fields = [
            "id",
            "moto",
            "moto_patente",
            "nombre",
            "codigo_parte",
            "precio",
            "stock",
        ]
        