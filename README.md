# ⏱️ BeAware: API de gestión de tiempo

API REST en **Django + Django REST Framework** con **PostgreSQL** para gestionar usuarios que controlan su tiempo de uso diario. Cada usuario tiene un límite diario, una personalidad de IA asignada, un perfil (rol) y preferencias de configuración.

## ✨ Qué hace

- Registro, consulta, edición y baja de **usuarios**, con contraseña cifrada y endpoint de **login**.
- **Personalidades** de IA que definen cómo interactúa la aplicación con cada usuario.
- **Perfiles** con roles (`ADMIN`, `CLIENTE`).
- **Estadísticas** diarias de uso (en minutos) con estado `DENTRO_DEL_LIMITE` o `EXCEDIDO`, un registro por usuario por día.
- **Configuración** por usuario: modo oscuro, idioma y notificaciones.

## 🧱 Arquitectura

Cada módulo sigue una separación por capas para mantener el código ordenado y fácil de probar:

```
views  →  services  →  repositories  →  models (PostgreSQL)
              ↑
         serializers (validación y formato de datos)
```

```
api-BeAware/config/
├── config/          # settings, urls y rutas de la API
├── usuario/         # Usuarios y login
├── personalidad/    # Personalidades de la IA
├── perfiles/        # Roles de los usuarios
├── estadistica/     # Uso diario y límite
└── configuracion/   # Preferencias del usuario
```

## 🔌 Endpoints

Todos bajo `/api/`:

| Recurso | Ruta |
|---------|------|
| Usuarios | `/api/usuarios/` (y `POST /api/usuarios/login/`) |
| Personalidades | `/api/personalidades/` |
| Perfiles | `/api/perfiles/` |
| Estadísticas | `/api/estadisticas/` |
| Configuraciones | `/api/configuraciones/` |

## 🧰 Tecnologías

Python · Django · Django REST Framework · PostgreSQL

## 🚀 Cómo ejecutarlo

**1. Base de datos (PostgreSQL / pgAdmin)**

1. Crea una base de datos llamada `BD_BeAware`.
2. Dentro de ella, crea un esquema llamado `api_beaware`.

**2. Proyecto**

```bash
cd api-BeAware/config
python -m venv .venv
source .venv/bin/activate        # En Windows: .venv\Scripts\activate
pip install -r ../requirements.txt
```

Copia `.env.example` a `.env` (dentro de `api-BeAware/config/`) y completa tus valores: la clave secreta de Django y la contraseña de PostgreSQL. Puedes generar una clave con:

```bash
python -c "from django.core.management.utils import get_random_secret_key as k; print(k())"
```

Luego ejecuta:

```bash
python manage.py migrate
python manage.py runserver
```

La API queda en `http://localhost:8000/api/`.

## 🔮 Próximos pasos

- Pruebas automatizadas.
- Frontend: [GestionTiempoFront](https://github.com/zulnidi/GestionTiempoFront).

## 👩‍💻 Autora

**Zullie Nicole Díaz López**: [GitHub](https://github.com/zulnidi)
