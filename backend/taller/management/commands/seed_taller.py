import os
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from taller.models import Cliente, Moto, Repuesto


class Command(BaseCommand):
    """Puebla clientes, motos, repuestos y un usuario administrador inicial."""
    help = "Carga datos semilla en Cliente, Moto, Repuesto y crea superusuario si no existe"

    def handle(self, *args, **kwargs):
        User = get_user_model()
        admin_user = os.environ.get("DJANGO_SUPERUSER_USERNAME", "admin")
        admin_email = os.environ.get("DJANGO_SUPERUSER_EMAIL", "admin@taller.cl")
        admin_pass = os.environ.get("DJANGO_SUPERUSER_PASSWORD")

        if admin_pass and not User.objects.filter(username=admin_user).exists():
            User.objects.create_superuser(
                username=admin_user,
                email=admin_email,
                password=admin_pass,
            )
            self.stdout.write(self.style.SUCCESS(f"Superusuario '{admin_user}' creado."))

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