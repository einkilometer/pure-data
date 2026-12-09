# randseq

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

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
    │               ├─▶ + 1 #1  (inlet 0: Wert (heiß))  … bereits oben
    │               ├─▶ array set \$0-array  (inlet 1)  … bereits oben
    │               └─▶ array set \$0-array2 #42  (inlet 1)  … bereits oben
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
            └─▶ + 0  (inlet 0: Wert (heiß))  … bereits oben

inlet offset
└─▶ floatatom #14  (inlet 0: Wert)
    └─▶ + 0  (inlet 1: Summand (kalt))
        ├─▶ array set \$0-array  (inlet 0)  … bereits oben
        └─▶ array set \$0-array2 #42  (inlet 0)  … bereits oben

inlet gen
└─▶ bng #25  (inlet 0: beliebige Nachricht → Bang)
    └─▶ t b b #52  (inlet 0: Wert)
        ├─▶ floatatom #17  (inlet 0: Wert)
        │   └─▶ t b b b f  (inlet 0: Wert)
        │       ├─▶ bng #29  (inlet 0: beliebige Nachricht → Bang)
        │       │   └─▶ array get \$0-array2  (inlet 0)
        │       │       └─▶ outlet  (inlet 0: Wert)
        │       ├─▶ f 16 #34  (inlet 0: setzen und ausgeben (heiß))
        │       │   └─▶ until #35  (inlet 0: Anzahl)  … bereits oben
        │       ├─▶ msg „0“ #40  (inlet 0: Bang löst Ausgabe aus)
        │       │   └─▶ f #38  (inlet 1: nur setzen, ohne Ausgabe (kalt))
        │       │       ├─▶ + 1 #39  (inlet 0: Wert (heiß))  … bereits oben
        │       │       └─▶ t f f  (inlet 0: Wert)  … bereits oben
        │       └─▶ * 1  (inlet 1: Faktor (kalt))
        │           ├─▶ floatatom #54  (inlet 0: Wert)  … bereits oben
        │           └─▶ array set \$0-array2 #43  (inlet 0)  … bereits oben
        └─▶ f 16 #19  (inlet 0: setzen und ausgeben (heiß))
            └─▶ t f b  (inlet 0: Wert)  … bereits oben

loadbang #27
└─▶ t b b b  (inlet 0: Wert)
    ├─▶ f 16 #19  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ t f b  (inlet 0: Wert)  … bereits oben
    ├─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ sel 0 #26  (inlet 0: Wert)
    │       └─▶ floatatom #28  (inlet 0: Wert)
    │           ├─▶ array size \$0-array  (inlet 0)  … bereits oben
    │           ├─▶ f 16 #19  (inlet 1: nur setzen, ohne Ausgabe (kalt))  … bereits oben
    │           ├─▶ array size \$0-array2  (inlet 0)  … bereits oben
    │           └─▶ f 16 #34  (inlet 1: nur setzen, ohne Ausgabe (kalt))  … bereits oben
    ├─▶ f \$2  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ sel 0 #13  (inlet 0: Wert)
    │       └─▶ floatatom #14  (inlet 0: Wert)
    │           └─▶ + 0  (inlet 1: Summand (kalt))  … bereits oben
    ├─▶ f \$3  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ sel 0 #10  (inlet 0: Wert)
```

_(Darstellung gekürzt — der Patch hat mehr als 90 Kanten)_

**Beteiligte Klassen**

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

