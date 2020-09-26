# LTT - learn to type

A touch-typing course for the Polish programmer's keyboard layout: 111 exercises in three modules (basics, words,
texts), an on-screen keyboard with finger hints, live stats, stars and personal records. The interface and the
exercises are in Polish.

Backend: FastAPI, SQLAlchemy, Alembic, Postgres 16. Frontend (`app_frontend/`): React, TypeScript, Vite, Tailwind.

## Getting started

```sh
cp .env.template .env   # then set DB_PASSWORD
make up
```

App: http://localhost:3060, API docs: http://localhost:8060/api/v1/docs. Ports are set in `.env`.

The backend reloads on code changes. Frontend changes need `make up`, or the Vite dev server:

```sh
cd app_frontend && npm install && npm run dev   # http://localhost:3061
```

`make test`, `make lint` and `make format` cover the backend (in the container) and the frontend (local Node 22).

## Exercises

The content lives in `app/content/`: `basics.py`, `words.py`, `texts.py`. It is not stored in the database, so a new
exercise is just a `(key, title, text)` entry in the right section. Results refer to an exercise by its section key and
exercise key, so changing a key drops the saved progress. Tests check that every character can be typed.

Keyboard layout and finger assignment: `app/constants/keyboard.py`.

## Scoring

| Stars | Accuracy | Speed |
|---|---|---|
| 1 | 90% | any |
| 2 | 95% | any |
| 3 | 97% | 100 / 160 / 200 characters per minute (basics / words / texts) |

There are no accounts. Progress is tied to a random id in a cookie and is lost when the cookie is cleared.
