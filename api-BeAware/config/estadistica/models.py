from django.db import models

from usuario.models import Usuario


class Estadistica(models.Model):
    """
    Modelo que registra el uso diario de cada usuario.
    Controla si el usuario ha excedido su límite diario.
    """
    ESTADO_CHOICES = [
        ('DENTRO_DEL_LIMITE', 'Dentro del Límite'),
        ('EXCEDIDO', 'Excedido'),
    ]

    id_estadistica = models.AutoField(primary_key=True)
    id_usuario = models.ForeignKey(
        Usuario,
        on_delete=models.CASCADE,
        related_name='estadisticas'
    )
    fecha = models.DateField(null=False)
    tiempo_uso = models.IntegerField(null=False)  # En minutos
    estado = models.CharField(
        max_length=20,
        choices=ESTADO_CHOICES,
        null=False
    )
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'TB_Estadistica'
        verbose_name = 'Estadística'
        verbose_name_plural = 'Estadísticas'
        ordering = ['-fecha']
        unique_together = ('id_usuario', 'fecha')  # Un registro por usuario por día

    def __str__(self):
        return f"{self.id_usuario.nombre} - {self.fecha} ({self.get_estado_display()})"
