import pytest

from app.constants.keyboard import FINGERS, KEYBOARD_ROWS, KEYMAP
from app.content.basics import LETTER_STEPS, WORD_BANK
from app.content.course import course

exercise_params = pytest.mark.parametrize("exercise", course.exercises, ids=lambda e: e.slug)


@exercise_params
def test_text_can_be_typed(exercise):
    assert not set(exercise.text) - set(KEYMAP)
    assert exercise.text == " ".join(exercise.text.split())
    assert 60 <= len(exercise.text) <= 350


def test_slugs_are_unique():
    slugs = [e.slug for e in course.exercises]
    assert len(slugs) == len(set(slugs))


def test_letter_exercises_use_only_introduced_letters():
    known = {" "}
    for key, letters in LETTER_STEPS:
        known |= set(letters)
        exercises = [e for e in course.exercises if "-row-" in e.slug and e.slug.split("-")[2] == key]
        assert exercises
        for exercise in exercises:
            assert set(exercise.text) <= known, exercise.slug
            if not exercise.slug.endswith("-3"):  # real words cannot cover e.g. the semicolon
                assert set(letters) <= set(exercise.text), exercise.slug


def test_word_bank_has_only_basic_letters():
    known = {char for _, letters in LETTER_STEPS for char in letters}
    assert not {word for word in WORD_BANK if set(word) - known}


def test_keymap_points_to_existing_keys_and_fingers():
    keys = {key["id"] for row in KEYBOARD_ROWS for key in row}
    for hint in KEYMAP.values():
        assert set(hint["keys"]) <= keys
        assert set(hint["fingers"]) <= set(FINGERS)


def test_polish_capital_needs_opposite_shift_and_altgr():
    assert KEYMAP["Ł"] == {"keys": ["l", "shift-left", "altgr"], "fingers": ["r4", "l5", "r1"]}
    assert KEYMAP["Ą"]["keys"] == ["a", "shift-right", "altgr"]


def test_next_after():
    assert course.next_after(course.exercises[0]) is course.exercises[1]
    assert course.next_after(course.exercises[-1]) is None
