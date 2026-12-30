# BookMora (versión Django)

Plataforma web para publicar y leer historias por capítulos. Es la primera versión funcional de BookMora, hecha como proyecto final de Programación de Sistemas de Información (diciembre de 2025).

La versión más reciente, con React, API REST y Docker, está en [BookMora](https://github.com/Mora1812/BookMora).

![Página de inicio](docs/inicio.png)

| Búsqueda | Detalle de una obra | Lectura |
|---|---|---|
| ![Búsqueda](docs/busqueda.png) | ![Obra](docs/obra.png) | ![Lectura](docs/lectura.png) |

## Qué hace

- Registro e inicio de sesión, con contraseñas protegidas con el hash de Django.
- Crear, editar y eliminar obras propias, con portada, categoría y etiquetas.
- Escribir una obra por capítulos y leerla en orden.
- Buscar por título, descripción o autor.
- Panel de administración de Django.

## Tecnologías

Python, Django 5.2, SQLite, HTML, CSS, JavaScript y WhiteNoise.

## Cómo ejecutarlo

Necesitas Python 3.12 o superior. En Windows (PowerShell):

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

Abre `.env` y escribe tu propia `SECRET_KEY`; el archivo explica cómo generarla. Después:

```powershell
python manage.py migrate
python manage.py cargar_ejemplos
python manage.py runserver
```

Entra a http://127.0.0.1:8000

## Pruebas

```powershell
python manage.py test
```

Revisan el registro, el inicio de sesión, las páginas públicas y que nadie pueda editar ni borrar obras ajenas.

## Limitaciones conocidas

- Los comentarios de la página de lectura son una maqueta: todavía no se guardan.
- Usa SQLite, pensado para demostración y no para muchos usuarios a la vez.

## Autoría

- **María José Mora** ([@Mora1812](https://github.com/Mora1812)): idea del proyecto, bocetos y diseño, y desarrollo en equipo.
- **Jhullians Forero** ([@JhulliansForero](https://github.com/JhulliansForero)): desarrollo en equipo y despliegue.

En diciembre de 2026 se corrigieron la protección de contraseñas y los permisos, y se agregaron pruebas.
