import pytest

from app.content.course import course
from app.services.scoring import score

EXERCISE = course.exercises[0]


def _send(client, cpm=120, errors=0, slug=EXERCISE.slug):
    duration_ms = round(len(EXERCISE.text) * 60_000 / cpm)
    return client.post("/api/v1/results", json={"exercise_slug": slug, "errors": errors, "duration_ms": duration_ms})


@pytest.mark.parametrize(
    "errors, duration_ms, stars",
    [(0, 60_000, 3), (3, 60_000, 3), (0, 61_000, 2), (5, 60_000, 2), (10, 60_000, 1), (12, 60_000, 0)],
)
def test_stars(errors, duration_ms, stars):
    assert score(100, errors, duration_ms, target_cpm=100).stars == stars


def test_record_is_reported_only_when_beaten(client):
    first = _send(client, cpm=120)
    assert first.status_code == 201
    assert (first.json()["cpm"], first.json()["stars"], first.json()["is_record"]) == (120, 3, False)
    assert _send(client, cpm=110).json()["is_record"] is False
    faster = _send(client, cpm=150).json()
    assert faster["is_record"] is True
    assert faster["previous_best_cpm"] == 120


def test_failed_attempt_is_neither_record_nor_progress(client):
    failed = _send(client, cpm=900, errors=1000).json()
    assert failed["stars"] == 0
    assert _send(client, cpm=100).json()["previous_best_cpm"] is None


def _stars_in_course(client):
    return client.get("/api/v1/course").json()[0]["sections"][0]["exercises"][0]["stars"]


def test_progress_belongs_to_the_browser(client):
    assert _stars_in_course(client) == 0
    _send(client)
    assert _stars_in_course(client) == 3
    client.cookies.clear()
    assert _stars_in_course(client) == 0


def test_invalid_input(client):
    assert _send(client, slug="missing").status_code == 404
    bad = {"exercise_slug": EXERCISE.slug, "errors": -1, "duration_ms": 0}
    assert client.post("/api/v1/results", json=bad).status_code == 422


def test_exercise_details(client):
    first = client.get(f"/api/v1/exercises/{EXERCISE.slug}").json()
    assert first["text"] == EXERCISE.text
    assert first["next"]["slug"] == course.exercises[1].slug
    assert first["best_cpm"] is None
    _send(client, cpm=150)
    assert client.get(f"/api/v1/exercises/{EXERCISE.slug}").json()["best_cpm"] == 150
    assert client.get(f"/api/v1/exercises/{course.exercises[-1].slug}").json()["next"] is None
    assert client.get("/api/v1/exercises/missing").status_code == 404


def test_keyboard(client):
    keyboard = client.get("/api/v1/keyboard").json()
    assert len(keyboard["rows"]) == 5
    assert keyboard["keymap"]["Ł"]["keys"] == ["l", "shift-left", "altgr"]
