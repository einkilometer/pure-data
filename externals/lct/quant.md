# quant

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/quant.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/quant.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/quant.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 101 |
| Verbindungen | 124 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 3 |

## Beschreibung

List
Compare number to those in a list - return boolean result
Andrew R. Brown - byron bay , 2017
test
Quantise a number to a list of numbers (range within 0-12)
List
empty list
Andrew R. Brown , byron bay , 2017 , updated 2021

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet pitch
└─▶ int  (inlet 0: setzen und ausgeben (heiß))
    └─▶ floatatom #4  (inlet 0: Wert)
        └─▶ f #9  (inlet 0: setzen und ausgeben (heiß))
            ├─▶ - 1  (inlet 0: Wert (heiß))
            │   └─▶ f #9  (inlet 1: nur setzen, ohne Ausgabe (kalt))
            └─▶ t f f  (inlet 0: Wert)
                ├─▶ % 12  (inlet 0: Wert (heiß))
                │   └─▶ Unterpatch #3  (inlet 0: je nach Inhalt)
                │       └─▶ sel 1  (inlet 0: Wert)
                │           ├─▶ bng #6  (inlet 0: beliebige Nachricht → Bang)
                │           └─▶ bng #7  (inlet 0: beliebige Nachricht → Bang)
                └─▶ f #11  (inlet 1: nur setzen, ohne Ausgabe (kalt))
                    └─▶ floatatom #12  (inlet 0: Wert)
                        └─▶ outlet  (inlet 0: Wert)

inlet scale
└─▶ Unterpatch #16  (inlet 0: je nach Inhalt)
    └─▶ t b a  (inlet 0: Wert)
        ├─▶ bng #19  (inlet 0: beliebige Nachricht → Bang)
        │   └─▶ msg „0 2 4 5 7 9 0 0 0 0 0 0“ #17  (inlet 0: Bang löst Ausgabe aus)
        │       └─▶ Unterpatch #3  (inlet 1)
        │           └─▶ sel 1  (inlet 0: Wert)  … bereits oben
        └─▶ msg „0 2 4 5 7 9 0 0 0 0 0 0“ #17  (inlet 0: Bang löst Ausgabe aus)
            └─▶ Unterpatch #3  (inlet 1)  … bereits oben

msg „60 62 64 65 67“
└─▶ Unterpatch #16  (inlet 0: je nach Inhalt)
    └─▶ t b a  (inlet 0: Wert)  … bereits oben

loadbang
├─▶ f \$2  (inlet 0: setzen und ausgeben (heiß))
│   └─▶ pack 0 0 0 0 0 0 0 0 0 0 0 0  (inlet 1: Wert 2 (kalt))
│       └─▶ msg „set \$1 \$2 \$3 \$4 \$5 \$6 \$7 \$8 \$9 “  (inlet 0: Bang löst Ausgabe aus)
│           └─▶ msg „0 2 4 5 7 9 0 0 0 0 0 0“ #36  (inlet 0: Bang löst Ausgabe aus)
│               └─▶ Unterpatch #16  (inlet 0: je nach Inhalt)
│                   └─▶ t b a  (inlet 0: Wert)  … bereits oben
├─▶ f \$3  (inlet 0: setzen und ausgeben (heiß))
│   └─▶ pack 0 0 0 0 0 0 0 0 0 0 0 0  (inlet 2: Wert 3 (kalt))
│       └─▶ msg „set \$1 \$2 \$3 \$4 \$5 \$6 \$7 \$8 \$9 “  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
├─▶ f \$4  (inlet 0: setzen und ausgeben (heiß))
│   └─▶ pack 0 0 0 0 0 0 0 0 0 0 0 0  (inlet 3)
│       └─▶ msg „set \$1 \$2 \$3 \$4 \$5 \$6 \$7 \$8 \$9 “  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
├─▶ f \$5  (inlet 0: setzen und ausgeben (heiß))
│   └─▶ pack 0 0 0 0 0 0 0 0 0 0 0 0  (inlet 4)
│       └─▶ msg „set \$1 \$2 \$3 \$4 \$5 \$6 \$7 \$8 \$9 “  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
├─▶ f \$6  (inlet 0: setzen und ausgeben (heiß))
│   └─▶ pack 0 0 0 0 0 0 0 0 0 0 0 0  (inlet 5)
│       └─▶ msg „set \$1 \$2 \$3 \$4 \$5 \$6 \$7 \$8 \$9 “  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
├─▶ f \$7  (inlet 0: setzen und ausgeben (heiß))
│   └─▶ pack 0 0 0 0 0 0 0 0 0 0 0 0  (inlet 6)
│       └─▶ msg „set \$1 \$2 \$3 \$4 \$5 \$6 \$7 \$8 \$9 “  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
├─▶ f \$8  (inlet 0: setzen und ausgeben (heiß))
│   └─▶ pack 0 0 0 0 0 0 0 0 0 0 0 0  (inlet 7)
│       └─▶ msg „set \$1 \$2 \$3 \$4 \$5 \$6 \$7 \$8 \$9 “  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
├─▶ f \$9  (inlet 0: setzen und ausgeben (heiß))
│   └─▶ pack 0 0 0 0 0 0 0 0 0 0 0 0  (inlet 8)
│       └─▶ msg „set \$1 \$2 \$3 \$4 \$5 \$6 \$7 \$8 \$9 “  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
├─▶ f \$10  (inlet 0: setzen und ausgeben (heiß))
│   └─▶ pack 0 0 0 0 0 0 0 0 0 0 0 0  (inlet 9)
│       └─▶ msg „set \$1 \$2 \$3 \$4 \$5 \$6 \$7 \$8 \$9 “  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
├─▶ f \$11  (inlet 0: setzen und ausgeben (heiß))
│   └─▶ pack 0 0 0 0 0 0 0 0 0 0 0 0  (inlet 10)
│       └─▶ msg „set \$1 \$2 \$3 \$4 \$5 \$6 \$7 \$8 \$9 “  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
├─▶ f \$12  (inlet 0: setzen und ausgeben (heiß))
│   └─▶ pack 0 0 0 0 0 0 0 0 0 0 0 0  (inlet 11)
│       └─▶ msg „set \$1 \$2 \$3 \$4 \$5 \$6 \$7 \$8 \$9 “  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
├─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
│   └─▶ pack 0 0 0 0 0 0 0 0 0 0 0 0  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
│       └─▶ msg „set \$1 \$2 \$3 \$4 \$5 \$6 \$7 \$8 \$9 “  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
└─▶ msg „0 2 4 5 7 9 0 0 0 0 0 0“ #36  (inlet 0: Bang löst Ausgabe aus)
    └─▶ Unterpatch #16  (inlet 0: je nach Inhalt)  … bereits oben
```

**Beteiligte Klassen**

- `%` — Modulo (Rest) · Inlets: 0: Wert (heiß) · 1: Teiler (kalt)
- `-` — Subtraktion · Inlets: 0: Wert (heiß) · 1: Subtrahend (kalt)
- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `f` — speichert einen Wert · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen, ohne Ausgabe (kalt)
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `inlet` — Eingang eines Unterpatches · Inlets: —
- `int` — speichert eine Ganzzahl (wie f, rundet) · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen (kalt)
- `loadbang` — sendet beim Laden des Patches einen Bang · Inlets: —
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `outlet` — Ausgang eines Unterpatches · Inlets: 0: Wert
- `pack` — bündelt Werte zu einer Liste · Inlets: 0: Wert 1 (heiß, löst Ausgabe aus) · 1: Wert 2 (kalt) · 2: Wert 3 (kalt)
- `restore` — Unterpatch/Graph (Box, deren Inhalt separat liegt) · Inlets: 0: je nach Inhalt
- `sel` — vergleicht die Eingabe, feuert den passenden Outlet · Inlets: 0: Wert
- `t` — verteilt die Eingabe auf mehrere Outlets · Inlets: 0: Wert

## Objekte

- `inlet pitch`
- `inlet scale`
- `outlet`
- `inlet val`
- `inlet list` ×2
- `outlet 1or0`
- `list trim` ×4
- `list prepend set` ×4
- `list length` ×2
- `f` ×7
- `until` ×2
- `+ 1` ×2
- `t b f` ×2
- `list split 1` ×2
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000` ×4
- `5 0 0 0 - - - 0` ×4
- `0` ×4
- `t b b` ×2
- `list split 0` ×2
- `== 0`
- `sel 1` ×2
- `t b b f`
- `1` ×2
- `0 2 4 5 7 9 0 0 0 0 0 0` ×5
- `% 12` ×2
- `- 1`
- `t f f`
- `outlet new-list`
- `t b l`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc` ×3
- `bang`
- `t b b b`
- `spigot 0`
- `t b a` ×2
- `list prepend`
- `60 62 64 65 67`
- `loadbang`
- `f \$1`
- `f \$2`
- `f \$3`
- `f \$4`
- `f \$5`
- `f \$6`
- `f \$7`
- `f \$8`
- `f \$9`
- `f \$10`
- `f \$11`
- `f \$12`
- `pack 0 0 0 0 0 0 0 0 0 0 0 0`
- `set \$1 \$2 \$3 \$4 \$5 \$6 \$7 \$8 \$9 \$10 \$11 \$12`
- `int`

