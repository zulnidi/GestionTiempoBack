from usuario.models import Usuario
from django.db import IntegrityError


class UsuarioRepository:
    
    @staticmethod
    def create(nombre, correo, contrasena, id_personalidad=None, limite_diario=60):
        """Crear usuario usando manager"""
        try:
            return Usuario.objects.create_user(
                nombre=nombre,
                correo=correo,
                contrasena=contrasena,
                id_personalidad=id_personalidad,
                limite_diario=limite_diario
            )
        except IntegrityError:
            raise ValueError(f"El correo {correo} ya está registrado")
    
    @staticmethod
    def get_by_id(id_usuario):
        """Obtener usuario por id"""
        try:
            return Usuario.objects.get(id_usuario=id_usuario, activo=True)
        except Usuario.DoesNotExist:
            return None
    
    @staticmethod
    def get_by_email(correo):
        """Obtener usuario por correo"""
        try:
            return Usuario.objects.get(correo__iexact=correo, activo=True)
        except Usuario.DoesNotExist:
            return None
    
    @staticmethod
    def get_all():
        """Obtener todos los usuarios"""
        return Usuario.objects.filter(activo=True).order_by('-fecha_registro')
    
    @staticmethod
    def update(id_usuario, **kwargs):
        """Actualizar usuario"""
        usuario = UsuarioRepository.get_by_id(id_usuario)
        if not usuario:
            return None
        
        # Actualizar  por campos
        for key, value in kwargs.items():
            setattr(usuario, key, value)
        
        usuario.save()
        return usuario
    
    @staticmethod
    def delete(id_usuario):
        """Eliminar usuario  en este caso solo se desactiva"""
        usuario = UsuarioRepository.get_by_id(id_usuario)
        if usuario:
            usuario.activo = False
            usuario.save()
            return True
        return False
    
    @staticmethod
    def authenticate(correo, contrasena):
        """Autenticar usuario"""
        usuario = UsuarioRepository.get_by_email(correo)
        if usuario and usuario.check_password(contrasena):
            return usuario
        return None