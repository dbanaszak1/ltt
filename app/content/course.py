from dataclasses import dataclass, field

from app.content.basics import BASICS_SECTIONS
from app.content.texts import TEXTS_SECTIONS
from app.content.words import WORDS_SECTIONS
from app.utils.exceptions.exceptions import NotFoundException


@dataclass(eq=False)
class Exercise:
    slug: str
    title: str
    text: str
    number: int
    section: "Section"

    @property
    def module(self) -> "Module":
        return self.section.module


@dataclass(eq=False)
class Section:
    slug: str
    title: str
    description: str
    module: "Module"
    exercises: list[Exercise] = field(default_factory=list)


@dataclass(eq=False)
class Module:
    slug: str
    title: str
    subtitle: str
    description: str
    target_cpm: int  # speed required for the third star
    sections: list[Section] = field(default_factory=list)

    @property
    def exercises(self) -> list[Exercise]:
        return [exercise for section in self.sections for exercise in section.exercises]


class Course:
    def __init__(self, modules: list[Module]):
        self.modules = modules
        self.exercises = [exercise for module in modules for exercise in module.exercises]
        self._exercises = {exercise.slug: exercise for exercise in self.exercises}

    def get_exercise(self, slug: str) -> Exercise:
        if slug not in self._exercises:
            raise NotFoundException("Exercise not found")
        return self._exercises[slug]

    def next_after(self, exercise: Exercise) -> Exercise | None:
        index = self.exercises.index(exercise) + 1
        return self.exercises[index] if index < len(self.exercises) else None


def _build_module(module: Module, sections: list[dict]) -> Module:
    """Slugs come from the "key" of the section and exercise: saved results point to them, so keep keys stable."""
    for data in sections:
        section = Section(data["key"], data["title"], data["description"], module)
        for number, (key, title, text) in enumerate(data["exercises"], start=1):
            section.exercises.append(Exercise(f"{section.slug}-{key}", title, text, number, section))
        module.sections.append(section)
    return module


course = Course(
    [
        _build_module(
            Module(
                slug="basics",
                title="Podstawy",
                subtitle="Pisanie bezwzrokowe",
                description="Wszystkie klawisze po kolei: litery, wielkie litery, polskie znaki, cyfry i symbole.",
                target_cpm=100,
            ),
            BASICS_SECTIONS,
        ),
        _build_module(
            Module(
                slug="words",
                title="Słowa",
                subtitle="Płynność pisania",
                description="Częste słowa i trudne zbitki, aż palce zaczną pamiętać całe wyrazy.",
                target_cpm=160,
            ),
            WORDS_SECTIONS,
        ),
        _build_module(
            Module(
                slug="texts",
                title="Teksty",
                subtitle="Szybkość pisania",
                description="Zdania i dłuższe teksty z pełną interpunkcją, tak jak pisze się na co dzień.",
                target_cpm=200,
            ),
            TEXTS_SECTIONS,
        ),
    ]
)
