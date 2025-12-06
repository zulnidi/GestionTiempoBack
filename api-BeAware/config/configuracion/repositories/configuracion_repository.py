from configuracion.models import Configuracion


class ConfiguracionRepository:
    """Repositorio para acceder a los datos de Configuración"""

    @staticmethod
    def create(id_usuario, modo_oscuro=False, idioma='es', notificaciones=True):
        """Crear una nueva configuración"""
        configuracion = Configuracion(
            id_usuario_id=id_usuario,
            modo_oscuro=modo_oscuro,
            idioma=idioma,
            notificaciones=notificaciones
        )
        configuracion.save()
        return configuracion

    @staticmethod
    def get_by_id(id_config):
        """Obtener configuración por ID"""
        try:
            return Configuracion.objects.get(id_config=id_config)
        except Configuracion.DoesNotExist:
            return None

    @staticmethod
    def get_by_usuario(id_usuario):
        """Obtener configuración por usuario"""
        try:
            return Configuracion.objects.get(id_usuario=id_usuario)
        except Configuracion.DoesNotExist:
            return None

    @staticmethod
    def get_all():
        """Obtener todas las configuraciones"""
        return Configuracion.objects.all()

    @staticmethod
    def update(id_config, **kwargs):
        """Actualizar una configuración"""
        configuracion = ConfiguracionRepository.get_by_id(id_config)
        if configuracion:
            for key, value in kwargs.items():
                setattr(configuracion, key, value)
            configuracion.save()
        return configuracion

    @staticmethod
    def delete(id_config):
        """Eliminar una configuración"""
        configuracion = ConfiguracionRepository.get_by_id(id_config)
        if configuracion:
            configuracion.delete()
            return True
        return False
