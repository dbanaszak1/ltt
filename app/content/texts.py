"""Module 3: sentences and longer texts. Written for this project, except for proverbs, tongue twisters
and excerpts from works in the public domain (section "classics")."""

TEXTS_SECTIONS = [
    {
        "key": "sentences",
        "title": "Zdania",
        "description": "Krótkie zdania na rozgrzewkę.",
        "exercises": [
            (
                "daily",
                "Codzienne",
                "Zaparzę herbatę i zaraz do ciebie wracam. Klucze leżą na półce przy drzwiach. "
                "Jutro ma padać, więc weź parasol. Sklep na rogu jest otwarty do dziesiątej.",
            ),
            (
                "questions",
                "Pytania i odpowiedzi",
                "Masz chwilę? Tak, słucham. O której zaczyna się film? O ósmej, ale bądź wcześniej. "
                "Kto zostawił włączone światło? Nie wiem, ja dopiero przyszedłem!",
            ),
            (
                "proverbs",
                "Przysłowia",
                "Bez pracy nie ma kołaczy. Gdzie kucharek sześć, tam nie ma co jeść. Nie chwal dnia przed "
                "zachodem słońca. Kto rano wstaje, temu Pan Bóg daje. Lepszy wróbel w garści niż gołąb na dachu.",
            ),
            (
                "pangrams",
                "Wszystkie litery",
                "Pchnąć w tę łódź jeża lub ośm skrzyń fig. Zażółć gęślą jaźń. "
                "Mężny bądź, chroń pułk twój i sześć flag.",
            ),
            (
                "tongue-twisters",
                "Łamańce językowe",
                "W Szczebrzeszynie chrząszcz brzmi w trzcinie. Stół z powyłamywanymi nogami. "
                "Król Karol kupił królowej Karolinie korale koloru koralowego. Czarna krowa w kropki bordo.",
            ),
        ],
    },
    {
        "key": "stories",
        "title": "Krótkie teksty",
        "description": "Kilka zdań na jeden temat. Liczy się równe tempo.",
        "exercises": [
            (
                "rhythm",
                "Rytm ważniejszy niż tempo",
                "Szybkie pisanie zaczyna się od wolnego. Jeśli palce trafiają w klawisze bez pośpiechu, ale "
                "za każdym razem tak samo, prędkość przyjdzie sama. Błąd kosztuje więcej niż chwila namysłu, "
                "bo trzeba się zatrzymać, cofnąć i zacząć od nowa.",
            ),
            (
                "morning",
                "Poranek w mieście",
                "O szóstej rano ulice należą do piekarzy i gołębi. Pierwszy tramwaj skręca przy moście, "
                "w kiosku zapala się światło, a z otwartych drzwi piekarni pachnie chlebem. Za godzinę zrobi "
                "się tłoczno, ale na razie słychać tylko miotłę dozorcy.",
            ),
            (
                "mountains",
                "Na szlaku",
                "Szlak wspinał się łagodnie przez las, a potem nagle wyszedł na otwartą halę. Wiatr był "
                "chłodny, lecz słońce grzało w plecy. Usiedliśmy na kamieniach, wyjęliśmy kanapki i przez "
                "kwadrans nikt nic nie mówił. Nie było takiej potrzeby.",
            ),
            (
                "cat",
                "Kot i klawiatura",
                "Mój kot uważa, że klawiatura jest najcieplejszym miejscem w całym domu. Kładzie się na niej "
                "zawsze wtedy, gdy mam coś pilnego do napisania. Raz wysłał za mnie wiadomość: trzy litery, "
                "dwa przecinki i spacja. Szef odpisał, że się zgadza.",
            ),
            (
                "garden",
                "Ogród babci",
                "W ogrodzie babci wszystko rosło trochę tam, gdzie chciało. Pomidory zaglądały do porzeczek, "
                "a dynia co roku przechodziła przez płot do sąsiada. Babcia machała na to ręką i mówiła, że "
                "rośliny wiedzą swoje, a ona ma czas na kawę.",
            ),
            (
                "layout",
                "Skąd ten układ",
                "Układ QWERTY powstał w dziewiętnastym wieku na potrzeby maszyn do pisania. Komputery "
                "przejęły go bez większych zmian, bo ludzie zdążyli się przyzwyczaić. Polskie znaki dodano "
                "później: dziś piszemy je z prawym Altem, a każdy leży przy swojej literze.",
            ),
        ],
    },
    {
        "key": "everyday",
        "title": "Z życia wzięte",
        "description": "Listy, notatki i wiadomości, razem z cyframi i symbolami.",
        "exercises": [
            (
                "mail",
                "Wiadomość służbowa",
                "Dzień dobry, przesyłam poprawioną ofertę nr 27/2026. Zmieniliśmy punkt 3 oraz termin dostawy: "
                "z 14 na 10 dni roboczych. Proszę o potwierdzenie do piątku, do godz. 12:00. "
                "W razie pytań jestem dostępna mailowo. Pozdrawiam, Anna Zielińska",
            ),
            (
                "recipe",
                "Przepis na naleśniki",
                "Wymieszaj 250 g mąki, 2 jajka, 300 ml mleka i 200 ml wody gazowanej. Dodaj szczyptę soli oraz "
                "3 łyżki oleju. Odstaw ciasto na 20 minut. Smaż na mocno rozgrzanej patelni, około 1 minuty "
                "z każdej strony. Wychodzi 12 sztuk.",
            ),
            (
                "meeting-notes",
                "Notatka ze spotkania",
                "Obecni: Ola, Marek, Tomek (zdalnie). Ustalenia: 1) nowa wersja w czwartek; 2) testy robi "
                "Marek; 3) budżet bez zmian, czyli 8500 zł. Do wyjaśnienia: kto odpowiada za szkolenie? "
                "Następne spotkanie: 12.01, godz. 9:30.",
            ),
            (
                "classified-ad",
                "Ogłoszenie",
                'Sprzedam rower miejski, rozmiar ramy 19", 7 biegów, stan bardzo dobry. W zestawie koszyk, '
                "lampki i zapięcie. Cena: 650 zł (do rozmowy). Odbiór osobisty, najlepiej po 17:00 "
                "lub w sobotę. Kontakt: rower@example.com",
            ),
        ],
    },
    {
        "key": "classics",
        "title": "Klasyka",
        "description": "Fragmenty znanych utworów z domeny publicznej.",
        "exercises": [
            (
                "pan-tadeusz",
                "Adam Mickiewicz, Pan Tadeusz",
                "Litwo! Ojczyzno moja! ty jesteś jak zdrowie; Ile cię trzeba cenić, ten tylko się dowie, "
                "Kto cię stracił. Dziś piękność twą w całej ozdobie Widzę i opisuję, bo tęsknię po tobie.",
            ),
            (
                "na-lipe",
                "Jan Kochanowski, Na lipę",
                "Gościu, siądź pod mym liściem, a odpoczni sobie! Nie dojdzie cię tu słońce, przyrzekam ja tobie, "
                "Choć się nawysszej wzbije, a proste promienie Ściągną pod swoje drzewa rozstrzelane cienie.",
            ),
            (
                "pawel-i-gawel",
                "Aleksander Fredro, Paweł i Gaweł",
                "Paweł i Gaweł w jednym stali domu, Paweł na górze, a Gaweł na dole; Paweł, spokojny, nie "
                "wadził nikomu, Gaweł najdziksze wymyślał swawole.",
            ),
        ],
    },
]
