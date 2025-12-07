from django.db import models
from django.contrib.auth.hashers import make_password, check_password
from django.core.validators import RegexValidator, MinValueValidator
from personalidad.models import Personalidad

# Validaciones
nombre_validator = RegexValidator(
    regex=r"^[A-Za-zÁÉÍÓÚáéíóúÑñ\s'-]{2,50}$",
    message="El nombre solo puede contener letras y espacios (2-50 caracteres)."
)

correo_validator = RegexValidator(
    regex=r"^[\w\.-]+@[\w\.-]+\.\w+$",
    message="Introduce un correo válido."
)

# Nuestro manager
class UsuarioManager(models.Manager):
    def create_user(self, nombre, correo, contrasena, id_personalidad=None, limite_diario=60):
        """se crea el usuario con contraseña hashada"""
        return self.create(
            nombre=nombre,
            correo=correo,
            contrasena=make_password(contrasena),
            id_personalidad_id=id_personalidad,
            limite_diario=limite_diario
        )
    
    def update_user(self, user_id, **kwargs):
        """Actualizar usuario con contraseña"""
        if 'contrasena' in kwargs:
            kwargs['contrasena'] = make_password(kwargs['contrasena'])
        return self.filter(id_usuario=user_id).update(**kwargs)

# modelo
class Usuario(models.Model):
    id_usuario = models.AutoField(primary_key=True)
    
    nombre = models.CharField(
        max_length=100,
        validators=[nombre_validator]
    )
    
    correo = models.EmailField(
        max_length=150,
        unique=True,
        validators=[correo_validator]
    )
    
    contrasena = models.CharField(max_length=255)
    
    id_personalidad = models.ForeignKey(
        Personalidad,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='usuarios'
    )
    
    limite_diario = models.IntegerField(
        default=60,
        validators=[MinValueValidator(1, message="El límite diario debe ser mayor a 0.")]
    )
    
    fecha_registro = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    activo = models.BooleanField(default=True)
    
    objects = UsuarioManager()

    class Meta:
        db_table = 'TB_Usuario'
        ordering = ['-fecha_registro']
        verbose_name = 'Usuario'
        verbose_name_plural = 'Usuarios'

    def __str__(self):
        return f"{self.nombre} ({self.correo})"
    
    # Propiedad para JWT
    @property
    def id(self):
        return self.id_usuario

    def set_password(self, raw_password):
        """Hashea y guarda la contraseña"""
        self.contrasena = make_password(raw_password)
        self.save(update_fields=['contrasena'])

    def check_password(self, raw_password):
        """Verifica si la contraseña es correcta"""
        return check_password(raw_password, self.contrasena)