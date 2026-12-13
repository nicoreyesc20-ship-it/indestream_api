from django.db import models

class Cancion(models.Model):
    titulo = models.CharField(max_length=150)
    artista = models.CharField(max_length=100)
    genero = models.CharField(max_length=50)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    portada = models.ImageField(upload_to='portadas/', null=True, blank=True)

    def __str__(self):
        return f"{self.titulo} - {self.artista} (${self.precio})"

class Pedido(models.Model):
    cliente = models.CharField(max_length=100)
    cancion = models.ForeignKey(Cancion, on_delete=models.CASCADE, related_name='pedidos')
    cantidad = models.PositiveIntegerField(default=1)
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Pedido #{self.id} - {self.cliente}"