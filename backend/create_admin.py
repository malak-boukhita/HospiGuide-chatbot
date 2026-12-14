from getpass import getpass

import psycopg
from pwdlib import PasswordHash


def main():
    nom = input("Nom complet du compte HospiGuide : ").strip()
    email = input("E-mail du compte HospiGuide : ").strip().lower()
    if not nom or "@" not in email:
        print("Renseigne le nom complet et une adresse e-mail valide.")
        return

    mot_de_passe = getpass("Choisis un mot de passe pour HospiGuide : ")
    confirmation = getpass("Confirme ce mot de passe : ")
    if not mot_de_passe or mot_de_passe != confirmation:
        print("Le mot de passe est vide ou la confirmation est différente.")
        return

    compte_pg = input("Compte PostgreSQL propriétaire de la table users : ").strip()
    secret_pg = getpass("Mot de passe de ce compte PostgreSQL : ")
    empreinte = PasswordHash.recommended().hash(mot_de_passe)

    try:
        with psycopg.connect(host="127.0.0.1", port=5432, dbname="hospiguide", user=compte_pg, password=secret_pg, connect_timeout=5) as connexion:
            connexion.execute(
                "INSERT INTO public.users (full_name, email, password_hash, role, is_active) VALUES (%s, %s, %s, 'administrateur', TRUE);",
                (nom, email, empreinte),
            )
    except psycopg.errors.UniqueViolation:
        print("Un compte existe déjà avec cette adresse e-mail.")
        return

    print("Compte administrateur créé.")


if __name__ == "__main__":
    main()