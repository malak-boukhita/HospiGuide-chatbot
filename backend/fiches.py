from typing import Literal

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, ConfigDict, Field

from auth import administrateur_requis, utilisateur_connecte
from db import get_db_connection

router = APIRouter(prefix="/api/fiches", tags=["Fiches d’information"])
Categorie = Literal["horaires", "service", "demarche", "localisation"]
CHAMPS = "id, categorie, titre, service_concerne, contenu, service_source, statut, date_validation"


class FicheCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    categorie: Categorie
    titre: str = Field(min_length=2)
    service_concerne: str = Field(min_length=2)
    contenu: str = Field(min_length=5)
    service_source: str = Field(min_length=2)


class FichePatch(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    categorie: Categorie | None = None
    titre: str | None = Field(None, min_length=2)
    service_concerne: str | None = Field(None, min_length=2)
    contenu: str | None = Field(None, min_length=5)
    service_source: str | None = Field(None, min_length=2)


@router.get("")
def lister_fiches(user: dict = Depends(utilisateur_connecte)):
    with get_db_connection() as db:
        return db.execute(f"SELECT {CHAMPS} FROM public.fiches_information ORDER BY id DESC").fetchall()


@router.post("", status_code=201)
def creer_brouillon(payload: FicheCreate, user: dict = Depends(utilisateur_connecte)):
    with get_db_connection() as db:
        return db.execute(f"""
            INSERT INTO public.fiches_information
                (categorie, titre, service_concerne, contenu, service_source, statut)
            VALUES (%(categorie)s, %(titre)s, %(service_concerne)s, %(contenu)s, %(service_source)s, 'brouillon')
            RETURNING {CHAMPS}
        """, payload.model_dump()).fetchone()


def verrouiller(db, fiche_id):
    fiche = db.execute(f"SELECT {CHAMPS} FROM public.fiches_information WHERE id=%s FOR UPDATE",
                       (fiche_id,)).fetchone()
    if not fiche:
        raise HTTPException(404, "Fiche introuvable")
    return fiche


@router.patch("/{fiche_id}")
def modifier(fiche_id: int, payload: FichePatch, user: dict = Depends(utilisateur_connecte)):
    changements = payload.model_dump(exclude_unset=True)
    if not changements or None in changements.values():
        raise HTTPException(422, "Saisissez au moins un champ valide.")
    with get_db_connection() as db:
        fiche = verrouiller(db, fiche_id)
        if fiche["statut"] != "brouillon":
            raise HTTPException(409, "Seul un brouillon peut être modifié.")
        fiche.update(changements)
        return db.execute(f"""
            UPDATE public.fiches_information SET categorie=%(categorie)s, titre=%(titre)s,
            service_concerne=%(service_concerne)s, contenu=%(contenu)s, service_source=%(service_source)s
            WHERE id=%(id)s RETURNING {CHAMPS}
        """, fiche).fetchone()


@router.post("/{fiche_id}/publier")
def publier_fiche(fiche_id: int, remplacer_id: int | None = None,
                  user: dict = Depends(administrateur_requis)):
    with get_db_connection() as db:
        fiche = verrouiller(db, fiche_id)
        if fiche["statut"] != "brouillon":
            raise HTTPException(409, "Seul un brouillon peut être publié.")
        if not all((fiche[k] or "").strip() for k in FicheCreate.model_fields):
            raise HTTPException(422, "Fiche incomplète.")
        if remplacer_id is not None:
            ancienne = verrouiller(db, remplacer_id)
            if ancienne["statut"] != "publie" or any(
                ancienne[k] != fiche[k] for k in ("categorie", "service_concerne")
            ):
                raise HTTPException(409, "La fiche à remplacer doit être publiée et concerner le même service et la même catégorie.")
            db.execute("UPDATE public.fiches_information SET statut='archive' WHERE id=%s", (remplacer_id,))
        return db.execute("""
            UPDATE public.fiches_information SET statut='publie', date_validation=CURRENT_DATE
            WHERE id=%s RETURNING id, statut, date_validation
        """, (fiche_id,)).fetchone()


@router.post("/{fiche_id}/archiver")
def archiver_fiche(fiche_id: int, user: dict = Depends(administrateur_requis)):
    with get_db_connection() as db:
        fiche = db.execute("""
            UPDATE public.fiches_information SET statut='archive' WHERE id=%s RETURNING id, statut
        """, (fiche_id,)).fetchone()
        if not fiche:
            raise HTTPException(404, "Fiche introuvable")
        return fiche
