from django.contrib.auth.hashers import make_password
from django.db import models

from personalidad.models import Personalidad


class Usuario(models.Model):
    """
    Modelo que representa a los usuarios del sistema.
    Cada usuario tiene asignada una personalidad de IA.
    """
    id_usuario = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100, null=False)
    correo = models.EmailField(max_length=150, unique=True, null=False)
    contrasena = models.CharField(max_length=255, null=False)
    id_personalidad = models.ForeignKey(
        Personalidad,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='usuarios'
    )
    limite_diario = models.IntegerField(null=False)  # En minutos
    fecha_registro = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    activo = models.BooleanField(default=True)

    class Meta:
        db_table = 'TB_Usuario'
        verbose_name = 'Usuario'
        verbose_name_plural = 'Usuarios'
        ordering = ['-fecha_registro']

    # Requeridos por DRF para tratar a Usuario como usuario autenticado.
    is_authenticated = True
    is_anonymous = False

    def __str__(self):
        return f"{self.nombre} ({self.correo})"

    def set_password(self, raw_password):
        """Encripta la contraseña antes de guardarla"""
        self.contrasena = make_password(raw_password)

    def check_password(self, raw_password):
        """Verifica si la contraseña es correcta"""
        from django.contrib.auth.hashers import check_password
        return check_password(raw_password, self.contrasena)
