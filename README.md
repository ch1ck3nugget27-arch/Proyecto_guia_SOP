# Plataforma de Sistemas Operativos · Universidad Franz Tamayo

## Cómo iniciar (requiere Python 3.10 o superior)

1. Descomprime el ZIP y abre la carpeta `plataforma-so-ufz` en VS Code.
2. Abre una terminal (Terminal > Nueva terminal) y ejecuta:

Windows (PowerShell):

    py -m venv .venv
    .venv\Scripts\python -m pip install -r requirements.txt
    .venv\Scripts\python -m uvicorn app.main:app --reload

Linux o macOS:

    python3 -m venv .venv
    .venv/bin/python -m pip install -r requirements.txt
    .venv/bin/python -m uvicorn app.main:app --reload

3. Abre http://127.0.0.1:8000
4. Para detener: Ctrl + C.

La instalación de dependencias necesita internet la primera vez.

## Dónde cambiar cosas

| Qué | Archivo |
|---|---|
| Textos, videos y campos del servidor | `app/contenido.py` |
| Colores y diseño | `static/estilos.css` |
| Estructura de las páginas | `templates/` |
| Datos guardados del servidor | `data/servidor.json` |

## Importante antes de publicarlo en una red

La página **no tiene inicio de sesión**: cualquiera que pueda abrirla puede editar los datos del servidor. En localhost solo la ves tú. No uses `--host 0.0.0.0` ni la publiques en internet sin agregar antes usuarios y contraseña.
