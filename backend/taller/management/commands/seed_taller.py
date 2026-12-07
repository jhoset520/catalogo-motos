from django.core.management.base import BaseCommand
from taller.models import Cliente, Moto, Repuesto


class Command(BaseCommand):
    """Puebla clientes, motos y repuestos iniciales para probar la API."""
    help = "Carga datos semilla en Cliente, Moto y Repuesto"

    def handle(self, *args, **kwargs):
        cliente_1, _ = Cliente.objects.get_or_create(
            rut="18.765.432-1",
            defaults={
                "nombre": "Javier Morales",
                "telefono": "+56981112233",
                "email": "javier.morales@correo.cl",
            },
        )
        cliente_2, _ = Cliente.objects.get_or_create(
            rut="19.876.543-9",
            defaults={
                "nombre": "Camila Soto",
                "telefono": "+56984445566",
                "email": "camila.soto@correo.cl",
            },
        )

        moto_1, _ = Moto.objects.get_or_create(
            patente="JKLW88",
            defaults={
                "cliente": cliente_1,
                "marca": "Keeway",
                "modelo": "RKS 150 Sport",
                "anio": 2023,
                "cilindrada": 150,
            },
        )
        moto_2, _ = Moto.objects.get_or_create(
            patente="MNOP45",
            defaults={
                "cliente": cliente_2,
                "marca": "Yamaha",
                "modelo": "MT-03",
                "anio": 2024,
                "cilindrada": 321,
            },
        )

        Repuesto.objects.get_or_create(
            moto=moto_1,
            codigo_parte="CAD-520-RKS",
            defaults={
                "nombre": "Cadena transmisión 520",
                "precio": 26990,
                "stock": 5,
            },
        )
        Repuesto.objects.get_or_create(
            moto=moto_2,
            codigo_parte="ACE-10W40-MT",
            defaults={
                "nombre": "Aceite sintético 10W-40",
                "precio": 34990,
                "stock": 8,
            },
        )

        self.stdout.write(self.style.SUCCESS("Semillas del catálogo de motos cargadas."))