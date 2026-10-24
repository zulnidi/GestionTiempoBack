from datetime import datetime, timedelta, timezone

import pytest

from core.auth import crear_token
from tests.conftest import PASSWORD

LOGIN = '/api/usuarios/login/'


def test_login_exitoso_devuelve_token_y_usuario(anon, user):
    r = anon.post(LOGIN, {'correo': user.correo, 'contrasena': PASSWORD}, format='json')
    assert r.status_code == 200
    assert r.data['token_type'] == 'Bearer' and r.data['token']
    assert r.data['usuario']['correo'] == user.correo
    assert 'contrasena' not in r.data['usuario']


def test_el_token_permite_consultar_me(anon, user):
    token = anon.post(LOGIN, {'correo': user.correo, 'contrasena': PASSWORD}, format='json').data['token']
    anon.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
    assert anon.get('/api/usuarios/me/').data['id_usuario'] == user.id_usuario


@pytest.mark.parametrize('payload', [
    {'correo': 'u1@mail.com', 'contrasena': 'incorrecta'},
    {'correo': 'noexiste@mail.com', 'contrasena': PASSWORD},
    {'correo': None, 'contrasena': None},
    {},
])
def test_login_invalido_responde_401_sin_detalles(anon, user, payload):
    r = anon.post(LOGIN, payload, format='json')
    assert r.status_code == 401
    assert r.data == {'error': 'Correo o contraseña inválidos'}


def test_usuario_inactivo_no_puede_ingresar(anon, user):
    user.activo = False
    user.save()
    assert anon.post(LOGIN, {'correo': user.correo, 'contrasena': PASSWORD}, format='json').status_code == 401


def test_endpoints_protegidos_sin_token(anon):
    for url in ('/api/usuarios/', '/api/estadisticas/', '/api/personalidades/', '/api/usuarios/me/'):
        assert anon.get(url).status_code == 401


@pytest.mark.parametrize('cabecera', ['Bearer', 'Bearer a b', 'Bearer token.falso.xx', 'Token abc'])
def test_cabeceras_invalidas(anon, cabecera):
    anon.credentials(HTTP_AUTHORIZATION=cabecera)
    assert anon.get('/api/usuarios/me/').status_code == 401


def test_token_expirado_es_rechazado(anon, user):
    viejo = datetime.now(timezone.utc) - timedelta(hours=5)
    anon.credentials(HTTP_AUTHORIZATION=f'Bearer {crear_token(user, ahora=viejo)}')
    r = anon.get('/api/usuarios/me/')
    assert r.status_code == 401 and r.data['error'] == 'El token expiró'


def test_token_de_usuario_eliminado_o_inactivo_es_rechazado(anon, user):
    anon.credentials(HTTP_AUTHORIZATION=f'Bearer {crear_token(user)}')
    user.activo = False
    user.save()
    assert anon.get('/api/usuarios/me/').status_code == 401
