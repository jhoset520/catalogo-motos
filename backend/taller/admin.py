from django.contrib import admin
from .models import Cliente, Moto, Repuesto


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    """Configura la vista administrativa de clientes."""
    list_display = ("id", "nombre", "rut", "telefono", "email")
    search_fields = ("nombre", "rut")


@admin.register(Moto)
class MotoAdmin(admin.ModelAdmin):
    """Configura la vista administrativa de motocicletas."""
    list_display = ("id", "marca", "modelo", "anio", "cilindrada", "patente", "cliente")
    search_fields = ("marca", "modelo", "patente")


@admin.register(Repuesto)
class RepuestoAdmin(admin.ModelAdmin):
    """Configura la vista administrativa de repuestos."""
    list_display = ("id", "nombre", "codigo_parte", "precio", "stock", "moto")
    search_fields = ("nombre", "codigo_parte")