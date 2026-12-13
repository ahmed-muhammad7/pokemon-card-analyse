# Résumé du projet (mémo pour Claude — à lire en premier)

## Objectif
Pipeline Python : prix cartes Pokémon (API TCGdex, FR, Cardmarket EUR, prix datés de la veille).
Question : quelles cartes prennent de la valeur / lesquelles ont un prix anormal ?
CV : « Pipeline de données automatisé en Python : collecte quotidienne via API, stockage PostgreSQL, détection d'anomalies et tableau de bord. »

## Étapes
1 collecte (requests) ✅ codé | 2 nettoyage (pandas) ✅ | 3 PostgreSQL Supabase ✅ | 4 GitHub Actions ✅
5 analyse (tendances, anomalies) ⏳ | 6 Streamlit/Power BI ⏳ | 7 pytest + README ⏳
Priorité : 1→4 tournent dès maintenant pour avoir 3+ mois d'historique avant avril 2027.

## Règles de code (de l'utilisateur)
- Noms de variables et commentaires en FRANÇAIS, simples, pour un débutant qui connaît juste les bases.
- Code lisible et pédagogique > code compact. Fichiers bien séparés.
- Secrets : DATABASE_URL dans .env (local) et secrets GitHub, jamais dans le code.

## API TCGdex (vérifiée le 13/12/2026)
- `GET https://api.tcgdex.net/v2/fr/sets/{id}` → `cards: [{id, localId, name, image}]` (sans prix)
- `GET https://api.tcgdex.net/v2/fr/cards/{id}` → `name, rarity, localId, image, set{id,name}`,
  `pricing.cardmarket{updated, unit:"EUR", avg, low, trend, avg1, avg7, avg30, *-holo}`
- Cardmarket met à jour vers 12h30 UTC. Une requête par carte (~800/jour).

## Extensions suivies (config.py)
sv03.5 = 151 · sv08.5 = Évolutions Prismatiques · sv04.5 = Destinées de Paldea · sv03 = Flammes Obsidiennes

## Fichiers
config.py · collecte.py · nettoyage.py · base_de_donnees.py · main.py (sans DATABASE_URL → CSV dans donnees/)
sql/creation_tables.sql : tables `cartes` (PK id_carte) et `prix_quotidiens` (PK id_carte+date_prix, upsert)
.github/workflows/collecte_quotidienne.yml : cron 17 14 * * * + bouton manuel, secret DATABASE_URL
Connexion Supabase : utiliser le « Session pooler » (IPv4), pas la connexion directe.

## Prochaines étapes / à faire par l'utilisateur
- Créer projet Supabase, lancer le SQL, mettre DATABASE_URL (.env + secret GitHub), pousser sur GitHub, tester « Run workflow ».
- Ensuite : étape 5 (analyse) quand l'historique a quelques semaines.

## Journal
- 13/12/2026 : étapes 1 à 4 écrites. venv OK (Windows : Set-ExecutionPolicy RemoteSigned fait). Étape 1 testée en local : 862 cartes récupérées. .yml et .env.exemple envoyés à part (à placer à la main). Étape 2 OK : 862 cartes gardées, 0 erreur.
  Supabase : projet « pokemon-card-analyse Project », id kxfhwgoqojwoecfhhvnm, région eu-west-2, RLS activé, accès API auto désactivé. Tables créées par Claude via le connecteur Supabase. .env OK (piège : il manquait « DATABASE_URL= »). Étape 3 OK : 862 prix en base le 13/12. Reste : étape 4 (placer le .yml, push GitHub, secret DATABASE_URL, Run workflow).
