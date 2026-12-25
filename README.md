# Laravel Go + Vue development template

A development template built with Laravel Go, Inertia, Vue 3, TypeScript, and Tailwind CSS. Docker Compose provides the local development environment.

## Versions

| Component | Configured version | Version currently running |
| --- | --- | --- |
| Laravel Go | `go.laravel.com` v0.5.0 | 0.5.0 |
| Go | 1.27 (`golang:1.27`) | 1.27.5 |
| Node.js | 24 (`node:24`) | 24.24.0 |
| npm | Bundled with `node:24` | 11.21.3 |
| PostgreSQL | 17 (`postgres:17`) | 17.12 |
| pgAdmin 4 | 9 (`dpage/pgadmin4:9`) | 9.20 |

The Docker images use major or minor version tags rather than fixed patch versions. Rebuilding with newer images can change the running patch versions and the bundled npm version. Frontend package versions are recorded in `package-lock.json`.

## Getting started

Docker Engine and the Docker Compose plugin are required. Copy `.env.example` to `.env`, then set the UID and GID of your local user in `.env`. On Linux or WSL, check them with `id -u` and `id -g`; both are commonly `1000`:

```dotenv
LOCAL_UID=1000
LOCAL_GID=1000
```

Start the containers from the project directory:

```bash
docker compose up -d --build
```

The first startup downloads images and dependencies, so it may take a few minutes. The Go container runs pending migrations when it starts. If `APP_KEY` in `.env` is empty, generate it with:

```bash
docker compose exec app go run . key:generate
```

Open the [application](http://localhost:8000). Ports and credentials can be changed in `.env`. After changing Compose settings or the UID/GID, rebuild and restart the containers with `docker compose up -d --build`.

## Services and ports

| Service | Default address | Purpose |
| --- | --- | --- |
| `app` | http://localhost:8000 | Laravel Go and Inertia responses |
| `vite` | http://localhost:5173 | Vue, TypeScript, and CSS development server |
| `postgres` | localhost:5432 | PostgreSQL application database |
| `pgadmin` | http://localhost:5050 | Database administration interface |

Ports are bound to localhost. PostgreSQL data and pgAdmin settings are stored in Docker volumes and persist after `docker compose down`.

Log in to pgAdmin with `PGADMIN_DEFAULT_EMAIL` and `PGADMIN_DEFAULT_PASSWORD` from `.env`. The PostgreSQL connection is added automatically; expand **Servers → PostgreSQL (Docker Compose) → Databases** to browse the database. A database client on the host can use `localhost`, `POSTGRES_PORT`, `POSTGRES_DB`, `POSTGRES_USER`, and `POSTGRES_PASSWORD`. Within the Compose network, the database host is `postgres` on port `5432`.

PostgreSQL and pgAdmin create their initial users only when their volumes are first initialized. Changing credentials in `.env` later does not automatically update existing accounts; update them separately. The default credentials are intended only for local development.

## Development workflow

Air watches Go files, runs `gofmt` on files that need formatting, and restarts the application with `go run .`. Vite serves frontend changes. The project directory is mounted into the containers, so source changes are visible immediately.

The Go and Vite containers run with the UID and GID configured in `.env`, including for commands that create files. Their cache and dependency volumes are separate for each UID/GID pair. Rebuild the images after changing these identifiers. Existing files created by root before this configuration was introduced may need their ownership corrected separately.

```bash
docker compose ps                # Show service status
docker compose logs -f app vite  # Follow application and frontend logs
docker compose down              # Stop services without deleting data
```

## Application commands

The Laravel CLI is not required for this project. Run application commands with `go run .` in the `app` container:

```bash
docker compose exec app go run . list
docker compose exec app go run . help migrate
docker compose exec app go run . migrate
docker compose exec app go run . migrate:status
docker compose exec app go run . make:migration create_posts_table
docker compose exec app go run . route:list
docker compose exec app go run . db:seed
```

After adding a migration while the application is running, run `migrate` manually; Air does not run migrations. `migrate:fresh` drops all tables and their data before running migrations again.

```bash
docker compose exec app go test ./...                    # Run Go tests
docker compose exec app go vet ./...                     # Analyze Go code
docker compose exec vite npm run types:check              # Check Vue/TypeScript types
docker compose exec vite npm run check                    # Check formatting and lint
docker compose exec vite npm run build                    # Build frontend assets
docker compose exec postgres psql -U laravel -d laravel   # Open SQL shell with default credentials
```

In `psql`, use `\dt` to list tables and `\q` to exit. If you changed the PostgreSQL credentials, use the values from `.env` instead of `laravel`.
