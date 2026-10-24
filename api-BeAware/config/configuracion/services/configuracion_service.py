from configuracion.repositories.configuracion_repository import ConfiguracionRepository
from core.errors import RecursoNoEncontrado
from usuario.repositories.usuario_repository import UsuarioRepository


class ConfiguracionService:
    """Servicio de negocio para Configuración"""

    IDIOMAS_SOPORTADOS = ['es', 'en', 'pt', 'fr']

    @staticmethod
    def crear_configuracion(id_usuario, modo_oscuro=False, idioma='es', notificaciones=True):
        """Crear una nueva configuración con validaciones"""
        if not UsuarioRepository.get_by_id(id_usuario):
            raise RecursoNoEncontrado(f"Usuario con ID {id_usuario} no encontrado")
        if ConfiguracionRepository.get_by_usuario(id_usuario):
            raise ValueError(f"El usuario {id_usuario} ya tiene una configuración asignada")
        
        if idioma not in ConfiguracionService.IDIOMAS_SOPORTADOS:
            raise ValueError(f"Idioma no soportado. Idiomas válidos: {', '.join(ConfiguracionService.IDIOMAS_SOPORTADOS)}")
        
        return ConfiguracionRepository.create(id_usuario, modo_oscuro, idioma, notificaciones)

    @staticmethod
    def obtener_configuracion(id_config):
        """Obtener configuración por ID"""
        configuracion = ConfiguracionRepository.get_by_id(id_config)
        if not configuracion:
            raise RecursoNoEncontrado(f"Configuración con ID {id_config} no encontrada")
        return configuracion

    @staticmethod
    def obtener_configuracion_por_usuario(id_usuario):
        """Obtener configuración por usuario"""
        configuracion = ConfiguracionRepository.get_by_usuario(id_usuario)
        if not configuracion:
            raise RecursoNoEncontrado(f"Configuración para usuario {id_usuario} no encontrada")
        return configuracion

    @staticmethod
    def listar_configuraciones():
        """Listar todas las configuraciones"""
        return ConfiguracionRepository.get_all()

    @staticmethod
    def actualizar_configuracion(id_config, **kwargs):
        """Actualizar configuración con validaciones"""
        configuracion = ConfiguracionRepository.get_by_id(id_config)
        if not configuracion:
            raise RecursoNoEncontrado(f"Configuración con ID {id_config} no encontrada")
        
        if 'idioma' in kwargs and kwargs['idioma'] not in ConfiguracionService.IDIOMAS_SOPORTADOS:
            raise ValueError(f"Idioma no soportado. Idiomas válidos: {', '.join(ConfiguracionService.IDIOMAS_SOPORTADOS)}")
        
        return ConfiguracionRepository.update(id_config, **kwargs)

    @staticmethod
    def eliminar_configuracion(id_config):
        """Eliminar configuración"""
        if not ConfiguracionRepository.get_by_id(id_config):
            raise RecursoNoEncontrado(f"Configuración con ID {id_config} no encontrada")
        return ConfiguracionRepository.delete(id_config)
