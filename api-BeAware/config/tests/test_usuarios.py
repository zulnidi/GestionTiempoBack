import pytest

from tests.conftest import PASSWORD

URL = '/api/usuarios/'
VALIDO = {'nombre': 'Ana Pérez', 'correo': 'Ana@Mail.com', 'contrasena': PASSWORD}


def test_registro_publico_normaliza_correo_y_no_expone_contrasena(anon):
    r = anon.post(URL, VALIDO, format='json')
    assert r.status_code == 201
    assert r.data['correo'] == 'ana@mail.com' and r.data['limite_diario'] == 60
    assert 'contrasena' not in r.data


@pytest.mark.parametrize('cambio, texto', [
    ({'nombre': 'A'}, 'nombre'),
    ({'correo': 'no-es-correo'}, 'correo'),
    ({'contrasena': '123'}, 'contraseña'),
    ({'limite_diario': 0}, 'límite'),
    ({'limite_diario': '60'}, 'límite'),
    ({'id_personalidad': 999}, 'personalidad'),
])
def test_registro_valida_campos(anon, cambio, texto):
    r = anon.post(URL, {**VALIDO, **cambio}, format='json')
    assert r.status_code == 400 and texto in r.data['error']


def test_registro_rechaza_correo_repetido(anon, user):
    assert anon.post(URL, {**VALIDO, 'correo': user.correo.upper()}, format='json').status_code == 400


def test_registro_con_personalidad(anon, personalidad):
    r = anon.post(URL, {**VALIDO, 'id_personalidad': personalidad.id_personalidad}, format='json')
    assert r.status_code == 201 and r.data['id_personalidad'] == personalidad.id_personalidad


def test_solo_admin_lista_usuarios(client_for, user, admin):
    assert client_for(user).get(URL).status_code == 403
    r = client_for(admin).get(URL)
    assert r.status_code == 200 and len(r.data) == 2


def test_usuario_ve_y_edita_solo_su_cuenta(client_for, user, make_user):
    otro = make_user()
    c = client_for(user)
    assert c.get(f'{URL}{user.id_usuario}/').status_code == 200
    assert c.get(f'{URL}{otro.id_usuario}/').status_code == 403
    assert c.patch(f'{URL}{otro.id_usuario}/', {'nombre': 'Hack'}, format='json').status_code == 403
    assert c.delete(f'{URL}{otro.id_usuario}/').status_code == 403


def test_actualizar_propia_cuenta_conserva_su_correo_y_cifra_contrasena(client_for, user):
    c = client_for(user)
    r = c.put(f'{URL}{user.id_usuario}/', {'correo': user.correo, 'nombre': 'Nuevo Nombre', 'contrasena': 'otra-clave'}, format='json')
    assert r.status_code == 200 and r.data['nombre'] == 'Nuevo Nombre'
    user.refresh_from_db()
    assert user.check_password('otra-clave') and user.contrasena != 'otra-clave'


def test_no_se_puede_tomar_el_correo_de_otro(client_for, user, make_user):
    otro = make_user()
    r = client_for(user).patch(f'{URL}{user.id_usuario}/', {'correo': otro.correo}, format='json')
    assert r.status_code == 400


def test_actualizar_sin_campos_validos_responde_400(client_for, user):
    r = client_for(user).patch(f'{URL}{user.id_usuario}/', {'id_usuario': 99, 'activo': False}, format='json')
    assert r.status_code == 400


def test_solo_admin_puede_cambiar_activo(client_for, user, admin):
    r = client_for(user).patch(f'{URL}{user.id_usuario}/', {'activo': False, 'nombre': 'Sigo Activa'}, format='json')
    user.refresh_from_db()
    assert r.status_code == 200 and user.activo is True
    client_for(admin).patch(f'{URL}{user.id_usuario}/', {'activo': False}, format='json')
    user.refresh_from_db()
    assert user.activo is False


def test_admin_elimina_y_luego_404(client_for, user, admin):
    c = client_for(admin)
    assert c.delete(f'{URL}{user.id_usuario}/').status_code == 204
    assert c.get(f'{URL}{user.id_usuario}/').status_code == 404
    assert c.delete(f'{URL}{user.id_usuario}/').status_code == 404
