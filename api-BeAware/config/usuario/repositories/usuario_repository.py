from django.contrib.auth.hashers import check_password, make_password

from usuario.models import Usuario


class UsuarioRepository:
    """Repositorio para acceder a los datos de Usuario"""

    @staticmethod
    def create(nombre, correo, contrasena, id_personalidad=None, limite_diario=60):
        """Crear un nuevo usuario"""
        usuario = Usuario(
            nombre=nombre,
            correo=correo,
            contrasena=make_password(contrasena),
            id_personalidad_id=id_personalidad,
            limite_diario=limite_diario
        )
        usuario.save()
        return usuario

    @staticmethod
    def get_by_id(id_usuario):
        """Obtener usuario por ID"""
        try:
            return Usuario.objects.get(id_usuario=id_usuario)
        except Usuario.DoesNotExist:
            return None

    @staticmethod
    def get_by_email(correo):
        """Obtener usuario por correo"""
        try:
            return Usuario.objects.get(correo=correo)
        except Usuario.DoesNotExist:
            return None

    @staticmethod
    def get_all():
        """Obtener todos los usuarios"""
        return Usuario.objects.all()

    @staticmethod
    def update(id_usuario, **kwargs):
        """Actualizar un usuario"""
        usuario = UsuarioRepository.get_by_id(id_usuario)
        if usuario:
            for key, value in kwargs.items():
                if key == 'contrasena':
                    value = make_password(value)
                if key == 'id_personalidad':
                    key = 'id_personalidad_id'
                setattr(usuario, key, value)
            usuario.save()
        return usuario

    @staticmethod
    def delete(id_usuario):
        """Eliminar un usuario"""
        usuario = UsuarioRepository.get_by_id(id_usuario)
        if usuario:
            usuario.delete()
            return True
        return False

    @staticmethod
    def authenticate(correo, contrasena):
        """Autenticar usuario por correo y contraseña"""
        usuario = UsuarioRepository.get_by_email(correo)
        if usuario and check_password(contrasena, usuario.contrasena):
            return usuario
        return None
