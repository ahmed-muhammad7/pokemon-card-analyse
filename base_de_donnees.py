# ============================================================
# base_de_donnees.py  —  ÉTAPE 3 : stocker l'historique
# On envoie le tableau nettoyé dans PostgreSQL (hébergé chez
# Supabase). L'adresse de la base est SECRÈTE : elle est lue
# depuis une variable d'environnement, jamais écrite ici.
# ============================================================

import os
import psycopg2
from psycopg2.extras import execute_values


def se_connecter():
    """Ouvre une connexion à la base PostgreSQL.
    L'adresse complète (avec le mot de passe) est dans DATABASE_URL."""
    adresse_base = os.environ.get("DATABASE_URL")
    if not adresse_base:
        raise RuntimeError(
            "DATABASE_URL est vide. Mets-la dans ton fichier .env "
            "(en local) ou dans les secrets GitHub."
        )
    return psycopg2.connect(adresse_base)


def en_valeur_sql(valeur):
    """pandas met NaN pour les cases vides, mais PostgreSQL veut NULL.
    En Python, NULL s'écrit None : on fait la conversion ici."""
    if valeur is None or valeur != valeur:  # NaN est le seul nombre différent de lui-même
        return None
    return valeur


def enregistrer(tableau):
    """Enregistre les cartes et leurs prix du jour dans la base."""
    if tableau.empty:
        print("⚠ Rien à enregistrer.")
        return

    # On prépare les lignes pour la table "cartes"
    lignes_cartes = [
        (l.id_carte, l.nom, l.numero, l.id_extension,
         l.nom_extension, l.rarete, l.image)
        for l in tableau.itertuples()
    ]

    # On prépare les lignes pour la table "prix_quotidiens"
    lignes_prix = [
        (l.id_carte, l.date_prix,
         en_valeur_sql(l.prix_moyen), en_valeur_sql(l.prix_bas),
         en_valeur_sql(l.tendance), en_valeur_sql(l.moyenne_1j),
         en_valeur_sql(l.moyenne_7j), en_valeur_sql(l.moyenne_30j))
        for l in tableau.itertuples()
    ]

    connexion = se_connecter()
    try:
        # "with connexion" = si une erreur arrive, rien n'est enregistré
        # à moitié (tout ou rien). Sinon tout est validé à la fin.
        with connexion:
            with connexion.cursor() as curseur:
                # 1) Les cartes : si elle existe déjà, on met à jour ses infos
                execute_values(curseur, """
                    INSERT INTO cartes (id_carte, nom, numero, id_extension,
                                        nom_extension, rarete, image)
                    VALUES %s
                    ON CONFLICT (id_carte) DO UPDATE SET
                        nom = EXCLUDED.nom,
                        rarete = EXCLUDED.rarete,
                        image = EXCLUDED.image
                """, lignes_cartes)

                # 2) Les prix : si on a déjà le prix de ce jour, on le remplace
                execute_values(curseur, """
                    INSERT INTO prix_quotidiens (id_carte, date_prix, prix_moyen,
                        prix_bas, tendance, moyenne_1j, moyenne_7j, moyenne_30j)
                    VALUES %s
                    ON CONFLICT (id_carte, date_prix) DO UPDATE SET
                        prix_moyen = EXCLUDED.prix_moyen,
                        prix_bas = EXCLUDED.prix_bas,
                        tendance = EXCLUDED.tendance,
                        moyenne_1j = EXCLUDED.moyenne_1j,
                        moyenne_7j = EXCLUDED.moyenne_7j,
                        moyenne_30j = EXCLUDED.moyenne_30j,
                        date_collecte = NOW()
                """, lignes_prix)
    finally:
        connexion.close()  # on ferme toujours la connexion, même en cas d'erreur

    print(f"\n💾 Base mise à jour : {len(lignes_prix)} prix enregistrés")
