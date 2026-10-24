from django.db import models

from usuario.models import Usuario


class Perfil(models.Model):
    """
    Modelo que define los roles de los usuarios (ADMIN o CLIENTE).
    Cada usuario puede tener un perfil que define sus permisos.
    """
    ROLES_CHOICES = [
        ('ADMIN', 'Administrador'),
        ('CLIENTE', 'Cliente'),
    ]

    id_perfil = models.AutoField(primary_key=True)
    id_usuario = models.OneToOneField(
        Usuario,
        on_delete=models.CASCADE,
        related_name='perfil'
    )
    rol = models.CharField(
        max_length=50,
        choices=ROLES_CHOICES,
        null=False
    )
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'TB_Perfiles'
        verbose_name = 'Perfil'
        verbose_name_plural = 'Perfiles'
        ordering = ['-fecha_creacion']

    def __str__(self):
        return f"{self.id_usuario.nombre} - {self.get_rol_display()}"
