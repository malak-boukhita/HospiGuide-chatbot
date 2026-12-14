import os
import secrets
from datetime import datetime, timedelta, timezone
from typing import Optional

import hashlib
from fastapi import APIRouter, Cookie, Depends, HTTPException, Response, status
from db import get_db_connection
from pwdlib import PasswordHash
from pydantic import BaseModel, EmailStr

router = APIRouter(prefix="/api", tags=["Authentification"])

password_hasher = PasswordHash.recommended()
SESSION_COOKIE_NAME = "hospiguide_session"
SESSION_DURATION_HOURS = 12


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


def empreinte(token: str) -> str:
    return hashlib.sha256(token.encode("utf-8")).hexdigest()


def utilisateur_connecte(hospiguide_session: Optional[str] = Cookie(default=None, alias=SESSION_COOKIE_NAME)) -> dict:
    if not hospiguide_session:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Non authentifié")

    now = datetime.now(timezone.utc)
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT u.id, u.full_name, u.email, u.role, u.is_active FROM public.sessions s JOIN public.users u ON u.id = s.user_id WHERE s.token_hash = %s AND s.expires_at > %s AND u.is_active = TRUE;",
                (empreinte(hospiguide_session), now),
            )
            user = cur.fetchone()

    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Session invalide ou expirée")

    return dict(user)


@router.post("/login")
def login(payload: LoginRequest, response: Response):
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT id, full_name, email, password_hash, role, is_active FROM public.users WHERE LOWER(btrim(email)) = LOWER(%s);",
                (payload.email.strip(),),
            )
            user = cur.fetchone()

            if not user or not user["is_active"]:
                raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Identifiants invalides")

            if not password_hasher.verify(payload.password, user["password_hash"]):
                raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Identifiants invalides")

            token = secrets.token_urlsafe(32)
            expires_at = datetime.now(timezone.utc) + timedelta(hours=SESSION_DURATION_HOURS)

            cur.execute(
                "INSERT INTO public.sessions (user_id, token_hash, expires_at) VALUES (%s, %s, %s);",
                (user["id"], empreinte(token), expires_at),
            )

    response.set_cookie(
        key=SESSION_COOKIE_NAME,
        value=token,
        httponly=True,
        samesite="lax",
        secure=os.getenv("COOKIE_SECURE", "false").lower() == "true",
        max_age=SESSION_DURATION_HOURS * 3600,
        path="/",
    )

    return {
        "status": "ok",
        "user": {
            "id": user["id"],
            "full_name": user["full_name"],
            "email": user["email"],
            "role": user["role"],
        },
    }


@router.get("/me")
def get_me(user: dict = Depends(utilisateur_connecte)):
    return user


@router.post("/logout")
def logout(response: Response, hospiguide_session: Optional[str] = Cookie(default=None, alias=SESSION_COOKIE_NAME)):
    if hospiguide_session:
        with get_db_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("DELETE FROM public.sessions WHERE token_hash = %s;", (empreinte(hospiguide_session),))

    response.delete_cookie(key=SESSION_COOKIE_NAME, path="/")
    return {"status": "ok", "message": "Déconnecté"}


def administrateur_requis(user: dict = Depends(utilisateur_connecte)):
    if user["role"] != "administrateur":
        raise HTTPException(403, "Accès réservé à l’administrateur")
    return user
