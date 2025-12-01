from usuario.repositories.usuario_repository import UsuarioRepository


class UsuarioService:
    """Servicio de negocio para Usuario"""

    @staticmethod
    def crear_usuario(nombre, correo, contrasena, id_personalidad=None, limite_diario=60):
        """Crear un nuevo usuario con validaciones"""
        # Validar que no exista usuario con mismo correo
        if UsuarioRepository.get_by_email(correo):
            raise ValueError(f"El correo {correo} ya está registrado")
        
        if len(contrasena) < 6:
            raise ValueError("La contraseña debe tener al menos 6 caracteres")
        
        return UsuarioRepository.create(nombre, correo, contrasena, id_personalidad, limite_diario)

    @staticmethod
    def obtener_usuario(id_usuario):
        """Obtener usuario por ID"""
        usuario = UsuarioRepository.get_by_id(id_usuario)
        if not usuario:
            raise ValueError(f"Usuario con ID {id_usuario} no encontrado")
        return usuario

    @staticmethod
    def listar_usuarios():
        """Listar todos los usuarios"""
        return UsuarioRepository.get_all()

    @staticmethod
    def actualizar_usuario(id_usuario, **kwargs):
        """Actualizar usuario con validaciones"""
        usuario = UsuarioRepository.get_by_id(id_usuario)
        if not usuario:
            raise ValueError(f"Usuario con ID {id_usuario} no encontrado")
        
        # Validar correo único si se está actualizando
        if 'correo' in kwargs:
            otro_usuario = UsuarioRepository.get_by_email(kwargs['correo'])
            if otro_usuario and otro_usuario.id_usuario != id_usuario:
                raise ValueError(f"El correo {kwargs['correo']} ya está registrado")
        
        return UsuarioRepository.update(id_usuario, **kwargs)

    @staticmethod
    def eliminar_usuario(id_usuario):
        """Eliminar usuario"""
        if not UsuarioRepository.get_by_id(id_usuario):
            raise ValueError(f"Usuario con ID {id_usuario} no encontrado")
        return UsuarioRepository.delete(id_usuario)

    @staticmethod
    def autenticar_usuario(correo, contrasena):
        """Autenticar usuario"""
        usuario = UsuarioRepository.authenticate(correo, contrasena)
        if not usuario:
            raise ValueError("Correo o contraseña inválidos")
        return usuario
