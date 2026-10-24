# ⏱️ BeAware: API de gestión de tiempo

API REST en **Django + DRF + PostgreSQL** con autenticación JWT, permisos por rol y pruebas automatizadas, para controlar el tiempo de uso diario de cada usuario.

[![CI](https://github.com/zulnidi/GestionTiempoBack/actions/workflows/ci.yml/badge.svg?branch=feature/Api)](https://github.com/zulnidi/GestionTiempoBack/actions/workflows/ci.yml)

**English summary:** Django REST API for daily screen-time tracking. Layered design (views → services → repositories → models) with one reusable `ServiceViewSet` base class, JWT authentication for a custom `Usuario` model, owner/admin permissions, centralized error mapping and OpenAPI docs (`/api/docs/`). 43 pytest tests (SQLite, no PostgreSQL needed), ruff clean, CI workflow included (not executed in the dev environment).

## Qué hace

- **Usuarios** con contraseña cifrada, límite diario (minutos) y personalidad de IA; registro y login públicos que devuelven un **token JWT**.
- **Estadísticas** diarias: un registro por usuario por día; el estado `DENTRO_DEL_LIMITE` / `EXCEDIDO` se **calcula** con el límite del usuario si no se envía.
- **Configuración** por usuario (modo oscuro, idioma, notificaciones), **perfiles** con rol (`ADMIN`, `CLIENTE`) y catálogo de **personalidades**.

## Seguridad y permisos

| Recurso | Quién puede |
|---|---|
| Registro y login | Público (login limitado a 60 peticiones/min por IP, configurable) |
| Usuarios | Cada usuario ve/edita/elimina solo su cuenta; listar todos y cambiar `activo`: ADMIN |
| Estadísticas, configuraciones | Dueño o ADMIN; `por-estado` solo ADMIN |
| Perfiles (roles) | Asignar/editar/borrar: solo ADMIN; consultar el propio: dueño |
| Personalidades | Leer: cualquier autenticado; escribir: ADMIN |

Las contraseñas se guardan con hash de Django, los mensajes de login no revelan si el correo existe, y `SECRET_KEY` y credenciales de BD salen del entorno (`.env`).

## Arquitectura

```mermaid
flowchart LR
  C[Cliente] -->|Bearer JWT| A[core.auth]
  A --> V[views: ServiceViewSet]
  V --> S[services: reglas de negocio]
  S --> R[repositories]
  R --> M[(PostgreSQL)]
  V -. ValueError / RecursoNoEncontrado .-> E[core.exceptions -> 400 / 404]
```

- [`core/viewsets.py`](api-BeAware/config/core/viewsets.py): una sola clase base con el CRUD, permisos y comprobación de dueño; cada módulo solo declara su configuración (antes había ~60 líneas copiadas por módulo).
- [`core/auth.py`](api-BeAware/config/core/auth.py): JWT (HS256) para el modelo `Usuario` propio.
- [`core/exceptions.py`](api-BeAware/config/core/exceptions.py): traduce errores de dominio a HTTP en un único lugar.
- Módulos `usuario`, `perfiles`, `personalidad`, `estadistica`, `configuracion`: modelos, repositorios, servicios, serializers y vistas.

## Cómo ejecutarlo

Necesitas Python 3.13 y PostgreSQL.

```bash
# 1) En PostgreSQL: crea la base BD_BeAware y el esquema api_beaware
cd api-BeAware/config
python -m venv .venv && source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -r ../requirements.txt
cp .env.example .env     # completa DJANGO_SECRET_KEY y DB_PASSWORD
python manage.py migrate
python manage.py crear_admin --correo admin@mail.com --contrasena "una-clave-segura"
python manage.py runserver
```

- API: `http://localhost:8000/api/` · Documentación interactiva: `http://localhost:8000/api/docs/`
- Genera una clave nueva con: `python -c "from django.core.management.utils import get_random_secret_key as g; print(g())"`

## Endpoints principales

| Recurso | Ruta |
|---|---|
| Login / registro | `POST /api/usuarios/login/`, `POST /api/usuarios/` |
| Mi cuenta | `GET /api/usuarios/me/` |
| Usuarios | `/api/usuarios/` |
| Personalidades | `/api/personalidades/` (`activas/`) |
| Perfiles | `/api/perfiles/` (`por-rol/<rol>/`, `por-usuario/<id>/`) |
| Estadísticas | `/api/estadisticas/` (`usuario/<id>/`, `por-estado/<estado>/`) |
| Configuraciones | `/api/configuraciones/` (`usuario/<id>/`) |

## Pruebas

```bash
cd api-BeAware/config
pip install -r ../requirements-dev.txt
pytest          # 43 pruebas, ~96 % de cobertura (SQLite en memoria, sin PostgreSQL)
ruff check .
```

Cubren autenticación (token válido, expirado, usuario inactivo), validaciones, aislamiento entre usuarios, rutas solo ADMIN, cálculo de estado, OpenAPI y el comando `crear_admin`. **No se probó contra PostgreSQL real** en el entorno de desarrollo; las migraciones sí se verificaron (`makemigrations --check`).

## Cambios respecto a la versión anterior

- Faltaba `perfiles/serializers/perfil_serializer.py` (el módulo no arrancaba): se agregó.
- Antes la API no tenía autenticación efectiva: cualquiera podía leer y modificar todo. Ahora hay JWT y permisos.
- El login ahora devuelve también `token` y `token_type`; el cuerpo de `usuario` se conserva.
- Los errores siguen la forma `{"error": "..."}`; ahora hay 401/403/404 consistentes.
- La carpeta anidada de `api/` por módulo y los `tests.py` vacíos se eliminaron.

## Seguridad pendiente (acción manual)

El `SECRET_KEY` y la contraseña de PostgreSQL estuvieron escritos en el historial antiguo de git. **Rota ambos** (genera una clave nueva y cambia la contraseña de la base) aunque ya no estén en el código.

## Próximos pasos

- Pruebas contra PostgreSQL en CI (servicio `postgres`).
- Refresh tokens y paginación.
- Frontend: [GestionTiempoFront](https://github.com/zulnidi/GestionTiempoFront).

## Autora

**Zullie Nicole Díaz López** · [GitHub](https://github.com/zulnidi)
