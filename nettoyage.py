# ============================================================
# nettoyage.py  —  ÉTAPE 2 : nettoyer et contrôler les données
# On met les données dans un tableau pandas (un "DataFrame",
# comme une feuille Excel), on corrige ce qui cloche et on
# affiche un petit rapport sur la qualité.
# ============================================================

import pandas as pd

# Les colonnes qui contiennent des prix
COLONNES_PRIX = ["prix_moyen", "prix_bas", "tendance",
                 "moyenne_1j", "moyenne_7j", "moyenne_30j"]


def nettoyer(liste_cartes):
    """Transforme la liste de cartes en tableau propre.
    Renvoie le tableau nettoyé."""
    tableau = pd.DataFrame(liste_cartes)
    nb_depart = len(tableau)

    if nb_depart == 0:
        print("⚠ Aucune donnée à nettoyer.")
        return tableau

    # 1) Supprimer les doublons (la même carte récupérée 2 fois)
    tableau = tableau.drop_duplicates(subset="id_carte")
    nb_doublons = nb_depart - len(tableau)

    # 2) Forcer les prix à être des nombres.
    #    errors="coerce" : si une valeur n'est pas un nombre, elle devient vide (NaN)
    for colonne in COLONNES_PRIX:
        tableau[colonne] = pd.to_numeric(tableau[colonne], errors="coerce")

    # 3) Un prix négatif ou égal à 0 n'a pas de sens → on le vide
    nb_prix_bizarres = 0
    for colonne in COLONNES_PRIX:
        masque_bizarre = tableau[colonne] <= 0
        nb_prix_bizarres += masque_bizarre.sum()
        tableau.loc[masque_bizarre, colonne] = None

    # 4) Enlever les cartes qui n'ont AUCUN prix (inutiles pour l'analyse)
    avant = len(tableau)
    tableau = tableau.dropna(subset=COLONNES_PRIX, how="all")
    nb_sans_prix = avant - len(tableau)

    # 5) La date du prix : on garde juste le jour (sans l'heure).
    #    C'est le jour où Cardmarket a calculé le prix (en général hier).
    tableau["date_prix"] = pd.to_datetime(
        tableau["date_maj_prix"], errors="coerce", utc=True
    ).dt.date

    # Si une carte n'a pas de date, on ne peut pas la ranger dans l'historique
    avant = len(tableau)
    tableau = tableau.dropna(subset=["date_prix"])
    nb_sans_date = avant - len(tableau)

    # 6) Arrondir les prix à 2 chiffres après la virgule (des centimes)
    tableau[COLONNES_PRIX] = tableau[COLONNES_PRIX].round(2)

    # --- Petit rapport qualité, affiché dans la console ---
    print("\n🧹 Rapport de nettoyage")
    print(f"  Cartes reçues          : {nb_depart}")
    print(f"  Doublons supprimés     : {nb_doublons}")
    print(f"  Prix <= 0 vidés        : {nb_prix_bizarres}")
    print(f"  Cartes sans aucun prix : {nb_sans_prix}")
    print(f"  Cartes sans date       : {nb_sans_date}")
    print(f"  ➜ Cartes gardées       : {len(tableau)}")

    return tableau


if __name__ == "__main__":
    # Petit test avec des fausses données pour voir si tout marche
    exemple = [
        {"id_carte": "a", "prix_moyen": 5, "prix_bas": -1, "tendance": 4,
         "moyenne_1j": None, "moyenne_7j": None, "moyenne_30j": None,
         "date_maj_prix": "2026-12-12T12:30:00Z"},
        {"id_carte": "b", "prix_moyen": None, "prix_bas": None, "tendance": None,
         "moyenne_1j": None, "moyenne_7j": None, "moyenne_30j": None,
         "date_maj_prix": None},
    ]
    print(nettoyer(exemple))
