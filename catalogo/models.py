from uuid import uuid4
from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Categoria(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField()

    def __str__(self):
        return self.nombre

class Juego(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    cantidad_jugadores = models.PositiveIntegerField()
    edad_minima = models.PositiveIntegerField()
    disponible = models.BooleanField(default=True)
    stock = models.PositiveIntegerField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    imagen = models.ImageField(upload_to='juegos/')

    def __str__(self):
        return self.nombre

class Pedido(models.Model):
    codigo = models.CharField(max_length=20, unique=True, blank=True)
    juego = models.ForeignKey(Juego, on_delete=models.CASCADE)
    nombre_cliente = models.CharField(max_length=100)
    email_cliente = models.EmailField()
    telefono_cliente = models.CharField(max_length=20)
    cantidad = models.PositiveIntegerField()
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    fecha_pedido = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Pedido {self.codigo} - {self.nombre_cliente}"

    usuario = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    


    def total(self):
        if self.cantidad is None:
            return None
        base = self.precio_unitario
        if base is None and self.juego_id:
            base = self.juego.precio
        if base is None:
            return None
        return base * self.cantidad


    def save(self, *args, **kwargs):
        if self.precio_unitario is None and self.juego_id:
            self.precio_unitario = self.juego.precio
        if not self.codigo:
            self.codigo = f"PED-{uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)
