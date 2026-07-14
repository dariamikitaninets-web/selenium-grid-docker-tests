[English](README.md) | [Polski](README_PL.md) | Français

# Tests Selenium Grid avec Docker

Test navigateur automatisé exécuté via **Selenium Remote WebDriver** dans un environnement Selenium Grid conteneurisé avec Chromium et noVNC.

Le projet vérifie que DuckDuckGo retourne des résultats pour une requête configurable. Il montre comment un client Selenium Python exécuté sur la machine hôte peut créer et contrôler une session navigateur à l’intérieur d’un conteneur Docker.

## Objectifs du projet

Ce projet démontre :

- Selenium Remote WebDriver ;
- Selenium Grid exécuté avec Docker ;
- Chromium dans un conteneur Linux ;
- une configuration reproductible avec Docker Compose ;
- les attentes explicites `WebDriverWait` ;
- l’interaction avec les éléments UI et les sélecteurs CSS ;
- une assertion sur les résultats de recherche ;
- la configuration par variables d’environnement ;
- l’observation de la session avec Selenium Grid UI et noVNC ;
- la fermeture fiable de la session avec `driver.quit()` ;
- la journalisation technique ;
- le verrouillage de l’image Docker par digest.

## Scénario testé

Le flux automatisé :

1. Se connecte à Selenium Grid à l’adresse `http://localhost:4444`.
2. Crée une session Chromium distante.
3. Ouvre DuckDuckGo.
4. Localise le champ de recherche.
5. Saisit une requête configurable.
6. Lance la recherche.
7. Attend les éléments de résultat.
8. Compte les résultats retournés.
9. Vérifie qu’au moins un résultat est présent.
10. Ferme la session navigateur distante.

Données par défaut :

```text
Moteur de recherche : DuckDuckGo
Requête : Netology
```

## Technologies et outils

- Python
- Selenium WebDriver
- Selenium Grid
- Chromium
- Docker
- Docker Compose
- noVNC
- Git et GitHub

## Structure du projet

```text
selenium-grid-docker-tests/
├── docs/
│   └── screenshots/
│       ├── selenium-grid-dashboard.png
│       ├── selenium-grid-ready.png
│       └── successful-test-run.png
├── .gitignore
├── docker-compose.yml
├── requirements.txt
├── test_docker.py
├── README.md
├── README_PL.md
└── README_FR.md
```

### Fichiers principaux

- `test_docker.py` — test du navigateur distant, logs, attentes, assertion, configuration par variables d’environnement et fermeture de session.
- `docker-compose.yml` — configuration du conteneur Selenium Grid et Chromium.
- `requirements.txt` — dépendance figée du client Selenium Python.
- `docs/screenshots/` — preuves d’exécution du Grid, de son état prêt et du test réussi.
- `.gitignore` — exclut les environnements virtuels, caches, fichiers d’environnement, données IDE, logs et métadonnées macOS.

## Prérequis

- Docker Desktop ;
- Docker Compose ;
- Python 3.10 ou une version plus récente ;
- accès à Internet pour DuckDuckGo et le téléchargement de l’image Docker.

Le digest actuel a été vérifié sur un Mac Apple Silicon avec un conteneur Linux `aarch64`.

## Installation

Cloner le dépôt :

```bash
git clone https://github.com/dariamikitaninets-web/selenium-grid-docker-tests.git
cd selenium-grid-docker-tests
```

Créer et activer un environnement virtuel :

```bash
python -m venv .venv
source .venv/bin/activate
```

Sous Windows :

```powershell
.venv\Scripts\activate
```

Installer la dépendance Python :

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Démarrer Selenium Grid

Valider la configuration Compose :

```bash
docker compose config
```

Démarrer le conteneur :

```bash
docker compose up -d
```

Vérifier son statut :

```bash
docker compose ps
```

Vérifier que Selenium Grid est prêt :

```bash
curl -sS http://localhost:4444/status | python3 -m json.tool
```

La réponse doit contenir :

```json
"ready": true
```

## Exécuter le test

Exécution standard :

```bash
python test_docker.py
```

Sortie attendue :

```text
INFO - Connecting to Selenium Grid: http://localhost:4444
INFO - Search query: Netology
INFO - Search results found: 10
INFO - Remote browser session closed
```

Le nombre exact peut évoluer, car DuckDuckGo est un service externe. L’assertion exige au moins un résultat.

## Observer la session navigateur

Interface Selenium Grid :

```text
http://localhost:4444/ui/
```

noVNC :

```text
http://localhost:7900/?autoconnect=1&resize=scale
```

Exécution avec pause optionnelle :

```bash
PAUSE_BEFORE_QUIT=true python test_docker.py
```

Le script attendra la touche Entrée avant d’appeler `driver.quit()`.

## Configuration

Le test accepte les variables d’environnement suivantes.

| Variable | Valeur par défaut | Utilisation |
|---|---|---|
| `SELENIUM_HOST` | `localhost` | Hôte Selenium Grid |
| `SELENIUM_PORT` | `4444` | Port Selenium Grid |
| `SEARCH_URL` | `https://duckduckgo.com/` | Page de recherche testée |
| `SEARCH_QUERY` | `Netology` | Requête |
| `PAUSE_BEFORE_QUIT` | `false` | Maintenir la session jusqu’à Entrée |

Exemple avec une autre requête :

```bash
SEARCH_QUERY="software testing" python test_docker.py
```

Exemple avec un autre hôte Selenium :

```bash
SELENIUM_HOST="192.168.1.10" python test_docker.py
```

## Arrêter l’environnement

```bash
docker compose down
```

## Configuration Docker

Compose expose :

| Port | Utilisation |
|---|---|
| `4444` | Selenium Grid et Remote WebDriver |
| `7900` | aperçu navigateur noVNC |

Le conteneur reçoit `2 Go` de mémoire partagée afin de limiter l’instabilité de Chromium liée à un `/dev/shm` trop petit.

L’image est verrouillée par digest au lieu d’utiliser le tag mutable `latest`. Cela conserve exactement l’image vérifiée pendant la préparation du projet.

## Preuves d’exécution

### Tableau de bord Selenium Grid

![Tableau de bord Selenium Grid](docs/screenshots/selenium-grid-dashboard.png)

### Selenium Grid prêt

![Selenium Grid prêt](docs/screenshots/selenium-grid-ready.png)

### Exécution automatisée réussie

![Test réussi](docs/screenshots/successful-test-run.png)

## Validation réalisée

Le projet a été vérifié avec :

- un conteneur Selenium Grid en cours d’exécution ;
- une réponse contenant `"ready": true` ;
- une session Chromium visible dans Grid UI et noVNC ;
- plusieurs exécutions réussies ;
- dix éléments de résultat pendant les exécutions documentées ;
- la fermeture automatique de la session ;
- le mode pause optionnel ;
- une requête configurable.

## Compétences démontrées

- préparation d’un environnement de test navigateur conteneurisé ;
- configuration Docker Compose ;
- administration de Selenium Grid ;
- utilisation de Remote WebDriver ;
- synchronisation par attentes explicites ;
- sélecteurs CSS ;
- conception d’assertions ;
- configuration par variables d’environnement ;
- diagnostic technique ;
- inspection d’image Docker et verrouillage par digest ;
- collecte de preuves d’exécution ;
- gestion des forks et des remotes Git.

## Limites actuelles

- le projet contient actuellement un seul scénario de recherche ;
- il dépend de la disponibilité et de la structure de DuckDuckGo ;
- le sélecteur `article[data-nrn='result']` peut nécessiter une maintenance ;
- aucun workflow GitHub Actions n’est encore inclus ;
- l’état prêt du Grid est contrôlé manuellement ;
- le digest a été vérifié sur Apple Silicon et doit être revérifié sur d’autres architectures ;
- l’exécution actuelle est un script autonome et non une suite pytest complète.

## Évolutions possibles

- healthcheck Docker et attente automatique ;
- conversion vers pytest avec fixtures ;
- GitHub Actions ;
- capture d’écran et code source de la page après échec ;
- requêtes paramétrées ;
- scénarios négatifs et requête vide ;
- rapports de tests ;
- nodes multi-navigateurs ;
- sessions parallèles ;
- Page Object Model ;
- client de test Python conteneurisé.

## Origine du projet et contribution

Ce dépôt est un fork du projet de démarrage créé par **Anatoly Slabodenyuk** :

```text
https://github.com/AnatolySlabodenyuk/autotest_docker
```

La source originale reste visible grâce à la relation de fork GitHub et au remote `upstream`.

Extensions de portfolio réalisées dans ce fork :

- configuration Docker Compose reproductible ;
- verrouillage de l’image Selenium par digest ;
- configuration de l’hôte, du port, de l’URL et de la requête par variables d’environnement ;
- commentaires et logs en anglais ;
- mode d’observation noVNC optionnel ;
- fermeture garantie de la session distante ;
- délai d’attente explicite augmenté ;
- preuves d’exécution ;
- `.gitignore` étendu ;
- documentation professionnelle en trois langues.

## Auteure

**Daria Mikitaninets**

Projet de portfolio QA consacré à Selenium Grid, à l’automatisation navigateur avec Docker, à Remote WebDriver et aux environnements de test reproductibles.
