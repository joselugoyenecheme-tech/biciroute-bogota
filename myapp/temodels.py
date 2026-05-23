from django.db import models
from django.contrib.auth.models import User


class Ruta(models.Model):

    usuario = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    destino = models.CharField(
        max_length=255
    )

    distancia = models.FloatField()

    fecha = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return f"{self.usuario.username} - {self.destino}"
