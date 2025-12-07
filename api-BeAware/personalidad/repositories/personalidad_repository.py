from personalidad.models import Personalidad


class PersonalidadRepository:
    """Repositorio para acceder a los datos de Personalidad"""

    @staticmethod
    def create(nombre, descripcion, activo=True):
        """Crear una nueva personalidad"""
        personalidad = Personalidad(
            nombre=nombre,
            descripcion=descripcion,
            activo=activo
        )
        personalidad.save()
        return personalidad

    @staticmethod
    def get_by_id(id_personalidad):
        """Obtener personalidad por ID"""
        try:
            return Personalidad.objects.get(id_personalidad=id_personalidad)
        except Personalidad.DoesNotExist:
            return None

    @staticmethod
    def get_by_nombre(nombre):
        """Obtener personalidad por nombre"""
        try:
            return Personalidad.objects.get(nombre=nombre)
        except Personalidad.DoesNotExist:
            return None

    @staticmethod
    def get_all():
        """Obtener todas las personalidades"""
        return Personalidad.objects.all()

    @staticmethod
    def get_activas():
        """Obtener solo personalidades activas"""
        return Personalidad.objects.filter(activo=True)

    @staticmethod
    def update(id_personalidad, **kwargs):
        """Actualizar una personalidad"""
        personalidad = PersonalidadRepository.get_by_id(id_personalidad)
        if personalidad:
            for key, value in kwargs.items():
                setattr(personalidad, key, value)
            personalidad.save()
        return personalidad

    @staticmethod
    def delete(id_personalidad):
        """Eliminar una personalidad"""
        personalidad = PersonalidadRepository.get_by_id(id_personalidad)
        if personalidad:
            personalidad.delete()
            return True
        return False
