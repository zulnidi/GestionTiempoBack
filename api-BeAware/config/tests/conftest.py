import pytest
from rest_framework.test import APIClient

from core.auth import crear_token
from perfiles.models import Perfil
from personalidad.models import Personalidad
from usuario.services.usuario_service import UsuarioService

PASSWORD = 'secreto123'


@pytest.fixture
def make_user(db):
    """Fábrica de usuarios; admin=True les asigna el perfil ADMIN."""
    contador = {'n': 0}

    def _make(admin=False, **extra):
        contador['n'] += 1
        datos = {'nombre': f'Usuario {contador["n"]}', 'correo': f'u{contador["n"]}@mail.com', 'contrasena': PASSWORD}
        datos.update(extra)
        usuario = UsuarioService.crear_usuario(**datos)
        if admin:
            Perfil.objects.create(id_usuario=usuario, rol='ADMIN')
        return usuario

    return _make


@pytest.fixture
def client_for(db):
    """APIClient autenticado como el usuario dado."""

    def _client(usuario):
        client = APIClient()
        client.credentials(HTTP_AUTHORIZATION=f'Bearer {crear_token(usuario)}')
        return client

    return _client


@pytest.fixture
def anon(db):
    return APIClient()


@pytest.fixture
def user(make_user):
    return make_user()


@pytest.fixture
def admin(make_user):
    return make_user(admin=True)


@pytest.fixture
def personalidad(db):
    return Personalidad.objects.create(nombre='Coach', descripcion='Motiva con mensajes positivos')
