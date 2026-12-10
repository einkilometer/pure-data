# randseq

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/randseq.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/randseq.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/randseq.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 58 |
| Verbindungen | 68 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 3 |

## Beschreibung

_(keine Kommentare im Patch)_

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

inlet numbOfSteps
└─▶ floatatom #28  (inlet 0: Wert)
    ├─▶ array size \$0-array  (inlet 0)
    ├─▶ f 16 #19  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    │   └─▶ t f b  (inlet 0: Wert)
    │       ├─▶ until #3  (inlet 0: Anzahl)
    │       │   └─▶ t b b #2  (inlet 0: Wert)
    │       │       ├─▶ random 12  (inlet 0: Bang (heiß))
    │       │       │   └─▶ + 0  (inlet 0: Wert (heiß))
    │       │       │       ├─▶ array set \$0-array  (inlet 0)
    │       │       │       └─▶ array set \$0-array2 #42  (inlet 0)
    │       │       └─▶ f #0  (inlet 0: setzen und ausgeben (heiß))
    │       │           ├─▶ + 1 #1  (inlet 0: Wert (heiß))
    │       │           │   └─▶ f #0  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    │       │           ├─▶ array set \$0-array  (inlet 1)
    │       │           └─▶ array set \$0-array2 #42  (inlet 1)
    │       └─▶ msg „0“ #5  (inlet 0: Bang löst Ausgabe aus)
    │           └─▶ f #0  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    ├─▶ array size \$0-array2  (inlet 0)
    └─▶ f 16 #34  (inlet 1: nur setzen, ohne Ausgabe (kalt))
        └─▶ until #35  (inlet 0: Anzahl)
            └─▶ f #38  (inlet 0: setzen und ausgeben (heiß))
                ├─▶ + 1 #39  (inlet 0: Wert (heiß))
                │   └─▶ f #38  (inlet 1: nur setzen, ohne Ausgabe (kalt))
                └─▶ t f f  (inlet 0: Wert)
                    ├─▶ array get \$0-array  (inlet 0)
                    │   ├─▶ floatatom #53  (inlet 0: Wert)
                    │   └─▶ * 1  (inlet 0: Wert (heiß))
                    │       ├─▶ floatatom #54  (inlet 0: Wert)
                    │       └─▶ array set \$0-array2 #43  (inlet 0)
                    └─▶ array set \$0-array2 #43  (inlet 1)

inlet rndRange
└─▶ max 0  (inlet 0: Wert (heiß))
    └─▶ floatatom #11  (inlet 0: Wert)
        └─▶ random 12  (inlet 1: Bereich N (kalt))

inlet offset
└─▶ floatatom #14  (inlet 0: Wert)
    └─▶ + 0  (inlet 1: Summand (kalt))

inlet gen
└─▶ bng #25  (inlet 0: beliebige Nachricht → Bang)
    └─▶ t b b #52  (inlet 0: Wert)
        ├─▶ floatatom #17  (inlet 0: Wert)
        │   └─▶ t b b b f  (inlet 0: Wert)
        │       ├─▶ bng #29  (inlet 0: beliebige Nachricht → Bang)
        │       │   └─▶ array get \$0-array2  (inlet 0)
        │       │       └─▶ outlet  (inlet 0: Wert)
        │       ├─▶ f 16 #34  (inlet 0: setzen und ausgeben (heiß))
        │       ├─▶ msg „0“ #40  (inlet 0: Bang löst Ausgabe aus)
        │       │   └─▶ f #38  (inlet 1: nur setzen, ohne Ausgabe (kalt))
        │       └─▶ * 1  (inlet 1: Faktor (kalt))
        └─▶ f 16 #19  (inlet 0: setzen und ausgeben (heiß))

loadbang #27
└─▶ t b b b  (inlet 0: Wert)
    ├─▶ f 16 #19  (inlet 0: setzen und ausgeben (heiß))
    ├─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ sel 0 #26  (inlet 0: Wert)
    │       └─▶ floatatom #28  (inlet 0: Wert)
    ├─▶ f \$2  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ sel 0 #13  (inlet 0: Wert)
    │       └─▶ floatatom #14  (inlet 0: Wert)
    ├─▶ f \$3  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ sel 0 #10  (inlet 0: Wert)
    │       └─▶ floatatom #11  (inlet 0: Wert)
    ├─▶ f \$4  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ sel 0 #16  (inlet 0: Wert)
    │       ├─▶ msg „1“ #51  (inlet 0: Bang löst Ausgabe aus)
    │       │   └─▶ floatatom #17  (inlet 0: Wert)
    │       └─▶ floatatom #17  (inlet 0: Wert)
    └─▶ bng #29  (inlet 0: beliebige Nachricht → Bang)

inlet send
└─▶ bng #29  (inlet 0: beliebige Nachricht → Bang)

loadbang #47
└─▶ msg „1“ #45  (inlet 0: Bang löst Ausgabe aus)
    └─▶ array get \$0-array  (inlet 1)

inlet expand
└─▶ floatatom #17  (inlet 0: Wert)
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `*` — Multiplikation · Inlets: 0: Wert (heiß) · 1: Faktor (kalt)
- `+` — Addition · Inlets: 0: Wert (heiß) · 1: Summand (kalt)
- `array` — Datenarray (Tabelle im Graph) · Inlets: —
- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `f` — speichert einen Wert · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen, ohne Ausgabe (kalt)
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `inlet` — Eingang eines Unterpatches · Inlets: —
- `loadbang` — sendet beim Laden des Patches einen Bang · Inlets: —
- `max` — größerer der beiden Werte · Inlets: 0: Wert (heiß) · 1: Vergleichswert (kalt)
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `outlet` — Ausgang eines Unterpatches · Inlets: 0: Wert
- `random` — Zufallszahl 0..N-1 · Inlets: 0: Bang (heiß) · 1: Bereich N (kalt)
- `restore` — Unterpatch/Graph (Box, deren Inhalt separat liegt) · Inlets: 0: je nach Inhalt
- `sel` — vergleicht die Eingabe, feuert den passenden Outlet · Inlets: 0: Wert
- `t` — verteilt die Eingabe auf mehrere Outlets · Inlets: 0: Wert
- `until` — wiederholt einen Bang N-mal · Inlets: 0: Anzahl · 1: Start-Bang

## Objekte

- `f` ×2
- `+ 1` ×2
- `t b b` ×2
- `until` ×2
- `t f b`
- `0` ×2
- `inlet numbOfSteps`
- `array size \$0-array`
- `max 0`
- `sel 0` ×4
- `5 0 0 0 - - - 0` ×6
- `inlet rndRange`
- `inlet offset`
- `array set \$0-array`
- `f 16` ×2
- `f \$1`
- `f \$4`
- `+ 0`
- `random 12`
- `inlet gen`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000`
- `loadbang` ×2
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc`
- `inlet send`
- `outlet`
- `f \$2`
- `f \$3`
- `array get \$0-array`
- `* 1`
- `array set \$0-array2` ×2
- `array get \$0-array2`
- `1` ×2
- `t f f`
- `inlet expand`
- `t b b b f`
- `array size \$0-array2`
- `t b b b`

