# ShortLink: URL Shortener with Analytics

A URL shortening service built with FastAPI, PostgreSQL and Redis. It supports link expiry, per-click analytics and rate limiting, and was load tested with Locust.

![Homepage](docs/homepage.png)

## Architecture

```mermaid
flowchart TD
    C["Client"] --> A["FastAPI app"]
    A -->|"1. cache and rate limit"| R[("Redis")]
    A -->|"2. on cache miss"| P[("PostgreSQL")]
```

## Features
- Short links with unique 6-character codes (collision-safe via `INSERT ... ON CONFLICT`)
- HTTP 302 redirects with Redis cache-aside caching (TTL aligned to link expiry)
- Falls back to PostgreSQL if Redis is down
- Optional link expiry (HTTP 410 Gone)
- Per-click analytics (`/stats/{code}`: total and daily clicks)
- Redis token bucket rate limiter using an atomic Lua script (HTTP 429)
- PostgreSQL connection pooling
- Simple web homepage

## Tech Stack
Python, FastAPI, PostgreSQL, Redis, Lua, Docker, Locust

## Benchmarks
Locust, 50 concurrent users, 30 s, one 2-vCPU Codespace (app, Postgres, Redis and Locust on the same machine), 0 failures.

| Setup | p95 latency | Throughput |
|---|---|---|
| No cache, no pooling | 1300 ms | 46 req/s |
| Redis cache | 660 ms | not measured |
| Redis cache + connection pooling | 160 ms | 298 req/s |

Reproduce:
```bash
locust -f locustfile.py --headless -u 50 -r 10 -t 30s --host http://localhost:8000
```
Set `CACHE_ENABLED=0` to run without the cache.

## Design Decisions
- **302 instead of 301:** browsers cache 301 redirects, so clicks would never reach the server and analytics would break.
- **Cache-aside:** redirects are far more frequent than link creation, and PostgreSQL stays the source of truth.
- **Lua script for rate limiting:** read, refill and write run atomically, so concurrent requests cannot cause race conditions.
- **Fail-open rate limiter:** if Redis is down, requests are allowed so the service stays available.
- **Parameterized SQL:** prevents SQL injection.
- **Connection pooling:** avoids opening a new database connection on every request.

## Known Limitations
- Every redirect writes a click row to PostgreSQL. At larger scale this would be batched or queued.
- Benchmarks were run on a single small machine with one short link.

## Run Locally
```bash
docker run --name pg -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=shortener -p 5432:5432 -d postgres:16
docker run --name redis -p 6379:6379 -d redis:7
pip install -r requirements.txt
uvicorn main:app --reload
```
Open `/` for the homepage or `/docs` for the interactive API.

## API
| Method | Path | Description |
|---|---|---|
| POST | `/shorten` | Create a short link (`url`, optional `expires_in_days`) |
| GET | `/{code}` | Redirect to the original URL |
| GET | `/stats/{code}` | Click statistics |