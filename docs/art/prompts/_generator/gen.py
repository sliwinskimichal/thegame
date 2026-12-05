# Writes docs/art/prompts/KATALOG.md and G*-*.md from the group modules (g1..g5).
# Run: python3 docs/art/prompts/_generator/gen.py  (also checks that every resource in src/content/resources.ts has exactly one icon).
import importlib, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import *
from locks import LOCK

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
OUT = os.path.join(ROOT, 'docs', 'art', 'prompts')
DATE = '2026-12-05'

GROUPS = [
    ('G1', 'g1', 'Pionowy wycinek M4 / samouczek', 'M4',
     'Gostomir jako postać gracza, role startowe ♂/♀, świadkowie zawału, wilki, narzędzia startowe, ikony wszystkiego z poziomów 0–1 (Podgórze, Wapienne Progi — produkcja do brązu).'),
    ('G2', 'g2', 'Akty I–II i ich biomy', 'M5 (część 1)',
     'Reszta Podgórza i Progów (zwierzyna, nietoperze, gobliny, bossowie Aktu I), Granitowe Korzenie i Grzybowe Groty (stworzenia, bossowie Aktu II), frakcje w tłumie (Korzenni, Waga, Chór, gnomy), sprzęt i ikony poziomów 2–3.'),
    ('G3', 'g3', 'Towarzysze i drużyna', 'M6',
     'Pozostali towarzysze (pełne karty), drugie zestawy portretów, formy druidzkie Wilgi, postacie drugoplanowe misji lojalnościowych.'),
    ('G4', 'g4', 'Głębokie biomy, bossowie, Raróg', 'M5 (część 2) + M6',
     'Zatopione i Kryształowe Głębie, Pas Magmy, Prastare Głębiny, Serce Góry: stworzenia, bossowie, Odźwierny, Popielni, Raróg; sprzęt i ikony poziomów 4–8.'),
    ('G5', 'g5', 'Reszta i dekoracje', 'M5–M7',
     'Wielkie Dzieła i sale fabularne (do decyzji), pełny interfejs (do decyzji), ilustracje fabularne (wizje Krążków Pamięci, ekrany aktów, zakończenia, epilog), menu, ikona aplikacji i materiały premierowe. (Budowle L2 są w G2, L3 w G4 — przy biomach, w których się odblokowują.)'),
]

FILE_TITLES = {
    'postacie': 'Postacie: król, tłum, role i stroje', 'swiadkowie': 'Świadkowie zawału', 'zaloga': 'Załoga samouczka: kandydaci na Ucznia Lampy (następca) i Warzyk', 'portrety': 'Portrety do dialogów',
    'ekwipunek': 'Ekwipunek trzymany i noszony (części)', 'stworzenia': 'Stworzenia i potwory', 'ikony': 'Ikony przedmiotów, surowców i materiałów',
    'decyzja': 'Do decyzji: kod czy obraz (budowle, rekwizyty, UI, tła)', 'frakcje': 'Frakcje i ludy (tłum)', 'bossowie': 'Bossowie',
    'druzyna': 'Towarzysze', 'npc': 'Postacie drugoplanowe', 'rarog': 'Raróg, Pożeracz Światła', 'ilustracje': 'Ilustracje fabularne i premierowe',
    'ui': 'Interfejs (do decyzji)', 'budowle': 'Budowle i infrastruktura (do decyzji)',
}


def load():
    groups = []
    for gid, mod, name, km, scope in GROUPS:
        try:
            m = importlib.import_module(mod)
        except ModuleNotFoundError:
            continue
        files = m.build()
        ids = getattr(m, 'ICON_IDS', {})
        for fname, entries in files.items():
            for e in entries:
                e.file = f"{fname}.md"
                e.section = fname
                if e.id in ids:
                    e.icons = ids[e.id]
        groups.append((gid, name, km, scope, files))
    return groups


def fmt_entry(e):
    tag = ' · **DO DECYZJI: kod czy obraz**' if e.decision else (' · **referencja (nie do gry)**' if e.ref else '')
    lines = [f"### {e.id} · {e.title}", "",
             f"- **Format:** {e.fmt} · **Obrazy:** {e.n} · **Priorytet:** {e.prio}{tag}"]
    if e.attach:
        lines.append(f"- **Załącz:** {e.attach}")
    if e.notes:
        lines.append(f"- **Uwagi:** {e.notes}")
    lines += ["", "```text", e.prompt, "```", ""]
    return "\n".join(lines)


def write_files(groups):
    for gid, name, km, scope, files in groups:
        for fname, entries in files.items():
            suffix = fname.split('-', 1)[1]
            title = FILE_TITLES.get(suffix, suffix)
            n = sum(e.n for e in entries)
            head = [f"# {fname} — {title}", "",
                    f"> Grupa **{gid} — {name}** (kamień milowy {km}). Katalog, zasady i checklista: [`KATALOG.md`](KATALOG.md).",
                    f"> Autor: concept-artist · {DATE} · obrazów w pliku: **{n}**. Prompty po angielsku — wklejaj cały blok tekstu.",
                    "> Każdy prompt zawiera już blok stylu i reguły arkusza; dopisz tylko załączniki z linii **Załącz**.", ""]
            body = "\n".join(fmt_entry(e) for e in entries)
            with open(os.path.join(OUT, f"{fname}.md"), 'w') as f:
                f.write("\n".join(head) + "\n" + body)


def counts(entries):
    firm = sum(e.n for e in entries if not e.decision and not e.ref)
    dec = sum(e.n for e in entries if e.decision)
    ref = sum(e.n for e in entries if e.ref)
    return firm, dec, ref


def katalog(groups):
    L = []
    A = L.append
    A("# Katalog promptów graficznych Underhearth")
    A("")
    A(f"> Autor: concept-artist · {DATE} · akceptuje: game-director · zlecenie właściciela: „lista promptów na absolutnie wszystko, co wymaga")
    A("> wygenerowania obrazu, pogrupowana wg tego, co kiedy jest potrzebne”. Generuje właściciel (Gemini); zespół tnie, sprawdza spójność i animuje.")
    A("> Podstawa: decyzja 2026-12-05 (krasnoludy = ilustrowana wycinanka modułowa), `docs/variants/04-dwarf.md` §9, `docs/team/dwarf-team/ART-MANIFEST.md`,")
    A("> dane `src/content/`, biblia `docs/narrative/`, `docs/art/ART-BIBLE.md`, `docs/art/concepts/dwarf.md`. Szablon pierwotny: `karta-czesci-gornik.md`.")
    A("")
    A("## 1. Jak z tego korzystać (Gemini)")
    A("1. Idź grupami **G1 → G5**, w grupie po priorytecie **P0 → P3**. Kolejność w pliku = kolejność generowania (karty tożsamości przed kartami części).")
    A("2. Otwórz plik grupy, skopiuj **cały** blok `text` promptu (blok stylu + temat + reguły + lista części) i dołącz obrazy z linii **Załącz**.")
    A("3. Wygeneruj 2–3 wersje, wybierz najlepszą wg checklisty jakości (§6), zapisz lokalnie jako `.reference/owner-art/<grupa>/<id>.jpg`")
    A("   (np. `.reference/owner-art/G1/G1-P01.jpg`; katalog jest git-ignored — obrazy trafiają do repo dopiero jako zasoby gry, wg decyzji 2026-12-05).")
    A("4. Odhacz pozycję w checkliście (§9) i daj znać producentowi — zespół tnie kartę (`scripts/art-slice.py`) i składa postać na rigu.")
    A("5. Liczba „obrazów” w tabelach = obrazy **zaakceptowane**; prób będzie 2–3 razy więcej.")
    A("")
    A("## 2. Zasady wbudowane w każdy prompt (wnioski z dotychczasowych kart)")
    A("| Zasada | Dlaczego | Jak w prompcie |")
    A("|---|---|---|")
    A("| jednolite tło **magenta `#FF00FF`** | beżowy papier zostawiał jasną obwódkę po wycięciu | `Background: solid flat magenta #FF00FF` + zakaz faktury, winiety, cienia |")
    A("| tło **zielone `#00FF00`** dla tematów z fioletem, różem lub purpurą | magenta zlewa się z fioletem (ametyst, Raróg, płyny gnomów) | arkusze oznaczone w treści promptu |")
    A("| **bez białych „zakładek”** i obwódek naklejki | karty właściciela miały zakładki lalki do wycinania | `NO white borders, NO paper-doll tabs, NO sticker outline` |")
    A("| **widok z boku, w prawo** | gra pokazuje postacie z profilu; lewą stronę robi lustro | `SIDE VIEW (profile) facing RIGHT` |")
    A("| każda część **kompletna**, także pod brodą, ręką, pasem | prototyp miał łaty z inpaintingu (tułów pod ręką, pas pod dłonią) | `Each part COMPLETE, including areas normally hidden` |")
    A("| **ramię i przedramię osobno**, zaokrąglona zakładka w stawie | obrót bez dziury w łokciu i kolanie | `ROUNDED OVERLAP CAP (about 10%)` |")
    A("| **płaskie światło, czarny tusz** | światło dodaje gra (L12); wypalone cienie gryzą się z plamą lampy | `Flat, even, neutral lighting`, płomienie bez poświaty |")
    A("| **wysoka rozdzielczość, bez napisów** | postać na karcie miała ~325 px, kilof rozmyty po powiększeniu | `at least 2048 px`, `no text, no letters, no numbers` |")
    A("| części w **tej samej skali** co wzór | wymienne hełmy, stroje i narzędzia muszą pasować do jednego ciała | `SAME SCALE as each other and as the attached reference` |")
    A("| **bez imion w promptach** | generator lubi wypisywać imiona na obrazie | postać opisana stałym opisem (§5), nie imieniem |")
    A("")
    A("## 3. Blok stylu (wspólny, do wklejania)")
    A("Ten blok otwiera każdy prompt (jest już w środku każdego bloku w plikach grup). Do własnych promptów kopiuj go w całości:")
    A("")
    A("```text")
    A(STYLE)
    A("")
    A(DWARF)
    A("```")
    A("")
    A("## 4. Szablony")
    A("Nawiasy `[...]` wypełnij; reszta bez zmian. Gotowe prompty w plikach grup są z tych szablonów złożone.")
    A("")
    A("### 4.1 Karta tożsamości postaci (zawsze pierwsza)")
    A("```text")
    A(identity_sheet("CHARACTER: [stały opis postaci z §5 — wygląd, twarz, broda/włosy, nakrycie głowy, strój z kolorami HEX, broń/regalia]"))
    A("```")
    A("")
    A("### 4.2 Karta części postaci (wycinanka; zgodna z rigiem 26 kości)")
    A("Karta A = głowa, nakrycie, broda, tułów, biodra, poły przód/tył, ramię, przedramię (+ elementy pleców). Karta B = dłonie (otwarta, chwyt z otworem,")
    A("luźna), udo, łydka, but, narzędzia i rekwizyty postaci. Maks. ~16 części na obraz — przy większej liczbie generator zaczyna łączyć części.")
    A("```text")
    A(part_sheet("CHARACTER (exactly as in the attached identity sheet): [stały opis z §5]",
                 body_a("[twarz]", "[nakrycie głowy]", "[broda]", "[tułów]", "[poła przód]", "[poła tył]", "[rękaw górny]", "[rękaw dolny]")))
    A("```")
    A("")
    A("### 4.3 Karta stroju roli (modułowa: bez głowy i dłoni)")
    A("```text")
    A(part_sheet("OUTFIT ONLY (no head, no hands) for [a male dwarf / a female dwarf (no beard)] working as: [rola]. The outfit fits the standard dwarf body of the attached sheets.",
                 outfit_parts("[tułów]", "[poła przód]", "[poła tył]", "[rękaw górny]", "[rękaw dolny]", "[nogawki]", "[but]")))
    A("```")
    A("")
    A("### 4.4 Karta wzorcowa i karta części stworzenia")
    A("```text")
    A(creature_identity("CREATURE: [stały opis stworzenia: rozmiar względem krasnoluda, budowa, sierść/łuska, kolory HEX, oczy, znaki szczególne]",
                        ["[poza spoczynkowa]", "[ruch]", "[atak]", "[śmierć]"]))
    A("```")
    A("")
    A("```text")
    A(part_sheet("CREATURE (exactly as in the attached reference sheet): [stały opis]",
                 quad_parts("[głowa]", "[żuchwa]", "[przód tułowia]", "[tył tułowia]", "[ogon]", "[przednia noga góra]", "[przednia noga dół]", "[udo tylne]", "[tylna noga dół]"),
                 dwarf=False))
    A("```")
    A("Dla stworzeń bez czterech nóg (nietoperz, pająk, węgorz, śluzowiec, golem) lista części jest w prompcie danego stworzenia: segmenty ciała, skrzydła, odnóża, szczęki.")
    A("")
    A("### 4.5 Arkusz ikon w siatce (6–12 obiektów na obraz)")
    A("```text")
    A(icon_sheet(["[obiekt 1: nazwa robocza + opis wyglądu]", "[obiekt 2]", "[obiekt 3]", "[obiekt 4]", "[obiekt 5]", "[obiekt 6]", "[obiekt 7]", "[obiekt 8]", "[obiekt 9]"]))
    A("```")
    A("")
    A("### 4.6 Portrety do dialogów (4 miny na obraz)")
    A("```text")
    A(portrait_sheet("CHARACTER (exactly as in the attached identity sheet): [stały opis]", ["[mina 1]", "[mina 2]", "[mina 3]", "[mina 4]"]))
    A("```")
    A("")
    A("### 4.7 Budowla / rekwizyt (DO DECYZJI: kod czy obraz)")
    A("```text")
    A(building_sheet("BUILDING: [nazwa funkcjonalna, wymiar w kaflach, bryła, materiały, detale pracy]", ["[ogień / dym / koło / drzwi — osobno do animacji]"]))
    A("```")
    A("")
    A("### 4.8 Symbole interfejsu (DO DECYZJI) i ilustracja pełna")
    A("```text")
    A(ui_sheet(["[symbol 1]", "[symbol 2]", "[symbol 3]", "[symbol 4]", "[symbol 5]", "[symbol 6]"]))
    A("```")
    A("")
    A("```text")
    A(scene("[scena: kto, gdzie, co się dzieje, światło, nastrój; przekrój góry, ciepłe lampy na zimnej skale]"))
    A("```")
    A("")
    A("## 5. Spójność postaci (ta sama twarz i strój na kolejnych kartach)")
    A("1. **Karta tożsamości najpierw.** Dla każdej nazwanej postaci pierwszą kartą jest tożsamość (bok w prawo, przód, tył, popiersie 3/4).")
    A("   Właściciel wybiera jedną wersję — to **wzorzec** postaci na całą produkcję.")
    A("2. **Wzorzec zawsze w załączniku.** Każda kolejna karta tej postaci (części A i B, twarze, portrety, ilustracje) idzie z dołączonym wzorcem;")
    A("   kartę B generuj z dołączonymi wzorcem **i** kartą A (ta sama skala i kolory).")
    A("3. **Stały opis słowo w słowo.** Opis postaci (tabela niżej, pełny tekst w promptach) wklejany bez zmian — zmiana jednego przymiotnika potrafi zmienić twarz.")
    A("4. **Jedna rozmowa na postać.** Kolejne karty jednej postaci generuj w tej samej rozmowie Gemini. Gdy model zaczyna dryfować")
    A("   (inny nos, inny kolor brody, inna liczba guzików) — **nowa rozmowa** z dołączonym wzorcem, a nie poprawki w starej.")
    A("5. **Kolory w HEX i liczby w opisie** (trzy warkocze, trzy pierścienie, sześć rozet) — generator trzyma je lepiej niż „ciemnoczerwony”.")
    A("6. **Skala przez załącznik.** Stroje, nakrycia głowy i narzędzia generuj z dołączoną kartą głów/ciała (G1-P05, G1-P09), żeby pasowały do jednego rigu.")
    A("7. **Kontrola po wygenerowaniu** (zespół, przed cięciem): porównanie z wzorcem — kształt nosa, oczy i blizny, broda (kolor, długość, liczba warkoczy),")
    A("   nakrycie głowy, haft, liczba i kolor guzików, proporcje 3,4 głowy. Rozjazd = karta odrzucona, nie łatana.")
    A("8. **Modułowość tłumu:** głowy (G1-P05/P07) × brody (G1-P06) × nakrycia (G1-P10) × stroje ról (G1-P12…P29) × akcenty stanu (G1-P11).")
    A("   Tłum nie potrzebuje kart tożsamości — wystarczy, że wszystkie moduły mają tę samą skalę i ten sam kąt profilu.")
    A("")
    A("**Stałe opisy postaci (wpisane w prompty):**")
    A("| Postać | Gdzie wzorzec | Najważniejsze cechy do kontroli |")
    A("|---|---|---|")
    keyfeat = {
        'gostomir': ('G1-P01', 'ślepe lewe oko z blizną, biała broda w 3 warkoczach × 3 żelazne pierścienie, hełm z koroną i kitą karmazynową, żupan `#5A2E2A`, Młot Pamięci z krążkiem'),
        'dzierzko': ('G1-W01', 'najszersze barki, przygarbiony, blizna od oparzenia na prawym policzku, szare płótno bez akcentu, tarcza z wypaloną „8”'),
        'ludmir': ('G1-W04', 'okulary, broda-łopata z mosiężnym koralikiem, płaszcz `#344A40` z kieszonkami na wagi, laska z ołowianą gałką'),
        'cichoslaw': ('G1-W07', 'łysina z wiankiem siwych włosów, cienka broda za pasem, szara szata z białym kołnierzem, kamerton'),
        'swietoslawa': ('G3-S01', 'najprostsza postawa, warkocze wokół głowy pod srebrnym diademem, płaszcz `#6A3436` do ziemi, sztylet'),
        'wolf': ('G1-S01', 'szaro-bura sierść z ciemnym siodłem, kryza na szyi, bursztynowe oczy, blizny na pysku'),
    }
    for k, v in LOCK.items():
        if k in keyfeat:
            A(f"| {k} | {keyfeat[k][0]} | {keyfeat[k][1]} |")
    for k, w, f in KEYFEAT_EXTRA:
        A(f"| {k} | {w} | {f} |")
    A("")
    A("## 5a. Najkrótsza ścieżka do M4 (kolejność na start)")
    A("1. **G1-P01** Gostomir — tożsamość → **G1-P02, P03, P04** (części i twarze) → **G1-R01, R02** (portrety).")
    A("2. **G1-P05, P06, P07, P09** (głowy, brody, dłonie) → **G1-P10** (nakrycia) → **G1-P12, P13** (hajer ♂/♀) i **G1-P28** (zastawny ♂).")
    A("3. **G1-U01…U14** (trzej kandydaci na Ucznia Lampy: tożsamość, części, portrety 1/2) → **G1-W01…W03** (Dzierżko, świadek zawału) → **G1-S01, S02** (wilk) → **G1-E01, E04, E05** (narzędzia, ładunki, światła).")
    A("4. **G1-I01** jako wzorzec ikon → pozostałe arkusze G1-I.")
    A("5. Reszta G1 (P1) przed startem M4; G1-D… dopiero po decyzji „kod czy obraz”.")
    A("")
    A("## 6. Checklista jakości obrazu (przed zapisaniem)")
    A("- [ ] tło jednolite magenta (lub zielone, gdy prompt tak mówi), bez faktury, winiety i cieni; brak białych zakładek i obwódek")
    A("- [ ] liczba części / ikon zgodna z listą; nic się nie styka ani nie nachodzi")
    A("- [ ] profil w prawo; ramię i przedramię osobno; zaokrąglone zakładki w stawach; części kompletne w miejscach zasłoniętych")
    A("- [ ] kontur zamknięty wokół każdej części; płaskie światło; płomienie bez poświaty")
    A("- [ ] zero napisów, cyfr, podpisów i znaków wodnych (wyjątek: wypalona „8” na tarczy Dzierżka)")
    A("- [ ] postać zgodna z wzorcem (§5 pkt 7); skala zgodna z załączoną kartą")
    A("- [ ] co najmniej 2048 px na dłuższym boku (jeśli Gemini daje mniej — powiększenie bezstratne przed cięciem, zanotować w nazwie pliku `-up2x`)")
    A("")
    # groups
    A("## 7. Grupy wg harmonogramu")
    A("Grupy idą za `docs/team/PRODUCTION.md`: M4 pionowy wycinek → M5 pełna progresja → M6 drużyna i finał → M7 szlif.")
    A("Priorytety: **P0** blokuje kamień milowy · **P1** potrzebne w kamieniu milowym · **P2** wzbogaca · **P3** opcjonalne.")
    A("Kolumna „obrazy” liczy obrazy zaakceptowane. Wiersze **DO DECYZJI** dotyczą rzeczy, które dziś robi kod (budowle, rekwizyty, UI, tła) —")
    A("liczone osobno; generować dopiero po decyzji właściciela (albo jako koncept dla zespołu).")
    A("")
    tot = [0, 0, 0]
    summary = []
    for gid, name, km, scope, files in groups:
        allE = [e for es in files.values() for e in es]
        f, d, r = counts(allE)
        tot[0] += f; tot[1] += d; tot[2] += r
        summary.append((gid, name, km, len(allE), f, d, r))
        A(f"### {gid} — {name} · {km}")
        A(scope)
        A("")
        A("| id | co | format | obrazy | priorytet | plik |")
        A("|---|---|---|---|---|---|")
        for fname, es in files.items():
            for e in es:
                flag = ' **(DO DECYZJI)**' if e.decision else (' *(referencja)*' if e.ref else '')
                A(f"| {e.id} | {e.title}{flag} | {e.fmt} | {e.n} | {e.prio} | [`{e.file}`]({e.file}) |")
        A("")
        A(f"**Licznik {gid}:** {f} obrazów do produkcji + {d} do decyzji (kod czy obraz) + {r} referencyjne = **{f + d + r}**.")
        A("")
    A("## 8. Liczniki łącznie")
    A("| Grupa | Nazwa | Kamień milowy | pozycji | do produkcji | do decyzji | referencje | razem |")
    A("|---|---|---|---|---|---|---|---|")
    for gid, name, km, ne, f, d, r in summary:
        A(f"| {gid} | {name} | {km} | {ne} | {f} | {d} | {r} | {f + d + r} |")
    A(f"| **Σ** | | | {sum(s[3] for s in summary)} | **{tot[0]}** | **{tot[1]}** | **{tot[2]}** | **{sum(tot)}** |")
    A("")
    A("Pokrycie danych z `src/content/` (ikony): każdy surowiec, drop, trofeum, materiał i przedmiot ma dokładnie jedno miejsce w arkuszach ikon")
    A("(sprawdzane skryptem generatora katalogu przy każdej zmianie); przedmioty noszone mają dodatkowo części do wycinanki.")
    A("")
    A("## 9. Checklista do odhaczania")
    for gid, name, km, scope, files in groups:
        A(f"### {gid} — {name}")
        for fname, es in files.items():
            for e in es:
                flag = ' (DO DECYZJI)' if e.decision else (' (referencja)' if e.ref else '')
                A(f"- [ ] **{e.id}** {e.title}{flag} — {e.n} obr., {e.prio}")
        A("")
    A("## 10. Do decyzji właściciela")
    for line in DECISIONS:
        A(f"- {line}")
    A("")
    return "\n".join(L)


KEYFEAT_EXTRA = [
    ('bogna', 'G1-U01', 'kandydatka na Ucznia Lampy: piegi, zadarty nos, rudy warkocz z brązowym pierścieniem, strój hajerki `#7E6446`, kitka ochrowa'),
    ('radosz', 'G1-U06', 'kandydat na Ucznia Lampy: zapadnięte policzki, czarna broda z jednym warkoczykiem, szare płótno zastawnego, łuczywo'),
    ('wszebor', 'G1-U11', 'kandydat na Ucznia Lampy: bardzo młody, duże uszy, meszek brody, szata nowicjusza do kolan z białym sznurkiem'),
    ('warzyk', 'G1-U16', 'okrągły jak beczka, łysy, ogromne siwe wąsy i rozwidlona broda, czerwony nos, fartuch, warząchew, baryłka'),
    ('wilga', 'G3-T01', 'wysoka i smukła (1,55 m), boso, warkocze z korzeniami i bursztynem `#E0A030`, kij z porożem 1,7 m, mech `#4E5636`'),
    ('bolko', 'G3-T06', 'najwęższy (1,2 m), czapka na bakier, jedyny czerwony szal `#B0302A`, torba na dokumenty na ukos'),
    ('mirosz', 'G3-T11', 'najszerszy i najokrąglejszy, łysy, broda w węzeł, ślad po oderwanym naszyciu, atrament `#2A3A6A`, dwa toporki na plecach'),
    ('iskra', 'G3-T16', 'gnomka 0,95 m, gogle z PIĘCIOMA soczewkami, rude włosy związane drutem, patyna `#3E6A62`, fioletowa bańka (tło zielone)'),
    ('drahomira', 'G3-T21', 'sylwetka-kolumna 1,45 m, krótkie siwe włosy, szata do ziemi z pierścieniami fal, pięć kamertonów'),
    ('zarko', 'G3-T26', 'szara skóra `#8A8580`, oczy-żar `#FF7A2A`, nagi tors w bliznach, rozbita obroża, młot z obsydianu — wzorzec Popielnych'),
    ('magda', 'G3-N01', 'mała, zgarbiona, mleczne oczy, warstwy chust, pęk kluczy, laska'),
    ('popielni / Popielica / Popiela', 'G4-F01, F05, F08', 'cechy ludu z karty Żarka; Popielica: łysa, korona z odłamków obsydianu; Popiela: kaptur zwiadowcy, blizny od piły na dłoniach'),
    ('odźwierny', 'G4-B07', '3 m, czarny łupek bez spoin, żyły lśnitu `#6FF0FF`, twarz bez rysów, klucz-pierścień'),
    ('raróg', 'G4-R01', 'czarny płomień z purpurowo-karmazynową obwódką, szkielet z czarnego złota z kajdanami, płachty popiołu w górę, ~20× wzrost krasnoluda (tło zielone)'),
]

DECISIONS = [
    "**Budowle, rekwizyty, infrastruktura, UI i tła: kod czy obraz?** Dziś wszystko poza krasnoludami robi kod (decyzja 2026-12-05 zmienia CHARTER §4 tylko dla postaci). "
    "Wiersze DO DECYZJI mają gotowe prompty — mogą posłużyć jako koncept dla zespołu nawet przy wyborze kodu. Rekomendacja: turniej na jednej budowli (Dymarka G1-D10: kod vs obraz) przed decyzją dla całości.",
    "**Stworzenia jako wycinanka?** Katalog zakłada, że stworzenia idą tą samą ścieżką co krasnoludy (karty części na rigu). Jeśli właściciel woli kod dla potworów, karty wzorcowe zostają jako koncepty.",
    "**Następca (Uczeń Lampy):** katalog idzie za propozycją quest-designera (`docs/narrative/quests/samouczek-gostomir.md` §4, do akceptacji lead-narrative): trzech kandydatów do wyboru przez gracza — Bogna, Radosz, Wszebor — każdy z pełnym zestawem (G1-U01…U15). Jeśli obsada się zmieni, te karty do podmiany. Jeśli gracz ma wybierać także płeć następcy, każdy kandydat potrzebuje drugiej wersji (+15 obrazów).",
    "**Świętosława** nie występuje w samouczku (tylko list króla) — jej karty przeniosłem do G3 (G3-S01…S04) z priorytetem P0, bo jest potrzebna od KM1 w Akcie I.",
    "**Bossowie Aktów I–II w G2, nie w G4** — umieściłem ich przy biomach, w których walczy się z nimi (Wilczy Herszt i Królowa Nietoperzy w Akcie I). G4 trzyma bossów głębin i Raroga.",
    "**Krasnoludki bez brody** — jak na karcie właściciela `karta-czesci-k.jpg`; biblia tego nie przesądza.",
    "**Rozdzielczość:** jeśli Gemini nie daje 2048 px, czy zespół może powiększać (upscaler lokalny) przed cięciem?",
]


def coverage(groups):
    import re
    want = {}
    src = os.path.join(ROOT, 'src', 'content', 'resources.ts')
    for line in open(src):
        m = re.match(r"^(raw|drop|mat|item)\('([a-z_0-9]+)'", line)
        if m:
            want[m.group(2)] = m.group(1)
    seen = {}
    for gid, name, km, scope, files in groups:
        for es in files.values():
            for e in es:
                icons = getattr(e, 'icons', None)
                if icons is None:
                    continue
                n = int(e.fmt.split('(')[1].split(')')[0])
                assert len(icons) == n, (e.id, len(icons), n)
                for i in icons:
                    if i is None:
                        continue
                    assert i in want, ('unknown id', e.id, i)
                    assert i not in seen, ('duplicate', i, e.id, seen[i])
                    seen[i] = e.id
    missing = [k for k in want if k not in seen]
    return len(want), len(seen), missing


if __name__ == '__main__':
    groups = load()
    tot, cov, missing = coverage(groups)
    print('icon coverage', cov, '/', tot, 'missing', len(missing))
    write_files(groups)
    with open(os.path.join(OUT, 'KATALOG.md'), 'w') as f:
        f.write(katalog(groups))
    for gid, name, km, scope, files in groups:
        allE = [e for es in files.values() for e in es]
        print(gid, len(allE), counts(allE))
