"""Plataforma educativa de Sistemas Operativos.

Iniciar con:  uvicorn app.main:app --reload
"""
import json
from pathlib import Path

from starlette.applications import Starlette
from starlette.responses import RedirectResponse
from starlette.routing import Mount, Route
from starlette.staticfiles import StaticFiles
from starlette.templating import Jinja2Templates

from . import contenido

BASE = Path(__file__).resolve().parent.parent
ARCHIVO_DATOS = BASE / "data" / "servidor.json"
MAX_CARACTERES = 500

templates = Jinja2Templates(directory=BASE / "templates")


def leer_servidor():
    try:
        datos = json.loads(ARCHIVO_DATOS.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return {}
    return datos if isinstance(datos, dict) else {}


def guardar_servidor(datos):
    ARCHIVO_DATOS.parent.mkdir(exist_ok=True)
    temporal = ARCHIVO_DATOS.with_suffix(".tmp")
    temporal.write_text(json.dumps(datos, ensure_ascii=False, indent=2), encoding="utf-8")
    temporal.replace(ARCHIVO_DATOS)


def pagina(request, plantilla, **contexto):
    return templates.TemplateResponse(request, plantilla, contexto)


async def inicio(request):
    return pagina(request, "inicio.html", activa="inicio")


async def hardware(request):
    return pagina(request, "hardware.html", activa="hardware",
                  componentes=contenido.COMPONENTES, so=contenido.SISTEMA_OPERATIVO)


async def servidor(request):
    return pagina(request, "servidor.html", activa="servidor",
                  datos=leer_servidor(), campos=contenido.CAMPOS_SERVIDOR,
                  comparacion=contenido.COMPARACION,
                  guardado=request.query_params.get("guardado") == "1")


async def editar_servidor(request):
    if request.method == "POST":
        formulario = await request.form()
        datos = {clave: str(formulario.get(clave, "")).strip()[:MAX_CARACTERES]
                 for clave, _, _ in contenido.CAMPOS_SERVIDOR}
        guardar_servidor(datos)
        return RedirectResponse("/servidor?guardado=1", status_code=303)
    return pagina(request, "editar.html", activa="servidor",
                  datos=leer_servidor(), campos=contenido.CAMPOS_SERVIDOR,
                  maximo=MAX_CARACTERES)


async def instalacion(request):
    return pagina(request, "instalacion.html", activa="instalacion",
                  temas=contenido.INSTALACION, teclas=contenido.TECLAS_ARRANQUE)


async def videos(request):
    grupos = [(c["nombre"], c["videos"]) for c in contenido.COMPONENTES]
    grupos.append(("Sistema operativo", contenido.SISTEMA_OPERATIVO["videos"]))
    grupos.append(("Servidores y virtualización", contenido.VIDEOS_SERVIDOR))
    grupos.extend((t["nombre"], t["videos"]) for t in contenido.INSTALACION)
    return pagina(request, "videos.html", activa="videos", grupos=grupos)


app = Starlette(routes=[
    Route("/", inicio),
    Route("/hardware", hardware),
    Route("/servidor", servidor),
    Route("/servidor/editar", editar_servidor, methods=["GET", "POST"]),
    Route("/instalacion", instalacion),
    Route("/videos", videos),
    Mount("/static", StaticFiles(directory=BASE / "static"), name="static"),
])
