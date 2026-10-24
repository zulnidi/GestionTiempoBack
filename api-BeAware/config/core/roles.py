from perfiles.models import Perfil


def es_admin(usuario):
    """Un usuario es administrador si tiene un Perfil con rol ADMIN."""
    return Perfil.objects.filter(id_usuario=usuario, rol='ADMIN').exists()
