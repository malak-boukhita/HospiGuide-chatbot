import logging

import psycopg
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from db import get_db_connection
from auth import router as auth_router
from chat import router as chat_router
from fiches import router as fiches_router

app = FastAPI(title="HospiGuide API", version="1.1.0")
origins = [f"http://{host}:{port}" for host in ("127.0.0.1", "localhost") for port in (5500, 3000)]
app.add_middleware(
    CORSMiddleware, allow_origins=origins, allow_credentials=True,
    allow_methods=["GET", "POST", "PATCH"], allow_headers=["Content-Type"],
)


@app.exception_handler(Exception)
async def erreur(request: Request, exc: Exception):
    logging.error("Erreur %s sur %s", type(exc).__name__, request.url.path)
    origine = request.headers.get("origin")
    headers = {}
    if origine in origins:
        headers = {"Access-Control-Allow-Origin": origine, "Access-Control-Allow-Credentials": "true"}
    if isinstance(exc, psycopg.Error):
        return JSONResponse({"detail": "Base indisponible. Vérifiez le schéma et les droits."},
                            status_code=503, headers=headers)
    return JSONResponse({"detail": "Erreur interne du serveur."}, status_code=500, headers=headers)


@app.get("/")
def root():
    return {"status": "ok", "service": "HospiGuide API"}


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.get("/api/health/db")
def health_db():
    with get_db_connection() as db:
        db.execute("SELECT id, full_name, email, password_hash, role, is_active FROM public.users LIMIT 0")
        db.execute("SELECT user_id, token_hash, expires_at FROM public.sessions LIMIT 0")
        db.execute("""SELECT id, categorie, titre, service_concerne, contenu, service_source,
                      statut, date_validation FROM public.fiches_information LIMIT 0""")
        db.execute("SELECT theme, resultat FROM public.evenements_chat LIMIT 0")
        droits = db.execute("""
            SELECT has_table_privilege('public.sessions','INSERT')
               AND has_table_privilege('public.sessions','DELETE')
               AND has_table_privilege('public.fiches_information','INSERT')
               AND has_table_privilege('public.fiches_information','UPDATE')
               AND has_table_privilege('public.evenements_chat','INSERT') AS ok
        """).fetchone()
        if not droits["ok"]:
            return JSONResponse({"detail": "Droits PostgreSQL incomplets."}, status_code=503)
    return {"status": "ok", "message": "Connexion à PostgreSQL réussie"}


for router in (auth_router, fiches_router, chat_router):
    app.include_router(router)
