-- ============================================================
-- creation_tables.sql  —  ÉTAPE 3 : la structure de la base
-- À lancer UNE SEULE FOIS dans Supabase (menu "SQL Editor").
-- ============================================================

-- Table 1 : les cartes (ce qui ne change pas d'un jour à l'autre)
CREATE TABLE IF NOT EXISTS cartes (
    id_carte       TEXT PRIMARY KEY,   -- ex : "sv03.5-151"
    nom            TEXT NOT NULL,      -- ex : "Mew-ex"
    numero         TEXT,               -- numéro dans l'extension, ex : "151"
    id_extension   TEXT NOT NULL,      -- ex : "sv03.5"
    nom_extension  TEXT,               -- ex : "151"
    rarete         TEXT,               -- ex : "Double rare"
    image          TEXT                -- lien vers l'image de la carte
);

-- Table 2 : l'historique des prix (une ligne par carte et par jour)
CREATE TABLE IF NOT EXISTS prix_quotidiens (
    id_carte       TEXT NOT NULL REFERENCES cartes(id_carte),
    date_prix      DATE NOT NULL,      -- le jour du prix Cardmarket
    prix_moyen     NUMERIC(10, 2),
    prix_bas       NUMERIC(10, 2),
    tendance       NUMERIC(10, 2),
    moyenne_1j     NUMERIC(10, 2),
    moyenne_7j     NUMERIC(10, 2),
    moyenne_30j    NUMERIC(10, 2),
    date_collecte  TIMESTAMPTZ DEFAULT NOW(),  -- quand NOTRE script a tourné

    -- Une carte ne peut avoir qu'UN prix par jour :
    -- si le script tourne 2 fois le même jour, pas de doublon.
    PRIMARY KEY (id_carte, date_prix)
);

-- Index pour accélérer les recherches par date (utile pour l'analyse)
CREATE INDEX IF NOT EXISTS idx_prix_date ON prix_quotidiens (date_prix);
