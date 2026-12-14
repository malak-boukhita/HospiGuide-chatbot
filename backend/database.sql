CREATE TABLE IF NOT EXISTS public.users (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    full_name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    role TEXT NOT NULL DEFAULT 'administrateur',
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS public.sessions (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    user_id BIGINT NOT NULL REFERENCES public.users(id) ON DELETE CASCADE,
    token_hash TEXT NOT NULL UNIQUE,
    expires_at TIMESTAMPTZ NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS public.fiches_information (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    categorie TEXT NOT NULL CHECK (categorie IN ('horaires', 'service', 'demarche', 'localisation')),
    titre TEXT NOT NULL,
    service_concerne TEXT NOT NULL,
    contenu TEXT NOT NULL,
    service_source TEXT NOT NULL,
    statut TEXT NOT NULL DEFAULT 'brouillon' CHECK (statut IN ('brouillon', 'publie', 'archive')),
    date_validation DATE
);

CREATE TABLE IF NOT EXISTS public.evenements_chat (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    date_evenement TIMESTAMPTZ NOT NULL DEFAULT now(),
    theme TEXT NOT NULL,
    resultat TEXT NOT NULL CHECK (resultat IN ('repondu', 'information_absente', 'precision', 'hors_perimetre'))
);