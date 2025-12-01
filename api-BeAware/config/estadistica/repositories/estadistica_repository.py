from estadistica.models import Estadistica
from datetime import date


class EstadisticaRepository:
    """Repositorio para acceder a los datos de Estadística"""

    @staticmethod
    def create(id_usuario, fecha, tiempo_uso, estado):
        """Crear una nueva estadística"""
        estadistica = Estadistica(
            id_usuario_id=id_usuario,
            fecha=fecha,
            tiempo_uso=tiempo_uso,
            estado=estado
        )
        estadistica.save()
        return estadistica

    @staticmethod
    def get_by_id(id_estadistica):
        """Obtener estadística por ID"""
        try:
            return Estadistica.objects.get(id_estadistica=id_estadistica)
        except Estadistica.DoesNotExist:
            return None

    @staticmethod
    def get_by_usuario_fecha(id_usuario, fecha):
        """Obtener estadística por usuario y fecha"""
        try:
            return Estadistica.objects.get(id_usuario=id_usuario, fecha=fecha)
        except Estadistica.DoesNotExist:
            return None

    @staticmethod
    def get_all():
        """Obtener todas las estadísticas"""
        return Estadistica.objects.all()

    @staticmethod
    def get_by_usuario(id_usuario):
        """Obtener estadísticas de un usuario"""
        return Estadistica.objects.filter(id_usuario=id_usuario).order_by('-fecha')

    @staticmethod
    def get_by_estado(estado):
        """Obtener estadísticas por estado"""
        return Estadistica.objects.filter(estado=estado)

    @staticmethod
    def get_por_rango_fechas(id_usuario, fecha_inicio, fecha_fin):
        """Obtener estadísticas de un usuario en un rango de fechas"""
        return Estadistica.objects.filter(
            id_usuario=id_usuario,
            fecha__range=[fecha_inicio, fecha_fin]
        ).order_by('-fecha')

    @staticmethod
    def update(id_estadistica, **kwargs):
        """Actualizar una estadística"""
        estadistica = EstadisticaRepository.get_by_id(id_estadistica)
        if estadistica:
            for key, value in kwargs.items():
                setattr(estadistica, key, value)
            estadistica.save()
        return estadistica

    @staticmethod
    def delete(id_estadistica):
        """Eliminar una estadística"""
        estadistica = EstadisticaRepository.get_by_id(id_estadistica)
        if estadistica:
            estadistica.delete()
            return True
        return False
