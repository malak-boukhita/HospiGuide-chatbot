import re
import unicodedata

from db import get_db_connection

SYNONYMES_SERVICES = {
    "radio": "radiologie", "imagerie": "radiologie", "irm": "radiologie",
    "scanner": "radiologie", "admission": "admissions", "urgence": "urgences",
    "labo": "laboratoire", "analyse": "laboratoire", "analyses": "laboratoire",
}
CATEGORIES = {
    "horaires": "heure heures quand ouvre ouvrent ouverture ferme fermeture ouvert ouverte horaires horaire matin soir samedi dimanche jours",
    "localisation": "etage batiment situe situee trouve trouver acces aller plan adresse aile hall localisation",
    "demarche": "papiers papier pieces piece dossier documents document demarche demarches inscrire inscription fournir mutuelle carte",
    "service": "contact contacter telephone numero mail email joindre tarif tarifs",
}


def normaliser_texte(texte: str) -> str:
    texte = unicodedata.normalize("NFD", texte.casefold())
    texte = "".join(c for c in texte if not unicodedata.combining(c))
    return " ".join(re.findall(r"[a-z0-9]+", texte))


def categories(question: str) -> set[str]:
    texte = normaliser_texte(question)
    mots = set(texte.split())
    trouvees = {cat for cat, termes in CATEGORIES.items() if mots.intersection(termes.split())}
    if "ou" == texte.split(" ", 1)[0] or re.search(r"\boù\b", question.lower()):
        trouvees.add("localisation")
    if not trouvees:
        if "rendez vous" in texte or mots.intersection({"admission", "rdv"}):
            trouvees.add("demarche")
        elif mots.intersection({"visite", "visites"}):
            trouvees.add("horaires")
    return trouvees


def services_possibles(texte, services):
    mots = set(texte.split())
    candidats = set()
    for service in services:
        nom = normaliser_texte(service)
        court = re.sub(r"^(?:service|bureau|unite|departement) (?:(?:de|des|du|d|la|le|l) )*", "", nom)
        if court and f" {court} " in f" {texte} ":
            candidats.add(service)
    for mot, cible in SYNONYMES_SERVICES.items():
        if mot in mots and not any(mot in normaliser_texte(s).split() for s in candidats):
            candidats.update(s for s in services if cible in normaliser_texte(s).split())
    return candidats


def rechercher_fiche(question_brute: str) -> dict:
    texte = normaliser_texte(question_brute)
    types = categories(question_brute)
    if len(types) > 1:
        return {"statut": "clarification", "message": "Quelle information souhaitez-vous en premier ? Précisez le service et votre demande."}
    with get_db_connection() as db:
        services = db.execute("""
            SELECT DISTINCT service_concerne FROM public.fiches_information
            WHERE statut='publie' AND date_validation <= CURRENT_DATE
        """).fetchall()
        candidats = services_possibles(texte, [s["service_concerne"] for s in services])
        if len(candidats) > 1:
            return {"statut": "clarification", "message": "De quel service s’agit-il ? " + ", ".join(sorted(candidats))}
        if not candidats:
            if types == {"horaires"} or not texte:
                return {"statut": "clarification", "message": "Pour quel service souhaitez-vous connaître les horaires ?"}
            return {"statut": "absent"}
        service = candidats.pop()
        categorie = next(iter(types), None)
        fiches = db.execute("""
            SELECT id, titre, categorie, service_concerne, contenu, service_source, date_validation
            FROM public.fiches_information
            WHERE statut='publie' AND date_validation <= CURRENT_DATE AND service_concerne=%s
              AND (%s::text IS NULL OR categorie=%s) ORDER BY id
        """, (service, categorie, categorie)).fetchall()
    if not fiches:
        return {"statut": "absent"}
    if len(fiches) > 1:
        precis = [f for f in fiches if normaliser_texte(f["titre"]) in texte]
        if len(precis) == 1:
            fiches = precis
        else:
            titres = ", ".join(f["titre"] for f in fiches)
            return {"statut": "ambigu", "message": f"Quelle fiche souhaitez-vous consulter ? {titres}", "fiches": fiches}
    fiche = fiches[0]
    if not categorie and normaliser_texte(fiche["titre"]) not in texte:
        return {"statut": "clarification", "message": f"Précisez votre demande pour {service} (horaires, localisation, contact ou démarche)."}
    return {"statut": "trouve", "fiche": fiche, "message": fiche["contenu"]}
