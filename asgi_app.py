"""
Wrapper ASGI/WSGI de compatibilidade para plataformas que inspecionam
variáveis de nível superior como `app`, `application` ou `handler`
(ex.: Uvicorn/Starlette/FastAPI/Gunicorn/Vercel), mantendo o `app.py`
puro como entrypoint oficial do Streamlit (`streamlit run app.py`).
"""

from starlette.applications import Starlette
from starlette.responses import JSONResponse
from starlette.routing import Route


async def healthcheck(request):
    return JSONResponse({
        "status": "ok",
        "system": "VSE - Vistoria de Serviços Executados",
        "runtime": "streamlit",
        "run_command": "streamlit run app.py",
    })


app = Starlette(
    debug=False,
    routes=[
        Route("/", healthcheck),
        Route("/health", healthcheck),
    ],
)
application = app
handler = app
