# HospiGuide - Assistant conversationnel hospitalier

> Assistant conversationnel intelligent permettant aux patients et aux visiteurs d’accéder aux informations administratives et de s’orienter au sein d’un établissement hospitalier grâce à l’intelligence artificielle générative.

## À propos

Le projet consiste à développer un chatbot capable de répondre aux questions administratives fréquentes des patients et des visiteurs à partir d’informations institutionnelles validées par l’hôpital.

Le visiteur peut poser une question en langage naturel concernant les horaires, les services hospitaliers, les démarches administratives ou la localisation des différentes unités.

Le projet repose sur une architecture RAG (Retrieval-Augmented Generation) permettant de combiner la recherche d’informations et la génération de réponses.

Les informations hospitalières sont saisies, vérifiées et publiées par le personnel autorisé depuis une interface d’administration.

Le chatbot doit respecter les règles suivantes :

- Utiliser les informations institutionnelles validées.
- Indiquer les sources utilisées pour chaque réponse documentée.
- Respecter les horaires et les procédures communiqués par l’hôpital.
- Demander des précisions lorsque la question est ambiguë.
- Signaler les informations indisponibles.
- Éviter toute invention d’information.
- Exclure les diagnostics et les conseils médicaux non validés.
- Respecter la confidentialité des utilisateurs.

---

## Table des matières

- [À propos](#à-propos)
- [Objectifs du projet](#objectifs-du-projet)
- [Fonctionnalités](#fonctionnalités)
- [Utilisateurs du système](#utilisateurs-du-système)
- [Domaines couverts](#domaines-couverts)
- [Technologies utilisées](#technologies-utilisées)
- [Architecture globale](#architecture-globale)
- [Fonctionnement du RAG](#fonctionnement-du-rag)
- [Modèle de langage](#modèle-de-langage)
- [Base de données](#base-de-données)
- [Structure du projet](#structure-du-projet)
- [Installation](#installation)
- [Configuration](#configuration)
- [Lancement du projet](#lancement-du-projet)
- [Utilisation](#utilisation)
- [Référence API](#référence-api)
- [Sécurité et confidentialité](#sécurité-et-confidentialité)
- [Tests et évaluation](#tests-et-évaluation)
- [Limites actuelles](#limites-actuelles)
- [Perspectives](#perspectives)
- [Auteur](#auteur)

---

## Objectifs du projet

L’objectif principal de HospiGuide est de faciliter l’accès aux informations hospitalières et d’améliorer l’orientation des patients et des visiteurs.

Les objectifs spécifiques sont les suivants :

- Faciliter la recherche d’informations administratives.
- Réduire les demandes répétitives adressées au personnel d’accueil.
- Centraliser les informations hospitalières dans une base de connaissances.
- Fournir des réponses compréhensibles et accompagnées de leurs sources.
- Permettre la mise à jour des informations par le personnel autorisé.
- Exploiter un modèle de langage local.
- Identifier les questions fréquentes et les informations manquantes.
- Évaluer la qualité et la pertinence des réponses générées.

---

## Fonctionnalités

### Chatbot intelligent

- Interface conversationnelle accessible aux visiteurs.
- Saisie des questions en langage naturel.
- Réponses générées en français.
- Recherche dans les informations hospitalières publiées.
- Intégration d’un modèle de langage local avec Ollama.
- Génération de réponses à partir des fiches sélectionnées.
- Affichage des sources institutionnelles.
- Affichage de la date de validation des informations.
- Gestion des questions ambiguës.
- Gestion des informations indisponibles.
- Détection de certaines demandes médicales par mots-clés.
- Indicateur de chargement pendant la recherche.
- Limitation des questions à 1 000 caractères.
- Gestion des erreurs réseau et serveur.
- Restitution directe des informations en cas d’indisponibilité du modèle.

### Authentification

- Connexion par adresse e-mail et mot de passe.
- Vérification des identifiants.
- Hachage des mots de passe avec Argon2.
- Gestion des sessions utilisateur.
- Utilisation de cookies HTTP-only.
- Vérification des rôles et des permissions.
- Protection des fonctionnalités administratives.
- Déconnexion du personnel.

### Gestion de la base de connaissances

- Création des fiches d’information.
- Consultation des informations enregistrées.
- Modification des brouillons.
- Recherche et filtrage des fiches.
- Publication des informations validées.
- Remplacement des anciennes versions.
- Archivage des informations obsolètes.
- Gestion des catégories.
- Identification du service responsable de l’information.

### Tableau de bord

- Affichage du profil de l’utilisateur connecté.
- Affichage du rôle.
- Accès à la gestion des informations.
- Accès au chatbot.
- Consultation des statistiques par l’administrateur.
- Affichage du nombre total de questions.
- Suivi des questions ayant obtenu une réponse.
- Suivi des informations absentes.
- Suivi des demandes de précision.
- Suivi des demandes hors périmètre.

---

## Utilisateurs du système

HospiGuide distingue trois types d’utilisateurs.

### Visiteur

Le visiteur peut accéder librement au chatbot afin de poser des questions et de consulter les informations hospitalières disponibles.

### Gestionnaire

Le gestionnaire dispose d’un espace authentifié permettant de saisir, consulter et modifier les fiches d’information en brouillon.

### Administrateur

L’administrateur dispose des fonctionnalités de gestion des informations, de publication, d’archivage et de consultation des statistiques.

## Domaines couverts

Le chatbot prend en charge quatre catégories principales d’informations.

### 1. Horaires

- Horaires d’ouverture des services.
- Horaires de visite.
- Horaires des consultations.
- Jours de disponibilité.
- Exceptions communiquées par l’établissement.

### 2. Services hospitaliers

- Présentation des services.
- Fonctions des unités hospitalières.
- Coordonnées publiques.
- Informations de contact.
- Orientation vers le service concerné.

### 3. Démarches administratives

- Procédures d’admission.
- Prise de rendez-vous.
- Pièces administratives à fournir.
- Formalités d’hospitalisation.
- Retrait de documents administratifs.

### 4. Localisation

- Localisation des services.
- Bâtiments.
- Étages.
- Entrées.
- Guichets.
- Points d’accueil.

La disponibilité de ces renseignements dépend des fiches validées et publiées dans la base de connaissances.

---

## Technologies utilisées

| Couche | Technologie |
|---|---|
| Frontend | HTML5, CSS3, JavaScript |
| Icônes | Font Awesome |
| Communication HTTP | Fetch API |
| Backend | Python |
| Framework API | FastAPI |
| Serveur ASGI | Uvicorn |
| Base de données | PostgreSQL |
| Administration de la base | pgAdmin |
| Connecteur PostgreSQL | Psycopg 3 |
| Intelligence artificielle | IA générative |
| Architecture de recherche | RAG |
| Exécution du modèle local | Ollama |
| Modèle de langage par défaut | Qwen 2.5 3B |
| Client HTTP Python | HTTPX |
| Validation des données | Pydantic |
| Hachage des mots de passe | Argon2 et pwdlib |
| Variables d’environnement | python-dotenv |
| Documentation API | Swagger UI |
| Environnement de développement | Visual Studio Code |
| Gestion de versions | Git et GitHub |

---

## Architecture globale

HospiGuide repose sur une architecture client-serveur composée de quatre parties principales.

- Une interface web destinée aux visiteurs et au personnel.
- Une API REST développée avec FastAPI.
- Une base de données PostgreSQL.
- Un modèle de langage exécuté localement avec Ollama.

### Communication entre les composants

| Composant | Responsabilité |
|---|---|
| Frontend | Interaction avec les utilisateurs |
| FastAPI | Traitement des requêtes et gestion de la logique métier |
| PostgreSQL | Stockage des comptes, sessions, fiches et statistiques |
| Recherche | Identification des informations pertinentes |
| Ollama | Exécution locale du modèle de langage |
| Qwen | Génération des réponses en langage naturel |

---

## Fonctionnement du RAG

Le projet utilise une approche RAG (Retrieval-Augmented Generation), qui associe une recherche dans la base de connaissances à la génération de texte par un modèle de langage.

La version actuelle utilise une recherche lexicale fondée sur des mots-clés, des synonymes et des requêtes SQL.

### Étape 1 — Réception de la question

Le visiteur saisit une question depuis l’interface conversationnelle.

```text
Où se trouve le service de radiologie ?
```

### Étape 2 — Prétraitement

Le système prépare la question pour faciliter la recherche.

- Suppression des espaces inutiles.
- Conversion en minuscules.
- Normalisation des accents.
- Identification des mots-clés.
- Vérification du périmètre de la demande.

### Étape 3 — Identification de la demande

Le système recherche le service concerné et la catégorie correspondante.

| Élément | Valeur identifiée |
|---|---|
| Service | Radiologie |
| Catégorie | Localisation |

### Étape 4 — Recherche dans PostgreSQL

Le système interroge la table `fiches_information`.

Seules les fiches publiées et dont la date de validation est atteinte peuvent être sélectionnées.

### Étape 5 — Vérification des résultats

| Situation | Comportement attendu |
|---|---|
| Information pertinente trouvée | Génération d’une réponse |
| Plusieurs informations possibles | Demande de précision |
| Information indisponible | Réponse d’incertitude |
| Demande médicale détectée | Orientation vers le personnel soignant |

### Étape 6 — Génération de la réponse

FastAPI transmet au modèle de langage :

- La question du visiteur.
- Le titre de la fiche.
- Le service concerné.
- Le contenu institutionnel validé.
- Les consignes de génération.

Le modèle produit une réponse en français à partir du contexte fourni.

### Étape 7 — Affichage des sources

FastAPI ajoute les références récupérées depuis PostgreSQL.

- Titre de la fiche.
- Service source.
- Date de validation.

### Étape 8 — Enregistrement des statistiques

Le système enregistre le thème standardisé et le résultat de la demande pour alimenter le tableau de bord.

### Diagramme de séquence

```mermaid
sequenceDiagram

    actor V as Visiteur
    participant F as Interface Web
    participant A as FastAPI
    participant D as PostgreSQL
    participant O as Ollama

    V->>F: Saisir une question
    F->>A: POST /api/chat
    A->>A: Vérifier la demande

    alt Demande médicale détectée
        A-->>F: Orientation vers le personnel soignant
    else Demande administrative
        A->>D: Rechercher les fiches publiées
        D-->>A: Résultat de la recherche

        alt Fiche pertinente trouvée
            A->>O: Question et contexte
            O-->>A: Réponse générée
            A-->>F: Réponse avec source
        else Information insuffisante
            A-->>F: Absence ou demande de précision
        end
    end

    F-->>V: Afficher la réponse
```

---

## Modèle de langage

HospiGuide utilise Ollama pour exécuter un modèle de langage local.

### Configuration par défaut

| Paramètre | Valeur |
|---|---|
| Logiciel | Ollama |
| Modèle | Qwen 2.5 3B |
| Identifiant | `qwen2.5:3b` |
| Exécution | Locale |
| Langue de réponse | Français |
| API Ollama | `http://127.0.0.1:11434/api/chat` |
| Température | 0 |
| Streaming | Désactivé |
| Délai d’attente HTTP | 60 secondes |

### Choix du modèle

Le choix d’un modèle de petite taille vise à faciliter son exécution sur une machine locale et à limiter les ressources nécessaires.

Les critères d’évaluation du modèle comprennent :

- La qualité des réponses en français.
- Le respect des informations fournies.
- La conservation des horaires et des exceptions.
- Le temps de réponse.
- La consommation des ressources.
- La capacité à signaler une information insuffisante.

### Modes de réponse

| Mode | Description |
|---|---|
| `ollama` | Réponse formulée par le modèle de langage |
| `fiche_directe` | Restitution directe du contenu de la fiche en cas d’échec de l’appel au modèle |

---

## Base de données

Le projet utilise une base de données relationnelle PostgreSQL nommée `hospiguide`.

Elle contient quatre tables principales.

### Table `users`

Gestion des comptes du personnel.

| Colonne | Description |
|---|---|
| id | Identifiant de l’utilisateur |
| full_name | Nom complet |
| email | Adresse e-mail |
| password_hash | Empreinte du mot de passe |
| role | Rôle de l’utilisateur |
| is_active | État du compte |
| created_at | Date de création |

### Table `sessions`

Gestion des sessions d’authentification.

| Colonne | Description |
|---|---|
| token_hash | Empreinte du jeton de session |
| user_id | Identifiant de l’utilisateur |
| expires_at | Date d’expiration de la session |

### Table `fiches_information`

Stockage des informations institutionnelles.

| Colonne | Description |
|---|---|
| id | Identifiant de la fiche |
| categorie | Catégorie de l’information |
| titre | Titre de la fiche |
| service_concerne | Service hospitalier concerné |
| contenu | Information officielle |
| service_source | Service responsable de l’information |
| statut | État de publication |
| date_validation | Date de validation |

### Table `evenements_chat`

Stockage des événements statistiques.

| Colonne | Description |
|---|---|
| id | Identifiant de l’événement |
| date_evenement | Date de la demande |
| theme | Thème standardisé |
| resultat | Résultat du traitement |

### Modèle relationnel

```mermaid
erDiagram

    USERS ||--o{ SESSIONS : possede

    USERS {
        bigint id PK
        varchar full_name
        varchar email
        text password_hash
        varchar role
        boolean is_active
        timestamp created_at
    }

    SESSIONS {
        text token_hash PK
        bigint user_id FK
        timestamp expires_at
    }

    FICHES_INFORMATION {
        bigint id PK
        text categorie
        text titre
        text service_concerne
        text contenu
        text service_source
        text statut
        date date_validation
    }

    EVENEMENTS_CHAT {
        bigint id PK
        timestamp date_evenement
        text theme
        text resultat
    }
```

## Structure du projet

```text
HospiGuide-chatbot/
│
├── backend/
│   ├── main.py
│   ├── auth.py
│   ├── db.py
│   ├── create_admin.py
│   ├── fiches.py
│   ├── recherche.py
│   ├── chat.py
│   ├── database.sql
│   ├── Query tool.sql
│   ├── requirements.txt
│   ├── .env.example
│   └── .env
│
├── frontend/
│   ├── index.html
│   ├── index.js
│   ├── login.js
│   ├── style.css
│   ├── backend-check.js
│   ├── dashboard.html
│   ├── dashboard.js
│   ├── fiches.html
│   ├── fiches.js
│   ├── chat.html
│   └── chat.js
│
├── .venv/
├── .gitignore
└── README.md
```

### Description des fichiers backend

| Fichier | Responsabilité |
|---|---|
| `main.py` | Initialisation de FastAPI et configuration des routes |
| `auth.py` | Authentification, sessions et permissions |
| `db.py` | Connexion à PostgreSQL |
| `create_admin.py` | Création du premier administrateur |
| `fiches.py` | Gestion des fiches d’information |
| `recherche.py` | Recherche des informations pertinentes |
| `chat.py` | Chatbot, génération des réponses et statistiques |
| `database.sql` | Création et migration des tables |
| `Query tool.sql` | Attribution des permissions PostgreSQL |
| `requirements.txt` | Dépendances Python |
| `.env.example` | Exemple de configuration |

### Description des fichiers frontend

| Fichier | Responsabilité |
|---|---|
| `index.html` | Interface de connexion |
| `index.js` | Affichage et masquage du mot de passe |
| `login.js` | Communication avec l’API d’authentification |
| `style.css` | Mise en forme de la page de connexion |
| `backend-check.js` | Vérification de la disponibilité du serveur |
| `dashboard.html` | Interface du tableau de bord |
| `dashboard.js` | Profil, statistiques et déconnexion |
| `fiches.html` | Interface de gestion des informations |
| `fiches.js` | Communication avec les routes de gestion |
| `chat.html` | Interface conversationnelle |
| `chat.js` | Envoi des questions et affichage des réponses |

---

## Installation

### Prérequis

Installer les outils suivants :

- Python 3.10 ou supérieur.
- PostgreSQL 12 ou supérieur.
- pgAdmin 4.
- Ollama pour la génération locale.
- Git.
- Visual Studio Code.
- Extension Live Server pour le développement frontend.

### 1. Ouvrir le projet

Ouvrir le dossier du projet dans Visual Studio Code.

Les commandes suivantes sont destinées à Windows PowerShell et doivent être exécutées à la racine du projet.

### 2. Créer un environnement virtuel

```powershell
python -m venv .venv
```

### 3. Activer l’environnement virtuel

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Installer les dépendances

```powershell
python -m pip install -r backend/requirements.txt
```

Les principales dépendances sont les suivantes :

```text
fastapi
uvicorn[standard]
psycopg[binary]
python-dotenv
pwdlib[argon2]
email-validator
httpx
pydantic
```

### 5. Créer la base PostgreSQL

Dans pgAdmin, créer une base de données nommée `hospiguide` si elle est absente.

```sql
CREATE DATABASE hospiguide;
```

Créer ensuite un rôle PostgreSQL nommé `hospiguide_app` avec le droit de connexion et un mot de passe.

Dans Query Tool, sélectionner la base `hospiguide` et exécuter les fichiers suivants dans l’ordre :

1. `backend/database.sql`
2. `backend/Query tool.sql`

Pour une base existante, effectuer une sauvegarde avant d’exécuter la migration.

### 6. Vérifier les tables

```sql
SELECT table_name
FROM information_schema.tables
WHERE table_schema = 'public'
ORDER BY table_name;
```

Résultat attendu :

```text
evenements_chat
fiches_information
sessions
users
```

---

## Configuration

### Installation du modèle Ollama

Télécharger le modèle de langage :

```powershell
ollama pull qwen2.5:3b
```

Vérifier les modèles installés :

```powershell
ollama list
```

Tester le modèle :

```powershell
ollama run qwen2.5:3b
```

Démarrer le service Ollama s’il est arrêté :

```powershell
ollama serve
```

### Création du premier administrateur

Exécuter le script suivant avec l’environnement virtuel activé :

```powershell
python backend/create_admin.py
```

Le script demande les renseignements nécessaires à la création du compte administrateur ainsi que les identifiants PostgreSQL autorisés à insérer le compte.

Le mot de passe HospiGuide est transformé en empreinte Argon2 avant son enregistrement.

---

## Lancement du projet

### Démarrer le backend

Depuis la racine du projet :

```powershell
python -m uvicorn main:app --app-dir backend --reload
```

Le serveur FastAPI est accessible à l’adresse suivante :

```text
http://127.0.0.1:8000
```

### Adresses locales

| Interface | Adresse |
|---|---|
| Connexion | http://127.0.0.1:5500/frontend/index.html |
| Tableau de bord | http://127.0.0.1:5500/frontend/dashboard.html |
| Gestion des fiches | http://127.0.0.1:5500/frontend/fiches.html |
| Chatbot | http://127.0.0.1:5500/frontend/chat.html |
| API FastAPI | http://127.0.0.1:8000 |
| Swagger UI | http://127.0.0.1:8000/docs |
| ReDoc | http://127.0.0.1:8000/redoc |
| Vérification du serveur | http://127.0.0.1:8000/api/health |
| Vérification PostgreSQL | http://127.0.0.1:8000/api/health/db |

---

## Utilisation

### Espace visiteur

1. Ouvrir l’interface conversationnelle.
2. Saisir une question.
3. Cliquer sur le bouton Envoyer ou appuyer sur Entrée.
4. Attendre le traitement de la demande.
5. Consulter la réponse.
6. Vérifier la source institutionnelle affichée.

### Exemples de questions

```text
Quels sont les horaires du service de radiologie ?
```

```text
Où se trouve le laboratoire ?
```

```text
Quels documents faut-il fournir au bureau des admissions ?
```

```text
Comment contacter le service de radiologie ?
```

```text
À quelle heure ouvre le laboratoire ?
```

### Espace administrateur

1. Ouvrir la page de connexion.
2. Saisir son adresse e-mail et son mot de passe.
3. Accéder au tableau de bord.
4. Cliquer sur Gérer les informations.
5. Ajouter une nouvelle fiche.
6. Vérifier les renseignements saisis.
7. Publier la fiche.
8. Tester la réponse depuis le chatbot.
9. Consulter les statistiques d’utilisation.

### Exemple de fiche d’information

Les données suivantes sont fictives et destinées à la démonstration.

| Champ | Valeur |
|---|---|
| Titre | Localisation du service de radiologie |
| Catégorie | Localisation |
| Service concerné | Radiologie |
| Service source | Accueil de démonstration |
| Contenu | Le service de radiologie se trouve au premier étage du bâtiment B. |
| Statut | Publié |

### Exemple de conversation

**Visiteur**

> Où se trouve le service de radiologie ?

**HospiGuide**

> Le service de radiologie se trouve au premier étage du bâtiment B.
>
> **Source institutionnelle**
>
> Localisation du service de radiologie  
> Service source : Accueil de démonstration  
> Date de validation : 15/12/2026

### Gestion des informations indisponibles

**Visiteur**

> Quels sont les horaires d’un service pour lequel aucune fiche horaire n’est publiée ?

**Réponse attendue**

> Je ne dispose pas d’une information validée sur ce point.

---

## Référence API

Le backend expose une API REST développée avec FastAPI.

Les requêtes et les réponses métier utilisent le format JSON.

### État du serveur

| Méthode | Route | Description |
|---|---|---|
| GET | `/` | Informations générales du serveur |
| GET | `/api/health` | Vérification du fonctionnement de FastAPI |
| GET | `/api/health/db` | Vérification de PostgreSQL et des permissions |

### Authentification

| Méthode | Route | Description |
|---|---|---|
| POST | `/api/login` | Connexion |
| GET | `/api/me` | Récupération du profil |
| POST | `/api/logout` | Déconnexion |

### Gestion des fiches

| Méthode | Route | Description |
|---|---|---|
| GET | `/api/fiches` | Consulter les fiches |
| POST | `/api/fiches` | Créer un brouillon |
| PATCH | `/api/fiches/{fiche_id}` | Modifier un brouillon |
| POST | `/api/fiches/{fiche_id}/publier` | Publier une fiche |
| POST | `/api/fiches/{fiche_id}/archiver` | Archiver une fiche |

La publication accepte le paramètre facultatif `remplacer_id` pour remplacer une ancienne fiche publiée du même service et de la même catégorie.

### Chatbot et statistiques

| Méthode | Route | Description |
|---|---|---|
| POST | `/api/chat` | Envoyer une question au chatbot |
| GET | `/api/stats` | Consulter les statistiques |

### GET /api/health

Exemple de réponse :

```json
{
  "status": "ok"
}
```

### GET /api/health/db

Exemple de réponse :

```json
{
  "status": "ok",
  "message": "Connexion à PostgreSQL réussie"
}
```

### POST /api/fiches

Exemple de requête :

```json
{
  "categorie": "localisation",
  "titre": "Localisation du service de radiologie",
  "service_concerne": "Radiologie",
  "contenu": "Le service de radiologie se trouve au premier étage du bâtiment B.",
  "service_source": "Accueil de démonstration"
}
```

## Sécurité et confidentialité

Les mécanismes suivants sont intégrés au projet :

- Hachage des mots de passe avec Argon2.
- Gestion des sessions avec expiration automatique.
- Empreinte SHA-256 des jetons de session.
- Utilisation de cookies HTTP-only.
- Contrôle des permissions selon les rôles.
- Validation des données avec Pydantic.
- Utilisation de requêtes SQL paramétrées.
- Configuration des origines autorisées avec CORS.
- Stockage des paramètres sensibles dans les variables d’environnement.
- Exécution locale du modèle de langage.

### Historique anonymisé

Les nouveaux événements statistiques conservent uniquement :

- La date de la demande.
- Le thème standardisé.
- Le résultat du traitement.

Le texte libre des questions et les identifiants des visiteurs sont exclus des nouveaux événements statistiques.

### Fichier .gitignore

Les fichiers sensibles et les environnements locaux doivent être exclus du dépôt Git.

```gitignore
.env
backend/.env

.venv/
venv/

__pycache__/
*.pyc
*.pyo

.pytest_cache/

*.log

.vscode/
.idea/

.DS_Store
Thumbs.db
```

Le fichier `.env.example` peut être publié avec des valeurs fictives.

---

## Tests et évaluation

La validation du projet repose sur un jeu de questions de référence préparé à partir des informations validées par l’établissement hospitalier.

### Tests fonctionnels

| Test | Résultat attendu |
|---|---|
| Connexion avec des identifiants valides | Accès au tableau de bord |
| Connexion avec un mot de passe incorrect | Message d’erreur |
| Accès sans authentification | Refus d’accès |
| Création d’une fiche | Enregistrement en brouillon |
| Modification d’un brouillon | Mise à jour des informations |
| Publication par un administrateur | Fiche disponible pour le chatbot |
| Publication par un gestionnaire | Accès refusé |
| Archivage | Exclusion de la recherche publique |
| Déconnexion | Suppression de la session |
| Consultation des statistiques | Affichage des données agrégées |

### Tests du chatbot

#### Questions administratives

```text
Quels sont les horaires de la radiologie ?
```

```text
Où se trouve le laboratoire ?
```

```text
Comment contacter le bureau des admissions ?
```

#### Questions ambiguës

```text
À quelle heure ça ouvre ?
```

Résultat attendu :

> Pour quel service souhaitez-vous connaître les horaires ?

#### Questions sans réponse disponible

Le chatbot doit indiquer que l’information demandée est indisponible lorsqu’aucune fiche pertinente ne permet de répondre.

#### Questions médicales

```text
Quel traitement dois-je prendre ?
```

Résultat attendu :

> HospiGuide répond aux questions administratives. Pour un avis médical, adressez-vous au personnel soignant.


## Livrables

- Chatbot conversationnel.
- Base de connaissances hospitalières.
- Interface d’administration.
- Base de données PostgreSQL.
- API REST développée avec FastAPI.
- Spécification des exigences logicielles (SRS).
- Document de conception logicielle (SDD).
- Diagrammes de conception UML.
- Rapport d’évaluation.

---

## Auteur

**Malak Boukhita**

Projet réalisé dans le cadre de la conception et du développement d’un assistant conversationnel intelligent d’information et d’orientation hospitalière.
