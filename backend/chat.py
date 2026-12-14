import logging
import os
import re

import httpx
import psycopg
from fastapi import APIRouter, Depends
from pydantic import BaseModel, ConfigDict, Field

from auth import administrateur_requis
from db import get_db_connection
from recherche import categories, normaliser_texte, rechercher_fiche

router = APIRouter(prefix="/api", tags=["Chatbot et statistiques"])
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://127.0.0.1:11434/api/chat")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "qwen2.5:3b")
MEDICAL = re.compile(
    r"\b(diagnostic|diagnostiquer|traitements?|medicaments?|symptomes?|douleurs?|fievre|"
    r"maladies?|mal a|mal au|mal aux|soigner|guerir|dosages?|dose|posologie|antibiotiques?|"
    r"prescrire|que prendre|quoi prendre|ordonnance)\b"
)


class ChatRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    question: str = Field(min_length=2, max_length=1000)


def enregistrer_evenement(theme, resultat):
    try:
        with get_db_connection() as db:
            db.execute("INSERT INTO public.evenements_chat (theme, resultat) VALUES (%s, %s)",
                       (theme, resultat))
    except psycopg.Error:
        logging.warning("Statistiques indisponibles pour cette requête.")


def generer_reponse_ollama(question, fiche):
    consigne = (
        "Réponds en français uniquement à partir de la fiche administrative. "
        "Conserve les chiffres, dates, lieux et exceptions. Ne donne aucun avis médical. "
        "Si la fiche ne suffit pas, réponds exactement INFORMATION_ABSENTE."
    )
    contexte = f"Fiche : {fiche['titre']} — {fiche['service_concerne']}\n{fiche['contenu']}\nQuestion : {question}"
    response = httpx.post(OLLAMA_URL, timeout=60, json={
        "model": OLLAMA_MODEL, "stream": False, "options": {"temperature": 0},
        "messages": [{"role": "system", "content": consigne}, {"role": "user", "content": contexte}],
    })
    response.raise_for_status()
    texte = response.json()["message"]["content"]
    if not isinstance(texte, str) or not texte.strip():
        raise ValueError("Réponse vide")
    return texte.strip()


def absence(theme):
    enregistrer_evenement(theme, "information_absente")
    return {"statut": "absent", "reponse": "Je ne dispose pas d’une information validée sur ce point.", "source": None}


@router.post("/chat")
def discuter_chatbot(payload: ChatRequest):
    question = payload.question
    if MEDICAL.search(normaliser_texte(question)):
        enregistrer_evenement("hors_perimetre", "hors_perimetre")
        return {"statut": "hors_perimetre_medical", "source": None,
                "reponse": "HospiGuide répond aux questions administratives. Pour un avis médical, adressez-vous au personnel soignant."}
    types = categories(question)
    theme = next(iter(types)) if len(types) == 1 else "autre"
    resultat = rechercher_fiche(question)
    if resultat["statut"] in ("ambigu", "clarification"):
        enregistrer_evenement(theme, "precision")
        return {"statut": "clarification", "reponse": resultat["message"], "source": None}
    if resultat["statut"] != "trouve":
        return absence(theme)
    fiche = resultat["fiche"]
    theme = fiche["categorie"]
    try:
        texte = generer_reponse_ollama(question, fiche)
        if texte.upper().startswith("INFORMATION_ABSENTE"):
            return absence(theme)
        mode = "ollama"
    except (httpx.HTTPError, KeyError, ValueError, TypeError):
        texte = fiche["contenu"]
        mode = "fiche_directe"
    source = {k: fiche[k] for k in ("titre", "service_source", "date_validation")}
    enregistrer_evenement(theme, "repondu")
    return {"statut": "trouve", "mode": mode, "reponse": texte, "source": source}


@router.get("/stats")
def obtenir_statistiques(user: dict = Depends(administrateur_requis)):
    with get_db_connection() as db:
        # Ne pas réafficher les anciens thèmes construits à partir de texte libre.
        return db.execute("""
            SELECT CASE WHEN theme IN ('horaires','service','localisation','demarche','hors_perimetre')
                        THEN theme ELSE 'autre' END AS theme,
                   resultat, count(*) AS nombre
            FROM public.evenements_chat GROUP BY 1, 2 ORDER BY nombre DESC
        """).fetchall()