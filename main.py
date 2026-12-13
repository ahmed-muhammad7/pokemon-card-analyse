# ============================================================
# main.py  —  le chef d'orchestre
# Lance les étapes dans l'ordre : collecte → nettoyage → stockage.
# C'est CE fichier que GitHub Actions lance chaque jour.
#
# Utilisation :  python main.py
# ============================================================

import os
from datetime import date

from dotenv import load_dotenv

from collecte import collecter_tout
from nettoyage import nettoyer
from base_de_donnees import enregistrer


def main():
    # Lit le fichier .env (s'il existe) pour charger DATABASE_URL en local.
    # Sur GitHub, il n'y a pas de .env : la variable vient des secrets.
    load_dotenv()

    cartes = collecter_tout()      # Étape 1
    tableau = nettoyer(cartes)     # Étape 2

    if os.environ.get("DATABASE_URL"):
        enregistrer(tableau)       # Étape 3
    else:
        # Pas de base configurée ? On sauvegarde dans un fichier CSV
        # pour pouvoir quand même vérifier le résultat.
        os.makedirs("donnees", exist_ok=True)
        chemin = f"donnees/prix_{date.today()}.csv"
        tableau.to_csv(chemin, index=False)
        print(f"\n📄 Pas de DATABASE_URL : résultat sauvé dans {chemin}")


if __name__ == "__main__":
    main()
