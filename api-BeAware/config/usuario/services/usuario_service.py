import re

from core.errors import RecursoNoEncontrado
from personalidad.models import Personalidad
from usuario.repositories.usuario_repository import UsuarioRepository

CORREO_RE = re.compile(r'^[^@\s]+@[^@\s]+\.[^@\s]+$')
MIN_CONTRASENA = 6
MAX_LIMITE_DIARIO = 24 * 60


def _validar_nombre(nombre):
    if not isinstance(nombre, str) or len(nombre.strip()) < 2:
        raise ValueError('El nombre debe tener al menos 2 caracteres')


def _validar_correo(correo):
    if not isinstance(correo, str) or not CORREO_RE.match(correo):
        raise ValueError('El correo no es válido')


def _validar_contrasena(contrasena):
    if not isinstance(contrasena, str) or len(contrasena) < MIN_CONTRASENA:
        raise ValueError(f'La contraseña debe tener al menos {MIN_CONTRASENA} caracteres')


def _validar_limite(limite):
    if isinstance(limite, bool) or not isinstance(limite, int) or not 1 <= limite <= MAX_LIMITE_DIARIO:
        raise ValueError(f'El límite diario debe ser un entero entre 1 y {MAX_LIMITE_DIARIO} minutos')


def _validar_personalidad(id_personalidad):
    if id_personalidad is not None and not Personalidad.objects.filter(pk=id_personalidad).exists():
        raise ValueError(f'La personalidad {id_personalidad} no existe')


class UsuarioService:
    """Reglas de negocio de Usuario."""

    @staticmethod
    def crear_usuario(nombre, correo, contrasena, id_personalidad=None, limite_diario=60):
        _validar_nombre(nombre)
        _validar_correo(correo)
        _validar_contrasena(contrasena)
        _validar_limite(limite_diario)
        _validar_personalidad(id_personalidad)
        correo = correo.lower()
        if UsuarioRepository.get_by_email(correo):
            raise ValueError(f'El correo {correo} ya está registrado')
        return UsuarioRepository.create(nombre.strip(), correo, contrasena, id_personalidad, limite_diario)

    @staticmethod
    def obtener_usuario(id_usuario):
        usuario = UsuarioRepository.get_by_id(id_usuario)
        if not usuario:
            raise RecursoNoEncontrado(f'Usuario con ID {id_usuario} no encontrado')
        return usuario

    @staticmethod
    def listar_usuarios():
        return UsuarioRepository.get_all()

    @staticmethod
    def actualizar_usuario(id_usuario, **campos):
        UsuarioService.obtener_usuario(id_usuario)
        if 'nombre' in campos:
            _validar_nombre(campos['nombre'])
        if 'contrasena' in campos:
            _validar_contrasena(campos['contrasena'])
        if 'limite_diario' in campos:
            _validar_limite(campos['limite_diario'])
        if 'id_personalidad' in campos:
            _validar_personalidad(campos['id_personalidad'])
        if 'correo' in campos:
            _validar_correo(campos['correo'])
            campos['correo'] = campos['correo'].lower()
            otro = UsuarioRepository.get_by_email(campos['correo'])
            if otro and otro.id_usuario != int(id_usuario):
                raise ValueError(f'El correo {campos["correo"]} ya está registrado')
        return UsuarioRepository.update(id_usuario, **campos)

    @staticmethod
    def eliminar_usuario(id_usuario):
        UsuarioService.obtener_usuario(id_usuario)
        return UsuarioRepository.delete(id_usuario)

    @staticmethod
    def autenticar_usuario(correo, contrasena):
        """Devuelve el usuario activo o lanza un error genérico (sin revelar cuál dato falló)."""
        if not isinstance(correo, str) or not isinstance(contrasena, str):
            raise PermissionError('Correo o contraseña inválidos')
        usuario = UsuarioRepository.authenticate(correo.lower(), contrasena)
        if not usuario or not usuario.activo:
            raise PermissionError('Correo o contraseña inválidos')
        return usuario
