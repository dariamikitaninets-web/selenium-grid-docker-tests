[English](README.md) | Polski | [Français](README_FR.md)

# Testy Selenium Grid w Dockerze

Zautomatyzowany test przeglądarkowy wykonywany przez **Selenium Remote WebDriver** w skonteneryzowanym środowisku Selenium Grid z Chromium i noVNC.

Projekt sprawdza, czy DuckDuckGo zwraca wyniki dla konfigurowalnego zapytania. Pokazuje, jak klient Selenium w Pythonie uruchomiony na komputerze hosta tworzy i kontroluje sesję przeglądarki działającej wewnątrz kontenera Docker.

## Cele projektu

Projekt prezentuje:

- Selenium Remote WebDriver;
- Selenium Grid uruchomiony w Dockerze;
- Chromium działające w kontenerze Linux;
- powtarzalną konfigurację przez Docker Compose;
- jawne oczekiwania `WebDriverWait`;
- interakcję z elementami UI i selektory CSS;
- asercję obecności wyników wyszukiwania;
- konfigurację przez zmienne środowiskowe;
- obserwację sesji przez Selenium Grid UI i noVNC;
- niezawodne zamykanie sesji przez `driver.quit()`;
- logowanie techniczne;
- przypięcie obrazu Docker przez digest.

## Testowany scenariusz

Automatyczny przepływ:

1. Łączy się z Selenium Grid pod `http://localhost:4444`.
2. Tworzy zdalną sesję Chromium.
3. Otwiera DuckDuckGo.
4. Wyszukuje pole wyszukiwania.
5. Wprowadza konfigurowalne zapytanie.
6. Wysyła wyszukiwanie.
7. Oczekuje na elementy wyników.
8. Zlicza otrzymane wyniki.
9. Sprawdza, czy istnieje co najmniej jeden wynik.
10. Zamyka zdalną sesję przeglądarki.

Domyślne dane:

```text
Wyszukiwarka: DuckDuckGo
Zapytanie: Netology
```

## Technologie i narzędzia

- Python
- Selenium WebDriver
- Selenium Grid
- Chromium
- Docker
- Docker Compose
- noVNC
- Git i GitHub

## Struktura projektu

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

### Najważniejsze pliki

- `test_docker.py` — test zdalnej przeglądarki, logowanie, oczekiwania, asercja, konfiguracja przez zmienne środowiskowe i zamykanie sesji.
- `docker-compose.yml` — konfiguracja kontenera Selenium Grid i Chromium.
- `requirements.txt` — przypięta zależność klienta Selenium dla Pythona.
- `docs/screenshots/` — dowody uruchomienia Grid, gotowości środowiska i poprawnego testu.
- `.gitignore` — wyklucza środowiska wirtualne, cache, pliki środowiskowe, ustawienia IDE, logi i metadane macOS.

## Wymagania

- Docker Desktop;
- Docker Compose;
- Python 3.10 lub nowszy;
- dostęp do internetu dla DuckDuckGo i pobrania obrazu Docker.

Aktualny digest obrazu został zweryfikowany na Macu z Apple Silicon w kontenerze Linux `aarch64`.

## Instalacja

Sklonuj repozytorium:

```bash
git clone https://github.com/dariamikitaninets-web/selenium-grid-docker-tests.git
cd selenium-grid-docker-tests
```

Utwórz i aktywuj środowisko wirtualne:

```bash
python -m venv .venv
source .venv/bin/activate
```

W systemie Windows:

```powershell
.venv\Scripts\activate
```

Zainstaluj zależność:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Uruchomienie Selenium Grid

Sprawdź konfigurację Compose:

```bash
docker compose config
```

Uruchom kontener:

```bash
docker compose up -d
```

Sprawdź status:

```bash
docker compose ps
```

Zweryfikuj gotowość Selenium Grid:

```bash
curl -sS http://localhost:4444/status | python3 -m json.tool
```

Odpowiedź powinna zawierać:

```json
"ready": true
```

## Uruchomienie testu

Standardowe wykonanie:

```bash
python test_docker.py
```

Oczekiwane logi:

```text
INFO - Connecting to Selenium Grid: http://localhost:4444
INFO - Search query: Netology
INFO - Search results found: 10
INFO - Remote browser session closed
```

Dokładna liczba wyników może się zmienić, ponieważ DuckDuckGo jest zewnętrznym serwisem. Asercja wymaga co najmniej jednego wyniku.

## Obserwacja sesji przeglądarki

Selenium Grid UI:

```text
http://localhost:4444/ui/
```

noVNC:

```text
http://localhost:7900/?autoconnect=1&resize=scale
```

Uruchomienie z opcjonalną pauzą:

```bash
PAUSE_BEFORE_QUIT=true python test_docker.py
```

Skrypt będzie oczekiwał na Enter przed wykonaniem `driver.quit()`.

## Konfiguracja

Test obsługuje poniższe zmienne środowiskowe.

| Zmienna | Domyślna wartość | Zastosowanie |
|---|---|---|
| `SELENIUM_HOST` | `localhost` | Host Selenium Grid |
| `SELENIUM_PORT` | `4444` | Port Selenium Grid |
| `SEARCH_URL` | `https://duckduckgo.com/` | Testowana strona wyszukiwarki |
| `SEARCH_QUERY` | `Netology` | Wyszukiwana fraza |
| `PAUSE_BEFORE_QUIT` | `false` | Pozostawienie sesji do naciśnięcia Enter |

Przykład innej frazy:

```bash
SEARCH_QUERY="software testing" python test_docker.py
```

Przykład innego hosta Selenium:

```bash
SELENIUM_HOST="192.168.1.10" python test_docker.py
```

## Zatrzymanie środowiska

```bash
docker compose down
```

## Konfiguracja Dockera

Compose udostępnia:

| Port | Zastosowanie |
|---|---|
| `4444` | Selenium Grid i Remote WebDriver |
| `7900` | podgląd przeglądarki przez noVNC |

Kontener otrzymuje `2 GB` pamięci współdzielonej, aby ograniczyć niestabilność Chromium wynikającą z małego `/dev/shm`.

Obraz został przypięty przez digest zamiast zmiennego tagu `latest`. Pozwala to zachować dokładnie ten obraz, który został zweryfikowany podczas przygotowania projektu.

## Dowody wykonania

### Panel Selenium Grid

![Panel Selenium Grid](docs/screenshots/selenium-grid-dashboard.png)

### Gotowość Selenium Grid

![Selenium Grid gotowy](docs/screenshots/selenium-grid-ready.png)

### Poprawne wykonanie testu

![Poprawne wykonanie testu](docs/screenshots/successful-test-run.png)

## Przeprowadzona walidacja

Projekt został zweryfikowany przez:

- uruchomienie kontenera Selenium Grid;
- odpowiedź gotowości z `"ready": true`;
- zdalną sesję Chromium widoczną w Grid UI i noVNC;
- powtarzalne poprawne wykonanie wyszukiwania;
- dziesięć elementów wyników podczas udokumentowanych uruchomień;
- automatyczne zamknięcie sesji;
- opcjonalny tryb pauzy;
- konfigurowalne zapytanie.

## Zaprezentowane umiejętności

- przygotowanie skonteneryzowanego środowiska testowego;
- konfiguracja Docker Compose;
- obsługa Selenium Grid;
- użycie Remote WebDriver;
- synchronizacja przez jawne oczekiwania;
- stosowanie selektorów CSS;
- projektowanie asercji;
- konfiguracja przez zmienne środowiskowe;
- troubleshooting techniczny;
- inspekcja obrazu i przypięcie digestu;
- zbieranie dowodów wykonania;
- zarządzanie forkami i zdalnymi repozytoriami Git.

## Aktualne ograniczenia

- projekt zawiera obecnie jeden scenariusz wyszukiwania;
- zależy od dostępności i struktury DuckDuckGo;
- selektor `article[data-nrn='result']` może wymagać aktualizacji po zmianach zewnętrznego UI;
- nie ma jeszcze workflow GitHub Actions;
- gotowość Grid jest sprawdzana ręcznie przed testem;
- digest został zweryfikowany na Apple Silicon i powinien zostać ponownie sprawdzony na innych architekturach;
- aktualne wykonanie jest samodzielnym skryptem, a nie pełnym zestawem pytest.

## Możliwe rozszerzenia

- healthcheck Dockera i automatyczne oczekiwanie na gotowość;
- przejście na pytest i fixture;
- GitHub Actions;
- screenshot oraz źródło strony po błędzie;
- parametryzowane zapytania;
- scenariusze negatywne i puste zapytanie;
- raporty testowe;
- node’y dla wielu przeglądarek;
- sesje równoległe;
- Page Object Model;
- kontener dla klienta testowego Python.

## Pochodzenie projektu i własny wkład

Repozytorium jest forkiem kursowego projektu startowego przygotowanego przez **Anatoly’ego Slabodenyuka**:

```text
https://github.com/AnatolySlabodenyuk/autotest_docker
```

Oryginalne źródło pozostaje widoczne przez relację forka GitHub oraz remote `upstream`.

Rozszerzenia portfolio wykonane w tym forku:

- powtarzalna konfiguracja Docker Compose;
- przypięcie obrazu Selenium przez digest;
- konfiguracja hosta, portu, URL i zapytania przez zmienne środowiskowe;
- angielskie komentarze i logi;
- opcjonalny tryb obserwacji przez noVNC;
- gwarantowane zamknięcie sesji zdalnej;
- zwiększony timeout jawnego oczekiwania;
- dowody wykonania;
- rozszerzony `.gitignore`;
- profesjonalna dokumentacja w trzech językach.

## Autor

**Daria Mikitaninets**

Projekt portfolio QA poświęcony Selenium Grid, automatyzacji przeglądarkowej w Dockerze, Remote WebDriver i powtarzalnym środowiskom testowym.
