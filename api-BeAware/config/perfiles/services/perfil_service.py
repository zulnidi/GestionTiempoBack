from core.errors import RecursoNoEncontrado
from perfiles.repositories.perfil_repository import PerfilRepository
from usuario.repositories.usuario_repository import UsuarioRepository


class PerfilService:
    """Servicio de negocio para Perfil"""

    ROLES_VALIDOS = ['ADMIN', 'CLIENTE']

    @staticmethod
    def crear_perfil(id_usuario, rol):
        """Crear un nuevo perfil con validaciones"""
        if not UsuarioRepository.get_by_id(id_usuario):
            raise RecursoNoEncontrado(f"Usuario con ID {id_usuario} no encontrado")
        if rol not in PerfilService.ROLES_VALIDOS:
            raise ValueError(f"Rol inválido. Valores válidos: {', '.join(PerfilService.ROLES_VALIDOS)}")
        
        if PerfilRepository.get_by_usuario(id_usuario):
            raise ValueError(f"El usuario {id_usuario} ya tiene un perfil asignado")
        
        return PerfilRepository.create(id_usuario, rol)

    @staticmethod
    def obtener_perfil(id_perfil):
        """Obtener perfil por ID"""
        perfil = PerfilRepository.get_by_id(id_perfil)
        if not perfil:
            raise RecursoNoEncontrado(f"Perfil con ID {id_perfil} no encontrado")
        return perfil

    @staticmethod
    def obtener_perfil_por_usuario(id_usuario):
        """Obtener perfil por usuario"""
        perfil = PerfilRepository.get_by_usuario(id_usuario)
        if not perfil:
            raise RecursoNoEncontrado(f"Perfil para usuario {id_usuario} no encontrado")
        return perfil

    @staticmethod
    def listar_perfiles():
        """Listar todos los perfiles"""
        return PerfilRepository.get_all()

    @staticmethod
    def listar_perfiles_por_rol(rol):
        """Listar perfiles por rol"""
        if rol not in PerfilService.ROLES_VALIDOS:
            raise ValueError(f"Rol inválido. Valores válidos: {', '.join(PerfilService.ROLES_VALIDOS)}")
        return PerfilRepository.get_by_rol(rol)

    @staticmethod
    def actualizar_perfil(id_perfil, **kwargs):
        """Actualizar perfil con validaciones"""
        perfil = PerfilRepository.get_by_id(id_perfil)
        if not perfil:
            raise RecursoNoEncontrado(f"Perfil con ID {id_perfil} no encontrado")
        
        if 'rol' in kwargs and kwargs['rol'] not in PerfilService.ROLES_VALIDOS:
            raise ValueError(f"Rol inválido. Valores válidos: {', '.join(PerfilService.ROLES_VALIDOS)}")
        
        return PerfilRepository.update(id_perfil, **kwargs)

    @staticmethod
    def eliminar_perfil(id_perfil):
        """Eliminar perfil"""
        if not PerfilRepository.get_by_id(id_perfil):
            raise RecursoNoEncontrado(f"Perfil con ID {id_perfil} no encontrado")
        return PerfilRepository.delete(id_perfil)
