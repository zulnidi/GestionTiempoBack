import pytest

from perfiles.models import Perfil

EST = '/api/estadisticas/'
CFG = '/api/configuraciones/'
PER = '/api/personalidades/'
PERF = '/api/perfiles/'


class TestPersonalidades:
    DATOS = {'nombre': 'Estricta', 'descripcion': 'Recuerda tus límites con firmeza'}

    def test_lectura_para_autenticados_escritura_solo_admin(self, client_for, user, admin):
        assert client_for(user).post(PER, self.DATOS, format='json').status_code == 403
        creada = client_for(admin).post(PER, self.DATOS, format='json')
        assert creada.status_code == 201
        assert len(client_for(user).get(PER).data) == 1
        assert client_for(user).get(f"{PER}{creada.data['id_personalidad']}/").status_code == 200

    def test_validaciones_y_activas(self, client_for, admin):
        c = client_for(admin)
        assert c.post(PER, {'nombre': 'Ab', 'descripcion': 'x' * 20}, format='json').status_code == 400
        assert c.post(PER, {'nombre': 'Valida', 'descripcion': 'corta'}, format='json').status_code == 400
        a = c.post(PER, self.DATOS, format='json').data
        c.post(PER, {'nombre': 'Inactiva', 'descripcion': 'Descripción suficientemente larga', 'activo': False}, format='json')
        assert c.post(PER, self.DATOS, format='json').status_code == 400  # nombre repetido
        assert [p['nombre'] for p in c.get(f'{PER}activas/').data] == ['Estricta']
        assert c.patch(f"{PER}{a['id_personalidad']}/", {'activo': False}, format='json').data['activo'] is False
        assert c.delete(f"{PER}{a['id_personalidad']}/").status_code == 204


class TestPerfiles:
    def test_solo_admin_asigna_roles(self, client_for, user, admin, make_user):
        otro = make_user()
        assert client_for(user).post(PERF, {'id_usuario': user.id_usuario, 'rol': 'ADMIN'}, format='json').status_code == 403
        c = client_for(admin)
        r = c.post(PERF, {'id_usuario': otro.id_usuario, 'rol': 'CLIENTE'}, format='json')
        assert r.status_code == 201
        assert c.post(PERF, {'id_usuario': otro.id_usuario, 'rol': 'CLIENTE'}, format='json').status_code == 400
        assert c.post(PERF, {'id_usuario': user.id_usuario, 'rol': 'ROOT'}, format='json').status_code == 400
        assert c.post(PERF, {'id_usuario': 9999, 'rol': 'ADMIN'}, format='json').status_code == 404

    def test_consulta_propia_y_filtros(self, client_for, user, admin):
        Perfil.objects.create(id_usuario=user, rol='CLIENTE')
        c = client_for(user)
        assert c.get(f'{PERF}por-usuario/{user.id_usuario}/').data['rol'] == 'CLIENTE'
        assert c.get(f'{PERF}por-usuario/{admin.id_usuario}/').status_code == 403
        assert c.get(f'{PERF}por-rol/ADMIN/').status_code == 403
        assert len(c.get(PERF).data) == 1  # solo el suyo
        ca = client_for(admin)
        assert len(ca.get(PERF).data) == 2
        assert [p['rol'] for p in ca.get(f'{PERF}por-rol/CLIENTE/').data] == ['CLIENTE']
        assert ca.get(f'{PERF}por-rol/X/').status_code == 400
        pid = Perfil.objects.get(id_usuario=user).id_perfil
        assert ca.patch(f'{PERF}{pid}/', {'rol': 'ADMIN'}, format='json').data['rol'] == 'ADMIN'
        assert ca.delete(f'{PERF}{pid}/').status_code == 204
        assert ca.get(f'{PERF}por-usuario/{user.id_usuario}/').status_code == 404


class TestEstadisticas:
    def test_estado_se_calcula_con_el_limite_diario(self, client_for, make_user):
        u = make_user(limite_diario=60)
        c = client_for(u)
        dentro = c.post(EST, {'fecha': '2030-01-01', 'tiempo_uso': 60}, format='json')
        fuera = c.post(EST, {'fecha': '2030-01-02', 'tiempo_uso': 61}, format='json')
        assert (dentro.status_code, dentro.data['estado']) == (201, 'DENTRO_DEL_LIMITE')
        assert fuera.data['estado'] == 'EXCEDIDO' and fuera.data['id_usuario'] == u.id_usuario

    def test_actualizar_tiempo_recalcula_el_estado(self, client_for, make_user):
        c = client_for(make_user(limite_diario=30))
        e = c.post(EST, {'fecha': '2030-01-01', 'tiempo_uso': 10}, format='json').data
        r = c.patch(f"{EST}{e['id_estadistica']}/", {'tiempo_uso': 45}, format='json')
        assert r.data['estado'] == 'EXCEDIDO'

    def test_validaciones(self, client_for, user):
        c = client_for(user)
        base = {'fecha': '2030-01-01', 'tiempo_uso': 10}
        assert c.post(EST, {**base, 'tiempo_uso': -1}, format='json').status_code == 400
        assert c.post(EST, {**base, 'tiempo_uso': 'mucho'}, format='json').status_code == 400
        assert c.post(EST, {**base, 'estado': 'RARO'}, format='json').status_code == 400
        assert c.post(EST, {'tiempo_uso': 5}, format='json').status_code == 400
        assert c.post(EST, base, format='json').status_code == 201
        assert c.post(EST, base, format='json').status_code == 400  # un registro por día

    def test_aislamiento_entre_usuarios(self, client_for, user, make_user, admin):
        otro = make_user()
        creada = client_for(otro).post(EST, {'fecha': '2030-01-01', 'tiempo_uso': 5}, format='json').data
        c = client_for(user)
        assert c.get(EST).data == []
        assert c.get(f"{EST}{creada['id_estadistica']}/").status_code == 403
        assert c.patch(f"{EST}{creada['id_estadistica']}/", {'tiempo_uso': 1}, format='json').status_code == 403
        assert c.delete(f"{EST}{creada['id_estadistica']}/").status_code == 403
        assert c.get(f'{EST}usuario/{otro.id_usuario}/').status_code == 403
        assert c.post(EST, {'id_usuario': otro.id_usuario, 'fecha': '2030-01-02', 'tiempo_uso': 5}, format='json').status_code == 403
        assert c.get(f'{EST}por-estado/EXCEDIDO/').status_code == 403
        ca = client_for(admin)
        assert len(ca.get(EST).data) == 1
        assert ca.get(f'{EST}por-estado/EXCEDIDO/').data == []
        assert ca.get(f'{EST}por-estado/RARO/').status_code == 400
        assert len(ca.get(f'{EST}usuario/{otro.id_usuario}/').data) == 1

    def test_actualizar_y_eliminar_propio(self, client_for, user):
        c = client_for(user)
        e = c.post(EST, {'fecha': '2030-01-01', 'tiempo_uso': 5}, format='json').data
        url = f"{EST}{e['id_estadistica']}/"
        assert c.patch(url, {'tiempo_uso': 500, 'estado': 'EXCEDIDO'}, format='json').data['tiempo_uso'] == 500
        assert c.patch(url, {'tiempo_uso': -5}, format='json').status_code == 400
        assert c.patch(url, {'estado': 'X'}, format='json').status_code == 400
        assert c.delete(url).status_code == 204
        assert c.get(url).status_code == 404


class TestConfiguraciones:
    def test_crea_con_valores_por_defecto_y_propia(self, client_for, user):
        c = client_for(user)
        r = c.post(CFG, {}, format='json')
        assert r.status_code == 201
        assert (r.data['idioma'], r.data['modo_oscuro'], r.data['notificaciones']) == ('es', False, True)
        assert c.post(CFG, {}, format='json').status_code == 400  # ya existe
        assert c.get(f'{CFG}usuario/{user.id_usuario}/').data['id_config'] == r.data['id_config']
        url = f"{CFG}{r.data['id_config']}/"
        assert c.patch(url, {'modo_oscuro': True, 'idioma': 'en'}, format='json').data['modo_oscuro'] is True
        assert c.patch(url, {'idioma': 'xx'}, format='json').status_code == 400
        assert c.delete(url).status_code == 204

    def test_idioma_invalido_y_privacidad(self, client_for, user, make_user):
        otro = make_user()
        assert client_for(user).post(CFG, {'idioma': 'xx'}, format='json').status_code == 400
        creada = client_for(otro).post(CFG, {}, format='json').data
        c = client_for(user)
        assert c.get(CFG).data == []
        assert c.get(f"{CFG}{creada['id_config']}/").status_code == 403
        assert c.get(f'{CFG}usuario/{otro.id_usuario}/').status_code == 403
        assert c.post(CFG, {'id_usuario': otro.id_usuario}, format='json').status_code == 403
        assert c.get(f'{CFG}usuario/{user.id_usuario}/').status_code == 404


def test_documentacion_openapi_disponible(anon):
    r = anon.get('/api/schema/')
    assert r.status_code == 200
    assert b'/api/usuarios/login/' in r.content
    assert anon.get('/api/docs/').status_code == 200


def test_comando_crear_admin(db):
    from django.core.management import call_command
    from django.core.management.base import CommandError

    call_command('crear_admin', correo='root@mail.com', contrasena='secreto123')
    assert Perfil.objects.get(id_usuario__correo='root@mail.com').rol == 'ADMIN'
    with pytest.raises(CommandError):
        call_command('crear_admin', correo='root@mail.com', contrasena='secreto123')


def test_el_manejador_responde_404_para_rutas_inexistentes(client_for, user):
    assert client_for(user).get('/api/nada/').status_code == 404
