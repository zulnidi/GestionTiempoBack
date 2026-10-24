from django.db import models

from usuario.models import Usuario


class Configuracion(models.Model):
    """
    Modelo que almacena las configuraciones personalizadas de cada usuario.
    Incluye preferencias de interfaz, idioma y notificaciones.
    """
    id_config = models.AutoField(primary_key=True)
    id_usuario = models.OneToOneField(
        Usuario,
        on_delete=models.CASCADE,
        related_name='configuracion',
        unique=True
    )
    modo_oscuro = models.BooleanField(default=False)
    idioma = models.CharField(max_length=50, default='es')
    notificaciones = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'TB_Configuracion'
        verbose_name = 'Configuración'
        verbose_name_plural = 'Configuraciones'
        ordering = ['-fecha_creacion']

    def __str__(self):
        return f"Configuración de {self.id_usuario.nombre}"
