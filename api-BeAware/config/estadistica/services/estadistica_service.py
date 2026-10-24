from core.errors import RecursoNoEncontrado
from estadistica.repositories.estadistica_repository import EstadisticaRepository
from usuario.repositories.usuario_repository import UsuarioRepository


class EstadisticaService:
    """Servicio de negocio para Estadística"""

    ESTADOS_VALIDOS = ['DENTRO_DEL_LIMITE', 'EXCEDIDO']

    @staticmethod
    def _validar_tiempo(tiempo_uso):
        if isinstance(tiempo_uso, bool) or not isinstance(tiempo_uso, int) or tiempo_uso < 0:
            raise ValueError("El tiempo de uso debe ser un entero de minutos mayor o igual a 0")

    @staticmethod
    def calcular_estado(id_usuario, tiempo_uso):
        """EXCEDIDO si el uso supera el límite diario del usuario."""
        usuario = UsuarioRepository.get_by_id(id_usuario)
        if not usuario:
            raise RecursoNoEncontrado(f"Usuario con ID {id_usuario} no encontrado")
        return 'EXCEDIDO' if tiempo_uso > usuario.limite_diario else 'DENTRO_DEL_LIMITE'

    @staticmethod
    def crear_estadistica(id_usuario, fecha, tiempo_uso, estado=None):
        """Crea el registro diario; si no se indica `estado`, se calcula."""
        EstadisticaService._validar_tiempo(tiempo_uso)
        if not fecha:
            raise ValueError("La fecha es obligatoria")
        if estado is None:
            estado = EstadisticaService.calcular_estado(id_usuario, tiempo_uso)
        if estado not in EstadisticaService.ESTADOS_VALIDOS:
            raise ValueError(f"Estado inválido. Valores válidos: {', '.join(EstadisticaService.ESTADOS_VALIDOS)}")
        if EstadisticaRepository.get_by_usuario_fecha(id_usuario, fecha):
            raise ValueError(f"Ya existe un registro de estadística para el usuario {id_usuario} en la fecha {fecha}")
        return EstadisticaRepository.create(id_usuario, fecha, tiempo_uso, estado)

    @staticmethod
    def obtener_estadistica(id_estadistica):
        """Obtener estadística por ID"""
        estadistica = EstadisticaRepository.get_by_id(id_estadistica)
        if not estadistica:
            raise RecursoNoEncontrado(f"Estadística con ID {id_estadistica} no encontrada")
        return estadistica

    @staticmethod
    def listar_estadisticas():
        """Listar todas las estadísticas"""
        return EstadisticaRepository.get_all()

    @staticmethod
    def obtener_estadisticas_usuario(id_usuario):
        """Obtener estadísticas de un usuario"""
        return EstadisticaRepository.get_by_usuario(id_usuario)

    @staticmethod
    def obtener_estadisticas_por_estado(estado):
        """Obtener estadísticas por estado"""
        if estado not in EstadisticaService.ESTADOS_VALIDOS:
            raise ValueError(f"Estado inválido. Valores válidos: {', '.join(EstadisticaService.ESTADOS_VALIDOS)}")
        return EstadisticaRepository.get_by_estado(estado)

    @staticmethod
    def obtener_estadisticas_rango_fechas(id_usuario, fecha_inicio, fecha_fin):
        """Obtener estadísticas de un usuario en un rango de fechas"""
        return EstadisticaRepository.get_por_rango_fechas(id_usuario, fecha_inicio, fecha_fin)

    @staticmethod
    def actualizar_estadistica(id_estadistica, **kwargs):
        """Actualizar estadística con validaciones"""
        estadistica = EstadisticaRepository.get_by_id(id_estadistica)
        if not estadistica:
            raise RecursoNoEncontrado(f"Estadística con ID {id_estadistica} no encontrada")
        
        if 'estado' in kwargs and kwargs['estado'] not in EstadisticaService.ESTADOS_VALIDOS:
            raise ValueError(f"Estado inválido. Valores válidos: {', '.join(EstadisticaService.ESTADOS_VALIDOS)}")
        
        if 'tiempo_uso' in kwargs:
            EstadisticaService._validar_tiempo(kwargs['tiempo_uso'])
            if 'estado' not in kwargs:  # el estado sigue al nuevo tiempo de uso
                kwargs['estado'] = EstadisticaService.calcular_estado(estadistica.id_usuario_id, kwargs['tiempo_uso'])
        
        return EstadisticaRepository.update(id_estadistica, **kwargs)

    @staticmethod
    def eliminar_estadistica(id_estadistica):
        """Eliminar estadística"""
        if not EstadisticaRepository.get_by_id(id_estadistica):
            raise RecursoNoEncontrado(f"Estadística con ID {id_estadistica} no encontrada")
        return EstadisticaRepository.delete(id_estadistica)
