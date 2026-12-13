# ============================================================
# config.py
# Les réglages du projet, réunis au même endroit.
# Si tu veux changer une extension ou un délai, c'est ici.
# ============================================================

# Adresse de base de l'API TCGdex, en version française ("fr")
URL_API = "https://api.tcgdex.net/v2/fr"

# Les extensions qu'on suit (3 ou 4 au début, pas plus).
# La clé = l'identifiant TCGdex, la valeur = un nom lisible pour nous.
EXTENSIONS_SUIVIES = {
    "sv03.5": "151",
    "sv08.5": "Évolutions Prismatiques",
    "sv04.5": "Destinées de Paldea",
    "sv03": "Flammes Obsidiennes",
}

# Pause (en secondes) entre deux appels à l'API.
# Ça évite de "spammer" le serveur gratuit de TCGdex.
PAUSE_ENTRE_APPELS = 0.2

# Temps max (en secondes) qu'on attend une réponse de l'API
DELAI_MAX_REPONSE = 15

# Nombre d'essais si un appel échoue (problème réseau, serveur lent...)
NOMBRE_ESSAIS = 3
