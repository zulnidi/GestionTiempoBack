from core.errors import RecursoNoEncontrado
from personalidad.repositories.personalidad_repository import PersonalidadRepository


class PersonalidadService:
    """Servicio de negocio para Personalidad"""

    @staticmethod
    def crear_personalidad(nombre, descripcion, activo=True):
        """Crear una nueva personalidad con validaciones"""
        if PersonalidadRepository.get_by_nombre(nombre):
            raise ValueError(f"La personalidad '{nombre}' ya existe")
        
        if len(nombre) < 3:
            raise ValueError("El nombre debe tener al menos 3 caracteres")
        
        if len(descripcion) < 10:
            raise ValueError("La descripción debe tener al menos 10 caracteres")
        
        return PersonalidadRepository.create(nombre, descripcion, activo)

    @staticmethod
    def obtener_personalidad(id_personalidad):
        """Obtener personalidad por ID"""
        personalidad = PersonalidadRepository.get_by_id(id_personalidad)
        if not personalidad:
            raise RecursoNoEncontrado(f"Personalidad con ID {id_personalidad} no encontrada")
        return personalidad

    @staticmethod
    def listar_personalidades():
        """Listar todas las personalidades"""
        return PersonalidadRepository.get_all()

    @staticmethod
    def listar_personalidades_activas():
        """Listar solo personalidades activas"""
        return PersonalidadRepository.get_activas()

    @staticmethod
    def actualizar_personalidad(id_personalidad, **kwargs):
        """Actualizar personalidad con validaciones"""
        personalidad = PersonalidadRepository.get_by_id(id_personalidad)
        if not personalidad:
            raise RecursoNoEncontrado(f"Personalidad con ID {id_personalidad} no encontrada")
        
        if 'nombre' in kwargs and len(kwargs['nombre']) < 3:
            raise ValueError("El nombre debe tener al menos 3 caracteres")
        
        if 'descripcion' in kwargs and len(kwargs['descripcion']) < 10:
            raise ValueError("La descripción debe tener al menos 10 caracteres")
        
        return PersonalidadRepository.update(id_personalidad, **kwargs)

    @staticmethod
    def eliminar_personalidad(id_personalidad):
        """Eliminar personalidad"""
        if not PersonalidadRepository.get_by_id(id_personalidad):
            raise RecursoNoEncontrado(f"Personalidad con ID {id_personalidad} no encontrada")
        return PersonalidadRepository.delete(id_personalidad)
