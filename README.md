# Laravel Go + Vue — szablon developerski

Aplikacja używa Laravel Go, Inertii, Vue 3, TypeScript i Tailwind CSS. Środowisko Docker Compose jest przeznaczone do pracy lokalnej.

## Uruchomienie

Wymagany jest Docker Engine z wtyczką Compose. Skopiuj `.env.example` do `.env`, a następnie ustaw w nim identyfikatory swojego użytkownika WSL. Sprawdzisz je komendą `id -u` oraz `id -g`; dla większości nowych instalacji oba wynoszą `1000`:

```dotenv
LOCAL_UID=1000
LOCAL_GID=1000
```

Uruchom kontenery z katalogu projektu:

```bash
docker compose up -d --build
```

Przy pierwszym uruchomieniu pobierane są obrazy i zależności, więc start może potrwać kilka minut. Kontener Go uruchamia migracje podczas startu. Jeżeli `APP_KEY` w `.env` jest pusty, wygeneruj go poleceniem:

```bash
docker compose exec app go run . key:generate
```

Otwórz [aplikację](http://localhost:8000). Porty i dane dostępowe można zmienić w `.env`. Po zmianie ustawień Compose lub UID/GID przebuduj i uruchom kontenery ponownie przez `docker compose up -d --build`.

## Usługi i porty

| Usługa | Domyślny adres | Zadanie |
| --- | --- | --- |
| `app` | http://localhost:8000 | Laravel Go i odpowiedzi Inertii |
| `vite` | http://localhost:5173 | Serwer developerski Vue, TypeScript i CSS |
| `postgres` | localhost:5432 | PostgreSQL, baza aplikacji |
| `pgadmin` | http://localhost:5050 | Panel przeglądania i edycji bazy |

Porty są dostępne wyłącznie lokalnie. Dane PostgreSQL i ustawienia pgAdmin znajdują się w wolumenach Dockera i przetrwają `docker compose down`.

Zaloguj się do pgAdmin wartościami `PGADMIN_DEFAULT_EMAIL` i `PGADMIN_DEFAULT_PASSWORD` z `.env`. Połączenie z PostgreSQL jest dodawane automatycznie; rozwiń **Servers → PostgreSQL (Docker Compose) → Databases**. Inny klient bazy na hoście może użyć `localhost`, portu `POSTGRES_PORT` oraz wartości `POSTGRES_DB`, `POSTGRES_USER` i `POSTGRES_PASSWORD`. W sieci Compose host bazy to `postgres`, port `5432`.

PostgreSQL i pgAdmin tworzą użytkowników tylko podczas inicjalizacji pustych wolumenów. Późniejsza zmiana haseł w `.env` nie zmieni automatycznie istniejących kont; zaktualizuj je osobno. Domyślne dane dostępowe służą wyłącznie do lokalnego developmentu.

## Codzienna praca

Air obserwuje pliki Go, formatuje pliki wymagające `gofmt` i uruchamia aplikację ponownie przez `go run .`. Vite obsługuje zmiany frontendu. Kod projektu jest montowany do kontenerów, więc zmiany są widoczne od razu. Kontenery Go i Vite pracują z UID i GID ustawionymi w `.env`, także dla komend tworzących pliki. Ich wolumeny pamięci podręcznej i zależności są oddzielne dla każdej pary UID/GID. Po zmianie użytkownika lub identyfikatorów przebuduj obraz. Istniejące pliki utworzone wcześniej przez roota mogą wymagać osobnej zmiany właściciela.

```bash
docker compose ps                   # stan usług
docker compose logs -f app vite    # logi aplikacji i frontendu
docker compose down                 # zatrzymanie bez usuwania danych
```

## Komendy aplikacji

Laravel CLI nie jest wymagane: komendy projektu uruchamiaj przez `go run .` w kontenerze `app`.

```bash
docker compose exec app go run . list
docker compose exec app go run . help migrate
docker compose exec app go run . migrate
docker compose exec app go run . migrate:status
docker compose exec app go run . make:migration create_posts_table
docker compose exec app go run . route:list
docker compose exec app go run . db:seed
```

Po dodaniu migracji do działającej aplikacji uruchom `migrate` ręcznie; Air nie wykonuje migracji. `migrate:fresh` usuwa wszystkie tabele i dane przed ponownym wykonaniem migracji.

```bash
docker compose exec app go test ./...       # testy Go
docker compose exec app go vet ./...        # analiza Go
docker compose exec vite npm run types:check # typy Vue/TypeScript
docker compose exec vite npm run check       # formatowanie i lint
docker compose exec vite npm run build       # build frontendu
docker compose exec postgres psql -U laravel -d laravel # SQL (domyślne dane)
```

W `psql` komenda `\dt` pokazuje tabele, a `\q` kończy sesję. Przy zmienionych danych PostgreSQL użyj wartości z `.env` zamiast `laravel`.
