# 📊 NUAM · API de Gestión Tributaria

Backend del sistema de **gestión de calificaciones tributarias NUAM**, hecho con **Django** y **Django REST Framework**.
Lo consume el frontend en Angular: [cyberse-kid/NUAM](https://github.com/cyberse-kid/NUAM).

📄 Documentación del proyecto completo en mi portafolio: [Gestión Tributaria · NUAM](https://cyberse-kid.github.io/landing-page/proyecto/gestion-tributaria)

## ✨ Funcionalidades

- **CRUD completo** de calificaciones tributarias, cargas masivas, errores de carga, instrumentos no inscritos y usuarios.
- **Búsqueda y orden** en calificaciones (`?search=` y `?ordering=`) por instrumento, tipo, estado o responsable.
- **Endpoint de dashboard** que devuelve totales por estado y la actividad reciente en una sola consulta, sin enviar todos los registros.
- **Registro de cargas masivas** (archivos DJ1948 / Factores) con conteo de registros válidos y erróneos, y el detalle de cada error por línea.
- **API navegable** de DRF para probar los endpoints desde el navegador.

## 🛠️ Stack

| Área | Tecnología |
|---|---|
| Framework | Django + Django REST Framework |
| Base de datos | SQLite en desarrollo (preparado para MySQL con PyMySQL) |
| CORS | django-cors-headers |
| Configuración | python-dotenv (`.env`) |

## 🔌 Endpoints

Todos bajo `/api/`:

| Método | Ruta | Descripción |
|---|---|---|
| `GET` `POST` | `/api/calificaciones/` | Listar (con búsqueda y orden) y crear calificaciones |
| `GET` `PUT` `PATCH` `DELETE` | `/api/calificaciones/{id}/` | Ver, editar o eliminar una calificación |
| `GET` | `/api/calificaciones/dashboard_stats/` | Estadísticas por estado + últimas 5 calificaciones |
| `GET` `POST` … | `/api/cargas/` | Cargas masivas de archivos |
| `GET` `POST` … | `/api/errores/` | Errores por línea de cada carga |
| `GET` `POST` … | `/api/instrumentos/` | Instrumentos no inscritos |
| `GET` `POST` … | `/api/usuarios/` | Usuarios del sistema |

Ejemplo:

```bash
curl "http://localhost:8000/api/calificaciones/?search=bono&ordering=-monto_original"
```

## 🗂️ Modelo de datos

```
CalificacionesTributarias   instrumento, tipo (Monto/Factor), monto, factor, estado, responsable
CargasMasivas ──┐           archivo, tipo (DJ1948/Factores), registros válidos / erróneos
                └─< ErroresCarga   línea, descripción del error, registro original
InstrumentosNoInscritos     nombre, descripción
Usuarios                    nombre, correo, rol (Admin/Usuario)
```

## 🚀 Cómo correrlo

```bash
cd api_nuam
python -m venv venv
venv\Scripts\activate          # en Linux/Mac: source venv/bin/activate
pip install -r requirements.txt
copy .env.example .env         # en Linux/Mac: cp .env.example .env
python manage.py migrate
python manage.py runserver     # http://localhost:8000/api/
```

### Variables de entorno

| Variable | Descripción |
|---|---|
| `DJANGO_SECRET_KEY` | Clave secreta de Django (obligatoria en producción) |
| `DJANGO_DEBUG` | `True` en desarrollo, `False` en producción |

## 🗺️ Próximos pasos

- [ ] Autenticación con JWT y permisos por rol (hoy los endpoints son abiertos).
- [ ] Restringir CORS a los dominios del frontend.
- [ ] Procesar el archivo de carga masiva directamente en la API.
- [ ] Tests de los endpoints y CI con GitHub Actions.

---

Hecho por [Nicolás Contreras](https://cyberse-kid.github.io/landing-page/).
