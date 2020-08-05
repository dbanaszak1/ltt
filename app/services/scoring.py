from dataclasses import dataclass

# minimum accuracy in %; the third star additionally needs the target speed of the module
PASS_ACCURACY = 90.0
TWO_STARS_ACCURACY = 95.0
THREE_STARS_ACCURACY = 97.0


@dataclass(frozen=True)
class Score:
    cpm: int
    accuracy: float
    stars: int


def score(chars: int, errors: int, duration_ms: int, target_cpm: int) -> Score:
    """The cursor waits for the correct key, so correct keystrokes always equal the length of the text."""
    cpm = round(chars * 60_000 / duration_ms)
    accuracy = round(100 * chars / (chars + errors), 1)
    if accuracy >= THREE_STARS_ACCURACY and cpm >= target_cpm:
        stars = 3
    elif accuracy >= TWO_STARS_ACCURACY:
        stars = 2
    elif accuracy >= PASS_ACCURACY:
        stars = 1
    else:
        stars = 0
    return Score(cpm=cpm, accuracy=accuracy, stars=stars)
