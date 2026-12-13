# ============================================================
# collecte.py  —  ÉTAPE 1 : récupérer les prix
# On demande à l'API TCGdex la liste des cartes de chaque
# extension, puis le prix de chaque carte.
# ============================================================

import time
import requests

from config import (
    URL_API,
    EXTENSIONS_SUIVIES,
    PAUSE_ENTRE_APPELS,
    DELAI_MAX_REPONSE,
    NOMBRE_ESSAIS,
)

# Une "session" garde la connexion ouverte entre les appels :
# c'est plus rapide que d'en ouvrir une nouvelle à chaque fois.
session = requests.Session()


def appeler_api(chemin):
    """Appelle l'API sur un chemin (ex: "/sets/sv03.5") et renvoie
    la réponse sous forme de dictionnaire Python.
    Si ça rate, on réessaie quelques fois avant d'abandonner."""
    url = URL_API + chemin

    for essai in range(1, NOMBRE_ESSAIS + 1):
        try:
            reponse = session.get(url, timeout=DELAI_MAX_REPONSE)
            reponse.raise_for_status()  # lève une erreur si code 404, 500...
            return reponse.json()       # transforme le texte JSON en dictionnaire
        except requests.RequestException as erreur:
            print(f"  ⚠ Essai {essai}/{NOMBRE_ESSAIS} raté pour {url} : {erreur}")
            time.sleep(2 * essai)  # on attend un peu plus à chaque nouvel essai

    # Après tous les essais ratés, on renvoie None (= "rien")
    return None


def recuperer_liste_cartes(id_extension):
    """Renvoie la liste des identifiants de cartes d'une extension.
    Exemple : ["sv03.5-001", "sv03.5-002", ...]"""
    donnees_extension = appeler_api(f"/sets/{id_extension}")

    if donnees_extension is None:
        print(f"  ✗ Impossible de lire l'extension {id_extension}")
        return []

    liste_ids = []
    for carte in donnees_extension.get("cards", []):
        liste_ids.append(carte["id"])
    return liste_ids


def extraire_infos_carte(donnees_carte):
    """Prend la réponse brute de l'API pour UNE carte et garde
    seulement ce qui nous intéresse, dans un dictionnaire simple."""
    extension = donnees_carte.get("set", {})

    # Les prix Cardmarket (en euros) sont rangés dans pricing > cardmarket.
    # Le "or {}" évite un plantage si la carte n'a pas de prix.
    prix = (donnees_carte.get("pricing") or {}).get("cardmarket") or {}

    return {
        "id_carte": donnees_carte.get("id"),
        "nom": donnees_carte.get("name"),
        "numero": donnees_carte.get("localId"),
        "id_extension": extension.get("id"),
        "nom_extension": extension.get("name"),
        "rarete": donnees_carte.get("rarity"),
        "image": donnees_carte.get("image"),
        # --- les prix ---
        "prix_moyen": prix.get("avg"),       # prix moyen de vente
        "prix_bas": prix.get("low"),         # prix le plus bas proposé
        "tendance": prix.get("trend"),       # prix "tendance" calculé par Cardmarket
        "moyenne_1j": prix.get("avg1"),      # moyenne sur 1 jour
        "moyenne_7j": prix.get("avg7"),      # moyenne sur 7 jours
        "moyenne_30j": prix.get("avg30"),    # moyenne sur 30 jours
        "date_maj_prix": prix.get("updated"),  # quand Cardmarket a mis le prix à jour
    }


def collecter_tout():
    """Fait la collecte complète : toutes les cartes de toutes les
    extensions suivies. Renvoie une liste de dictionnaires (1 par carte)."""
    toutes_les_cartes = []

    for id_extension, nom_extension in EXTENSIONS_SUIVIES.items():
        print(f"\n📦 Extension : {nom_extension} ({id_extension})")
        liste_ids = recuperer_liste_cartes(id_extension)
        print(f"  {len(liste_ids)} cartes trouvées")

        for id_carte in liste_ids:
            donnees_carte = appeler_api(f"/cards/{id_carte}")
            if donnees_carte is not None:
                toutes_les_cartes.append(extraire_infos_carte(donnees_carte))
            time.sleep(PAUSE_ENTRE_APPELS)  # petite pause par politesse

    print(f"\n✅ Collecte terminée : {len(toutes_les_cartes)} cartes récupérées")
    return toutes_les_cartes


# Ce bloc ne s'exécute que si on lance CE fichier directement
# (python collecte.py). Pratique pour tester juste cette étape.
if __name__ == "__main__":
    resultat = collecter_tout()
    print(resultat[:3])  # on affiche les 3 premières cartes pour vérifier
