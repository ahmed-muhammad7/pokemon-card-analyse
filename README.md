# Suivi du prix des cartes Pokémon

Pipeline de données automatisé en Python : collecte quotidienne des prix Cardmarket via l'API TCGdex, nettoyage avec pandas, stockage PostgreSQL (Supabase), automatisation GitHub Actions.

**Question :** quelles cartes prennent de la valeur, et lesquelles ont un prix anormal ?

## Les fichiers

| Fichier | Rôle |
|---|---|
| `config.py` | Réglages : extensions suivies, pauses, essais |
| `collecte.py` | Étape 1 : appelle l'API TCGdex |
| `nettoyage.py` | Étape 2 : nettoie et contrôle avec pandas |
| `base_de_donnees.py` | Étape 3 : enregistre dans PostgreSQL |
| `sql/creation_tables.sql` | Création des tables (à lancer une fois) |
| `main.py` | Lance tout dans l'ordre |
| `.github/workflows/collecte_quotidienne.yml` | Étape 4 : lancement automatique chaque jour |

## Installation en local

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt
python main.py                  # sans .env → résultat en CSV dans donnees/
```

## Mise en place de Supabase

1. Créer un projet sur supabase.com.
2. **SQL Editor** → coller le contenu de `sql/creation_tables.sql` → Run.
3. **Connect** → copier l'adresse **Session pooler** (la connexion directe ne marche pas depuis GitHub Actions).
4. Copier `.env.exemple` en `.env` et coller l'adresse (avec ton mot de passe).
5. `python main.py` → les prix arrivent dans la base.

## Automatisation GitHub

1. Pousser le projet sur GitHub (le `.env` est ignoré, c'est voulu).
2. Dépôt → **Settings → Secrets and variables → Actions → New repository secret**
   - Nom : `DATABASE_URL`, valeur : la même adresse que dans `.env`.
3. Onglet **Actions** → « Collecte quotidienne des prix » → **Run workflow** pour tester.
4. Ensuite ça tourne seul tous les jours à 14h17 UTC.

> ⚠ GitHub met en pause les tâches planifiées d'un dépôt sans activité pendant 60 jours : fais un commit de temps en temps.

## Source des données

[TCGdex](https://tcgdex.dev) — API gratuite, prix Cardmarket en euros, mis à jour une fois par jour.
