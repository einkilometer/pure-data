# drums~

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/drums~.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/drums~.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/drums~.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 89 |
| Verbindungen | 92 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

kick
Snare
Hats closed
K level 0-127
S level 0-127
H level 0-127

## Ablauf

> **Wie das zu lesen ist:** jede Zeile ist eine Verbindung im Patch —
> links das sendende Objekt, rechts das empfangende. `(inlet N: …)` nennt den
> Eingang, an dem die Verbindung landet, und was er bedeutet. Die Einrückung
> zeigt, was das angesprochene Objekt daraufhin weiterreicht; ein Objekt kann
> mehrere Ausgänge haben, deshalb entstehen Bäume.
>
> Pd setzt bei mehreren Eingängen zuerst den **rechten** und löst mit dem
> **linken** die Ausgabe aus („heiß“/„kalt“) — diese Reihenfolge ist Teil der
> Funktion eines Patches, nicht bloß eine Zeichenreihenfolge.

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet #6
└─▶ + 0.5  (inlet 0: Wert (heiß))
    └─▶ int  (inlet 0: setzen und ausgeben (heiß))
        └─▶ sel 36 38 42  (inlet 0: Wert)
            ├─▶ bng #2  (inlet 0: beliebige Nachricht → Bang)
            │   ├─▶ msg „150 1 , 50 70 5“  (inlet 0: Bang löst Ausgabe aus)
            │   │   └─▶ vline~ #1  (inlet 0: Zielwert, Dauer, Verzögerung als Liste)
            │   │       └─▶ osc~  (inlet 0: Frequenz)
            │   │           └─▶ *~ #3  (inlet 0: Signal)
            │   └─▶ f #18  (inlet 0: setzen und ausgeben (heiß))
            │       └─▶ * 10 #8  (inlet 0: Wert (heiß))
            │           ├─▶ * #9  (inlet 1: Faktor (kalt))
            │           │   └─▶ / 100 #10  (inlet 0: Wert (heiß))
            │           └─▶ * #9  (inlet 0: Wert (heiß))
            ├─▶ bng #34  (inlet 0: beliebige Nachricht → Bang)
            │   └─▶ f #35  (inlet 0: setzen und ausgeben (heiß))
            │       └─▶ * 10 #28  (inlet 0: Wert (heiß))
            │           ├─▶ * #29  (inlet 1: Faktor (kalt))
            │           │   └─▶ / 100 #30  (inlet 0: Wert (heiß))
            │           └─▶ * #29  (inlet 0: Wert (heiß))
            ├─▶ bng #51  (inlet 0: beliebige Nachricht → Bang)
            │   └─▶ f #52  (inlet 0: setzen und ausgeben (heiß))
            │       └─▶ * 10 #48  (inlet 0: Wert (heiß))
            │           ├─▶ * #49  (inlet 1: Faktor (kalt))
            │           │   └─▶ / 100 #50  (inlet 0: Wert (heiß))
            │           └─▶ * #49  (inlet 0: Wert (heiß))

loadbang #12
└─▶ t b b #14  (inlet 0: Wert)
    ├─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ sel 0 #15  (inlet 0: Wert)
    │       └─▶ floatatom #17  (inlet 0: Wert)
    │           └─▶ f #18  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    └─▶ msg „1“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ floatatom #17  (inlet 0: Wert)

noise~ #21
└─▶ lop~ 3000  (inlet 0: Signal)
    └─▶ hip~ 1000  (inlet 0: Signal)
        └─▶ *~ #19  (inlet 0: Signal)
            └─▶ outlet~  (inlet 0: Audiosignal)

osc~ 180
└─▶ *~ 0.5  (inlet 0: Signal)
    └─▶ *~ #19  (inlet 0: Signal)

inlet #26
└─▶ bng #34  (inlet 0: beliebige Nachricht → Bang)

loadbang #36
└─▶ t b b #37  (inlet 0: Wert)
    ├─▶ f \$2  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ sel 0 #38  (inlet 0: Wert)
    │       └─▶ floatatom #39  (inlet 0: Wert)
    │           └─▶ f #35  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    └─▶ msg „0.9“ #77  (inlet 0: Bang löst Ausgabe aus)
        └─▶ floatatom #39  (inlet 0: Wert)

noise~ #43
└─▶ hip~ 20000  (inlet 0: Signal)
    └─▶ hip~ 10000  (inlet 0: Signal)
        └─▶ *~ #41  (inlet 0: Signal)
            └─▶ *~ 1.7  (inlet 0: Signal)
                └─▶ outlet~  (inlet 0: Audiosignal)

inlet #46
└─▶ bng #51  (inlet 0: beliebige Nachricht → Bang)

loadbang #53
└─▶ t b b #54  (inlet 0: Wert)
    ├─▶ f \$3  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ sel 0 #55  (inlet 0: Wert)
    │       └─▶ floatatom #56  (inlet 0: Wert)
    │           └─▶ f #52  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    └─▶ msg „0.9“ #78  (inlet 0: Bang löst Ausgabe aus)
        └─▶ floatatom #56  (inlet 0: Wert)

inlet #60
└─▶ clip 0 127 #80  (inlet 0: Wert)
    └─▶ / 127 #83  (inlet 0: Wert (heiß))
        └─▶ s \$0-kvol  (inlet 0: Nachricht)

r \$0-kvol
└─▶ f #18  (inlet 1: nur setzen, ohne Ausgabe (kalt))

inlet #63
└─▶ clip 0 127 #81  (inlet 0: Wert)
    └─▶ / 127 #84  (inlet 0: Wert (heiß))
        └─▶ s \$0-svol  (inlet 0: Nachricht)

inlet #64
└─▶ clip 0 127 #82  (inlet 0: Wert)
    └─▶ / 127 #85  (inlet 0: Wert (heiß))
        └─▶ s \$0-hvol  (inlet 0: Nachricht)

r \$0-svol
└─▶ f #35  (inlet 1: nur setzen, ohne Ausgabe (kalt))

r \$0-hvol
└─▶ f #52  (inlet 1: nur setzen, ohne Ausgabe (kalt))
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `*` — Multiplikation · Inlets: 0: Wert (heiß) · 1: Faktor (kalt)
- `*~` — Multiplikation von Signalen (z. B. Gain) · Inlets: 0: Signal · 1: Faktor
- `+` — Addition · Inlets: 0: Wert (heiß) · 1: Summand (kalt)
- `/` — Division · Inlets: 0: Wert (heiß) · 1: Divisor (kalt)
- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `clip` — begrenzt Werte auf [min, max] · Inlets: 0: Wert · 1: untere Grenze · 2: obere Grenze
- `f` — speichert einen Wert · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen, ohne Ausgabe (kalt)
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `hip~` — Hochpass · Inlets: 0: Signal · 1: Grenzfrequenz
- `inlet` — Eingang eines Unterpatches · Inlets: —
- `int` — speichert eine Ganzzahl (wie f, rundet) · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen (kalt)
- `loadbang` — sendet beim Laden des Patches einen Bang · Inlets: —
- `lop~` — Tiefpass · Inlets: 0: Signal · 1: Grenzfrequenz
- `max` — größerer der beiden Werte · Inlets: 0: Wert (heiß) · 1: Vergleichswert (kalt)
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `noise~` — weißes Rauschen · Inlets: 0: Seed (Nachricht)
- `osc~` — Sinusoszillator · Inlets: 0: Frequenz
- `outlet~` — Signal-Ausgang eines Unterpatches · Inlets: 0: Audiosignal
- `r` — Empfänger eines globalen Namens · Inlets: —
- `s` — Sender an globalen Namen · Inlets: 0: Nachricht
- `sel` — vergleicht die Eingabe, feuert den passenden Outlet · Inlets: 0: Wert
- `t` — verteilt die Eingabe auf mehrere Outlets · Inlets: 0: Wert
- `vline~` — präzise Audio-Rampe mit Zeitplan · Inlets: 0: Zielwert, Dauer, Verzögerung als Liste

## Objekte

- `osc~`
- `vline~` ×4
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000` ×2
- `*~` ×5
- `inlet` ×6
- `outlet~`
- `* 10` ×3
- `*` ×3
- `/ 100` ×3
- `max 0.1`
- `loadbang` ×3
- `f \$1`
- `t b b` ×3
- `sel 0` ×3
- `1`
- `5 0 0 0 - - - 0` ×3
- `f` ×3
- `noise~` ×2
- `*~ 0.5`
- `osc~ 180`
- `hip~ 1000`
- `max 0` ×2
- `lop~ 3000`
- `+ 500`
- `* 3000`
- `f \$2`
- `hip~ 20000`
- `hip~ 10000`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc`
- `f \$3`
- `\$1 \, 0 100 1`
- `r \$0-kvol`
- `s \$0-kvol`
- `s \$0-svol`
- `s \$0-hvol`
- `r \$0-svol`
- `r \$0-hvol`
- `150 1 \, 50 70 5`
- `\$1 1 \, 0 300 1`
- `sel 36 38 42`
- `\$1 1 \, 0 260 1`
- `int`
- `+ 0.5`
- `0.9` ×2
- `*~ 1.7`
- `clip 0 127` ×3
- `/ 127` ×3

