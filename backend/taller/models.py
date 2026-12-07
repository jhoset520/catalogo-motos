from django.db import models


class Cliente(models.Model):
    """Almacena los datos del cliente asociado a motocicletas o atenciones del taller."""
    nombre = models.CharField(max_length=120)
    rut = models.CharField(max_length=15, unique=True)
    telefono = models.CharField(max_length=20)
    email = models.EmailField(blank=True)

    def __str__(self):
        return f"{self.nombre} ({self.rut})"


class Moto(models.Model):
    """Representa cada motocicleta registrada y vinculada a un cliente."""
    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.CASCADE,
        related_name="motos",
    )
    marca = models.CharField(max_length=80)
    modelo = models.CharField(max_length=80)
    anio = models.PositiveIntegerField()
    cilindrada = models.PositiveIntegerField()
    patente = models.CharField(max_length=12, unique=True)

    def __str__(self):
        return f"{self.marca} {self.modelo} [{self.patente}]"


class Repuesto(models.Model):
    """Representa repuestos o insumos del taller, con moto y cliente opcionales para mesón."""
    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.SET_NULL,
        related_name="repuestos",
        null=True,
        blank=True,
    )
    moto = models.ForeignKey(
        Moto,
        on_delete=models.SET_NULL,
        related_name="repuestos",
        null=True,
        blank=True,
    )
    nombre = models.CharField(max_length=120)
    codigo_parte = models.CharField(max_length=50)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=1)

    def __str__(self):
        if self.moto:
            return f"{self.nombre} - {self.moto.patente}"
        if self.cliente:
            return f"{self.nombre} - {self.cliente.nombre}"
        return f"{self.nombre} (Mesón)"