from django.db import models


class Personalidad(models.Model):
    """
    Modelo que representa los tipos de personalidad de la IA.
    Cada usuario tendrá asignada una personalidad que define su interacción.
    """
    id_personalidad = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=50, unique=True, null=False)
    descripcion = models.TextField(null=False)
    activo = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'TB_Personalidad'
        verbose_name = 'Personalidad'
        verbose_name_plural = 'Personalidades'
        ordering = ['-fecha_creacion']

    def __str__(self):
        return self.nombre
