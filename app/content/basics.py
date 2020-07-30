"""Module 1. Letter drills are generated from the order of keys and a word bank, the rest is written by hand.

The generator is seeded with the exercise key, so an exercise has the same text on every start.
"""

import random

# (key, new letters); an exercise uses only letters introduced so far
LETTER_STEPS = [
    ("fj", "fj"),
    ("dk", "dk"),
    ("sl", "sl"),
    ("a", "a;"),
    ("gh", "gh"),
    ("ei", "ei"),
    ("ru", "ru"),
    ("ty", "ty"),
    ("wo", "wo"),
    ("qp", "qp"),
    ("vm", "vm"),
    ("cn", "cn"),
    ("bx", "bx"),
    ("z", "z,."),
]
HOME_ROW_STEPS = 5
TOP_ROW_STEPS = 10

WORD_BANK = """
as las dla sala lada skala fala kasa fajka jak flaga gala hala haka gafa skaj kask alfa klasa lalka halka ja da
daj saga dal kajak
lis lek klej idea filia kilka kilo siedli jeli sale jeden kiedy silnik sieci siedem kielich gile deska siad siadaj
lekka kije
rura kura fura jura gra rudera kreda turek druk drukarka sukces kurs guru ulga suk rak ser serek akurat rejs
lira riksza sfera rekrut kruk ulica figura
tata tyka tygrys lata data luty gruszka testy tarka start teatr tukan statki artysta styl kryty kartka herbata
trasa trudy kultura literatura struktura literat turysta
woda sowa rower wiatr droga oko kolor lato sok sto wosk wtorek krowa towar wola worek sierota kwiat gotowy wulkan
radio jutro serwer sytuacja traktor tor
papier pole pies pilot sport post praktyka opera quiz quad paleta pokaz papryka patyk pora ptak pasek sklep kropka
plaster spokojny
mama mapa dom motor morze model vat mleko maska moda minuta muzyka mostek film forma motyl video system lampa
programy pomoc most dym
cena noc cenny nauka praca cisza cel kolacja okno sen wino nowy ocena palec lekcja stacja sprawnie tani numer nic
wiosna
baba bilet robot baran bank boks relaks taxi maks klub obraz tekst biurko bagno obiad ryba faks indeks kabel chleb
dobry xero
zamek zegar zupa zima koza raz zero muzeum zebra zapis zakup gazeta baza zeszyt zdanie poziom wazon zawsze zachwyt
""".split()


def _drill(key: str, letters: str) -> str:
    """Rhythm drill for the new keys alone."""
    a, b = letters[0], letters[-1] if len(letters) < 3 else letters[1]
    patterns = [a * 3, b * 3, a * 2 + b, b * 2 + a, a + b + a, b + a + b, a + b, b + a, a * 2 + b * 2, b * 2 + a * 2]
    if len(letters) > 2:
        c = letters[2]
        patterns += [c * 3, a + c, c + a, a + c + a, b + c + b, a * 2 + c]
    rng = random.Random(f"drill-{key}")
    groups = patterns[:]
    while len(groups) < 36:
        groups += rng.sample(patterns, len(patterns))
    return " ".join(groups[:36])


def _mix(key: str, new: str, known: str) -> str:
    """Random groups in which about half of the characters are the new keys."""
    rng = random.Random(f"mix-{key}")
    groups = []
    for _ in range(34):
        length = rng.choice([3, 4, 4, 5])
        group = ""
        while len(group) < length:
            char = rng.choice(new if rng.random() < 0.5 else known)
            if group[-2:] != char * 2:
                group += char
        groups.append(group)
    return " ".join(groups)


def _words(key: str, new: str, known: str, count: int = 24) -> str | None:
    """Real words made of known letters; None while there are too few of them."""
    allowed = set(new + known)
    matching = [word for word in dict.fromkeys(WORD_BANK) if set(word) <= allowed]
    fresh = [word for word in matching if set(word) & set(new)]
    if len(fresh) < 6:
        return None
    rng = random.Random(f"words-{key}")
    others = [word for word in matching if word not in fresh]
    chosen = rng.sample(fresh, min(len(fresh), count))
    chosen += rng.sample(others, min(len(others), count - len(chosen)))
    while len(chosen) < count:
        chosen += rng.sample(fresh, min(len(fresh), count - len(chosen)))
    rng.shuffle(chosen)
    return " ".join(chosen)


def _letter_exercises(steps: list[tuple[str, str]], known: str) -> list[tuple[str, str, str]]:
    exercises = []
    for key, new in steps:
        name = " ".join(new)
        exercises.append((f"{key}-1", f"{name} - nowe klawisze", _drill(key, new)))
        if known:
            exercises.append((f"{key}-2", f"{name} - łączenie", _mix(key, new, known)))
        words = _words(key, new, known)
        if words:
            exercises.append((f"{key}-3", f"{name} - słowa", words))
        known += new
    return exercises


def _letters_before(step: int) -> str:
    return "".join(letters for _, letters in LETTER_STEPS[:step])


BASICS_SECTIONS = [
    {
        "key": "home-row",
        "title": "Rząd podstawowy",
        "description": "Pozycja wyjściowa dłoni. Palce wskazujące szukają wypustek na F i J.",
        "exercises": _letter_exercises(LETTER_STEPS[:HOME_ROW_STEPS], ""),
    },
    {
        "key": "top-row",
        "title": "Rząd górny",
        "description": "Palec sięga w górę i od razu wraca na swoje miejsce.",
        "exercises": _letter_exercises(LETTER_STEPS[HOME_ROW_STEPS:TOP_ROW_STEPS], _letters_before(HOME_ROW_STEPS)),
    },
    {
        "key": "bottom-row",
        "title": "Rząd dolny",
        "description": "Ostatnie litery oraz przecinek i kropka.",
        "exercises": _letter_exercises(LETTER_STEPS[TOP_ROW_STEPS:], _letters_before(TOP_ROW_STEPS)),
    },
    {
        "key": "capitals",
        "title": "Wielkie litery",
        "description": "Shift wciska zawsze mały palec przeciwnej dłoni.",
        "exercises": [
            (
                "right-shift",
                "Prawy Shift",
                "Fa Da Sa Aa Ga Ra Ta Wa Ea Qa Va Ca Xa Za Ba "
                "Adam Ewa Sara Daria Wera Renata Greta Teresa Beata Zefir Cezar Edward Tadeusz Sabina",
            ),
            (
                "left-shift",
                "Lewy Shift",
                "Ja Ka La Ha Ua Ia Oa Pa Ma Na Ya "
                "Jan Kasia Lena Hania Ula Iga Ola Piotr Marta Nina Olaf Jacek Kamil Monika Halina Igor Natalia",
            ),
            (
                "names",
                "Imiona",
                "Anna i Piotr, Kasia i Tomek, Zofia i Marek, Ewa i Jurek, Maria i Leon, Hania i Franek, "
                "Beata i Wojtek, Iga i Oskar, Nela i Dawid, Gabi i Roman.",
            ),
            (
                "cities",
                "Miasta",
                "Warszawa Lublin Szczecin Gniezno Opole Radom Kielce Zakopane Katowice Olsztyn Sopot Gdynia "
                "Bydgoszcz Tarnobrzeg Rumia Pszczyna Ustka Hel Nysa",
            ),
            (
                "countries",
                "Kraje",
                "Polska Czechy Niemcy Francja Hiszpania Portugalia Grecja Norwegia Szwecja Dania Estonia Litwa "
                "Ukraina Rumunia Kanada Japonia Indie Egipt Maroko Brazylia",
            ),
            (
                "acronyms",
                "Skróty",
                "PKP USA NBP PDF HTML CSS SQL API RAM CPU USB GPS VAT NIP PESEL KRS PLN EUR UE ONZ NATO WHO "
                "DNA AGD RTV",
            ),
        ],
    },
    {
        "key": "polish-letters",
        "title": "Polskie litery",
        "description": "Prawy Alt wciska prawy kciuk, a literę ten sam palec co zwykle.",
        "exercises": [
            (
                "ae-1",
                "ą ę - nowe znaki",
                "ąąą ęęę ąęą ęąę aą eę ąa ęe są tę mą cię się ją tą ząb dąb gęba kąt pąk wąs sęk pęd męka zęby",
            ),
            (
                "ae-2",
                "ą ę - słowa",
                "ręka ząb dąb mąka kąpiel wąs pięta zakręt gęba pęk ciągle idą robią piszę czytam się będę będą "
                "węgiel wąski dziękuję następny książka zajęcie tęcza",
            ),
            (
                "ol-1",
                "ó ł - nowe znaki",
                "óóó łłł łół ółó oó lł ół łó mół dół wół stół mały był była było miał miała kół pół ból sól król",
            ),
            (
                "ol-2",
                "ó ł - słowa",
                "góra córka wróbel ołówek szkoła główny kółko półka stół pokój ogród samochód długo pióro królik "
                "jabłko masło łódka łopata",
            ),
            (
                "sc-1",
                "ś ć - nowe znaki",
                "śśś ććć śćś ćść sś cć ść ćś iść jeść być pić myć ktoś coś dziś ość kość gość pięć sześć dość",
            ),
            (
                "sc-2",
                "ś ć - słowa",
                "śnieg środa świat śpiew światło ćma ćwiczenie pisać czytać liść miłość radość kościół część "
                "ścinek pamięć śliwka wreszcie uśmiech myśleć wyjście",
            ),
            (
                "zz-1",
                "ż ź - nowe znaki",
                "żżż źźź żźż źżź zż xź żź źż już też jeż nóż żal żar mąż aż źle woź groź luz buź weź każ duży",
            ),
            (
                "zz-2",
                "ż ź - słowa",
                "żaba żółty róża może każdy życie źródło źrebak jeżyna ważny książka późno wyraźnie groźny "
                "żołądek żelazo duża leżak odzież gałąź mroźny różowy",
            ),
            (
                "n-1",
                "ń - słowa",
                "ńńń nńn ńnń koń dzień słoń cień leń ogień jesień kwiecień grudzień tydzień kamień pień "
                "słońce kończyć tańczyć dłoń błoń płomień",
            ),
            (
                "capitals",
                "Wielkie polskie litery",
                "Łódź Świdnica Żywiec Ćmielów Śrem Źródła Łomża Żary Świnoujście Łeba Ósemka Żnin Łukasz Łucja "
                "Święta Żaneta Ślązak Ósmy Źrebak Łąka",
            ),
            (
                "all",
                "Wszystkie razem",
                "Zażółć gęślą jaźń. Pchnąć w tę łódź jeża. Późną jesienią żółte liście spadają na wąską ścieżkę. "
                "Śpiący miś mruknął coś przez sen.",
            ),
        ],
    },
    {
        "key": "punctuation",
        "title": "Interpunkcja",
        "description": "Znaki potrzebne w każdym zdaniu.",
        "exercises": [
            (
                "period-comma",
                "Kropka i przecinek",
                "tak, nie, może. raz, dwa, trzy. tu, tam, wszędzie. las, pole, łąka. chleb, masło, ser. "
                "rano, w południe, wieczorem. cicho, spokojnie, powoli.",
            ),
            (
                "question-exclamation",
                "? !",
                "??? !!! ?!? !?! Kto? Co? Gdzie? Kiedy? Tak! Nie! Stop! Dlaczego? Uwaga! Naprawdę?! "
                "Która godzina? Pobudka! Idziesz z nami? Jasne!",
            ),
            (
                "colon",
                ": ; -",
                "::: ;;; --- :;: -:- Kup: chleb, mleko; potem wracaj. Plan: biuro - obiad - dom. "
                "Uwaga: ślisko; idź powoli. Biało-czerwony, polsko-czeski, północno-wschodni.",
            ),
            (
                "quotes",
                "Cudzysłów i apostrof",
                '""" \'\'\' "tak" \'nie\' "Lalka" "Potop" "Wesele" "Dziady" Czytam "Lalkę". '
                "Powiedział: \"Zaraz wracam\". Lubię Verne'a i Moore'a.",
            ),
            (
                "parentheses",
                "Nawiasy ( )",
                "((( ))) ()() (a) (b) (tak) (nie) Zadzwoń (najlepiej rano). Weź kurtkę (będzie zimno). "
                "Spotkanie (online) trwa (chyba) godzinę.",
            ),
        ],
    },
    {
        "key": "digits",
        "title": "Cyfry",
        "description": "Najdalszy rząd. Po każdej cyfrze wracaj na rząd podstawowy.",
        "exercises": [
            (
                "47",
                "4 7",
                "444 777 447 774 474 747 47 74 f4f j7j 44 77 4 lata 7 dni 47 stron 74 kroki 77 kart 44 osoby "
                "474 strony 747 ton 4477 7744",
            ),
            (
                "56",
                "5 6",
                "555 666 556 665 565 656 56 65 f5f j6j 55 66 5 minut 6 godzin 56 zadań 65 lat 456 567 "
                "4567 7654 5 maja 6 lipca 5647 6574",
            ),
            (
                "38",
                "3 8",
                "333 888 338 883 383 838 38 83 d3d k8k 33 88 3 koty 8 psów 38 stopni 83 km 345 678 "
                "3 maja 8 marca 3845 8376 3478",
            ),
            (
                "29",
                "2 9",
                "222 999 229 992 292 929 29 92 s2s l9l 22 99 2 domy 9 pięter 29 lutego 92 kg 234 789 "
                "2345 9876 22 lipca 9 maja 2938 9274",
            ),
            (
                "10",
                "1 0",
                "111 000 110 001 101 010 10 01 a1a ;0; 11 100 1 raz 10 lat 100 zadań 1000 stron "
                "1234567890 0987654321 1001 1010 2010 1905",
            ),
            (
                "dates",
                "Daty i godziny",
                "1 stycznia 2027, 14 lutego 1998, 3 maja 1791, 11 listopada 1918, 24.12.2026, 07.06.2015, "
                "08:30, 12:45, 17:05, 23:59, 06:15",
            ),
            (
                "numbers",
                "Liczby w zdaniach",
                "Autobus 148 odjeżdża o 7:52. Do pracy mam 13 km, czyli 26 minut. Bilet kosztuje 4,60, "
                "a miesięczny 109,00. Na 3 piętrze jest 25 biurek.",
            ),
        ],
    },
    {
        "key": "symbols",
        "title": "Symbole",
        "description": "Znaki z adresów, obliczeń i kodu.",
        "exercises": [
            (
                "arithmetic",
                "+ = / *",
                "+++ === /// *** 2+2=4 5+3=8 6*7=42 9*9=81 8/2=4 100/4=25 12+30=42 3*5+1=16 km/h zł/kg "
                "24/7 x=y+z a*b=c",
            ),
            (
                "percent",
                "% & #",
                "%%% &&& ### %&% #%# 5% 10% 25% 100% 3,5% Kowalski & Syn R&D Q&A #1 #7 #praca #nauka "
                "#dom rabat 20% wzrost o 15%",
            ),
            (
                "addresses",
                "@ _ -",
                "@@@ ___ --- @_@ -_- anna@example.com biuro@example.com jan_nowak@example.org moja_nazwa "
                "nowy_plik_2 raport-2026 kopia_zapasowa",
            ),
            (
                "currency",
                "$ ^",
                "$$$ ^^^ $^$ ^$^ $5 $10 $99 $250 $1000 2^3=8 2^8=256 x^2 y^2 10^3=1000 $15 + $20 = $35",
            ),
            (
                "brackets",
                "[ ] { }",
                "[[[ ]]] {{{ }}} [] {} [a] [b] {x} {y} [1, 2, 3] {a, b, c} [[1, 2], [3, 4]] "
                '{"id": 7} {"imię": "Ola"} tab[0] tab[i]',
            ),
            (
                "comparison",
                "< > | \\",
                "<<< >>> ||| \\\\\\ <> || 3 < 5 9 > 2 a <= b c >= d x || y <b>tekst</b> <p>akapit</p> "
                "C:\\Dane\\Zdjęcia ls | sort",
            ),
            (
                "code",
                "Fragmenty kodu",
                "def suma(a, b): return a + b; if (x > 0 && y != 3) { x += 1; } "
                "for i in range(10): print(i) SELECT * FROM users WHERE id = 5; let ok = !!list[0];",
            ),
        ],
    },
]
