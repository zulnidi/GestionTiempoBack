from perfiles.models import Perfil


class PerfilRepository:
    """Repositorio para acceder a los datos de Perfil"""

    @staticmethod
    def create(id_usuario, rol):
        """Crear un nuevo perfil"""
        perfil = Perfil(
            id_usuario_id=id_usuario,
            rol=rol
        )
        perfil.save()
        return perfil

    @staticmethod
    def get_by_id(id_perfil):
        """Obtener perfil por ID"""
        try:
            return Perfil.objects.get(id_perfil=id_perfil)
        except Perfil.DoesNotExist:
            return None

    @staticmethod
    def get_by_usuario(id_usuario):
        """Obtener perfil por usuario"""
        try:
            return Perfil.objects.get(id_usuario=id_usuario)
        except Perfil.DoesNotExist:
            return None

    @staticmethod
    def get_all():
        """Obtener todos los perfiles"""
        return Perfil.objects.all()

    @staticmethod
    def get_by_rol(rol):
        """Obtener perfiles por rol"""
        return Perfil.objects.filter(rol=rol)

    @staticmethod
    def update(id_perfil, **kwargs):
        """Actualizar un perfil"""
        perfil = PerfilRepository.get_by_id(id_perfil)
        if perfil:
            for key, value in kwargs.items():
                setattr(perfil, key, value)
            perfil.save()
        return perfil

    @staticmethod
    def delete(id_perfil):
        """Eliminar un perfil"""
        perfil = PerfilRepository.get_by_id(id_perfil)
        if perfil:
            perfil.delete()
            return True
        return False
