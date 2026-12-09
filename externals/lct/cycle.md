# cycle

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/cycle.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/cycle.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/cycle.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 92 |
| Verbindungen | 84 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 4 |

## Beschreibung

pitch
velocity
pitch list
velocity list
duration list
beat cnt
duration
restart
pulse cnt
bang

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet #5
└─▶ t l l #14  (inlet 0: Wert)
    ├─▶ array set \$0-pitches  (inlet 0)
    └─▶ list length #12  (inlet 0: beliebige Nachricht)
        └─▶ floatatom #13  (inlet 0: Wert)
            ├─▶ array size \$0-pitches  (inlet 0)
            └─▶ mod 4 #10  (inlet 1: Teiler (kalt))
                └─▶ floatatom #50  (inlet 0: Wert)
                    └─▶ array get \$0-pitches \$1 1  (inlet 0)
                        └─▶ floatatom #11  (inlet 0: Wert)
                            └─▶ outlet #0  (inlet 0: Wert)

inlet #6
└─▶ t l l #18  (inlet 0: Wert)
    ├─▶ array set \$0-velocities  (inlet 0)
    └─▶ list length #16  (inlet 0: beliebige Nachricht)
        └─▶ floatatom #17  (inlet 0: Wert)
            ├─▶ array size \$0-velocities  (inlet 0)
            └─▶ mod 4 #41  (inlet 1: Teiler (kalt))
                └─▶ floatatom #20  (inlet 0: Wert)
                    └─▶ array get \$0-velocities \$1 1  (inlet 0)
                        └─▶ floatatom #21  (inlet 0: Wert)
                            └─▶ outlet #1  (inlet 0: Wert)

inlet #23
└─▶ msg „0“ #61  (inlet 0: Bang löst Ausgabe aus)
    └─▶ s \$0-reset #24  (inlet 0: Nachricht)

loadbang
├─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
│   └─▶ floatatom #27  (inlet 0: Wert)
│       └─▶ t l l #14  (inlet 0: Wert)
│           ├─▶ array set \$0-pitches  (inlet 0)  … bereits oben
│           └─▶ list length #12  (inlet 0: beliebige Nachricht)  … bereits oben
├─▶ f \$2  (inlet 0: setzen und ausgeben (heiß))
│   └─▶ floatatom #28  (inlet 0: Wert)
│       └─▶ t l l #18  (inlet 0: Wert)
│           ├─▶ array set \$0-velocities  (inlet 0)  … bereits oben
│           └─▶ list length #16  (inlet 0: beliebige Nachricht)  … bereits oben
└─▶ f \$3  (inlet 0: setzen und ausgeben (heiß))
    └─▶ floatatom #38  (inlet 0: Wert)
        └─▶ expr if($f1 == 0 , 1 , $f1)  (inlet 0: variabler Eingang 1)
            └─▶ t l l #37  (inlet 0: Wert)
                ├─▶ array set \$0-durations  (inlet 0)
                └─▶ list length #35  (inlet 0: beliebige Nachricht)
                    └─▶ floatatom #36  (inlet 0: Wert)
                        ├─▶ array size \$0-durations  (inlet 0)
                        └─▶ mod 4 #44  (inlet 1: Teiler (kalt))
                            └─▶ floatatom #42  (inlet 0: Wert)

inlet #34
└─▶ t l l #37  (inlet 0: Wert)
    ├─▶ array set \$0-durations  (inlet 0)  … bereits oben
    └─▶ list length #35  (inlet 0: beliebige Nachricht)  … bereits oben

r \$0-reset #60
└─▶ f #8  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    ├─▶ + 1 #9  (inlet 0: Wert (heiß))
    │   └─▶ f #8  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    ├─▶ t f f f f  (inlet 0: Wert)
    │   ├─▶ mod 4 #10  (inlet 0: Wert (heiß))
    │   │   └─▶ floatatom #50  (inlet 0: Wert)  … bereits oben
    │   ├─▶ mod 4 #41  (inlet 0: Wert (heiß))
    │   │   └─▶ floatatom #20  (inlet 0: Wert)  … bereits oben
    │   ├─▶ mod 4 #44  (inlet 0: Wert (heiß))
    │   │   └─▶ floatatom #42  (inlet 0: Wert)  … bereits oben
    │   └─▶ outlet #45  (inlet 0: Wert)
    └─▶ floatatom #59  (inlet 0: Wert)

r \$0-reset #63
└─▶ bng #64  (inlet 0: beliebige Nachricht → Bang)
    ├─▶ f #62  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ f #74  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    │       ├─▶ + 1 #75  (inlet 0: Wert (heiß))
    │       │   └─▶ f #74  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    │       └─▶ floatatom #76  (inlet 0: Wert)
    │           └─▶ sel 4  (inlet 0: Wert)
    │               ├─▶ msg „1“  (inlet 0: Bang löst Ausgabe aus)
    │               │   └─▶ f #74  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    │               └─▶ bng #22  (inlet 0: beliebige Nachricht → Bang)
    │                   └─▶ f #8  (inlet 0: setzen und ausgeben (heiß))
    │                       ├─▶ + 1 #9  (inlet 0: Wert (heiß))  … bereits oben
    │                       ├─▶ t f f f f  (inlet 0: Wert)  … bereits oben
    │                       └─▶ floatatom #59  (inlet 0: Wert)  … bereits oben
```

_(Darstellung gekürzt — der Patch hat mehr als 90 Kanten)_

**Beteiligte Klassen**

- `+` — Addition · Inlets: 0: Wert (heiß) · 1: Summand (kalt)
- `array` — Datenarray (Tabelle im Graph) · Inlets: —
- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `expr` — berechnet einen Ausdruck · Inlets: 0: variabler Eingang 1 · 1: variabler Eingang 2
- `f` — speichert einen Wert · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen, ohne Ausgabe (kalt)
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `inlet` — Eingang eines Unterpatches · Inlets: —
- `int` — speichert eine Ganzzahl (wie f, rundet) · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen (kalt)
- `list` — prüft, ob die Eingabe eine Liste ist · Inlets: 0: beliebige Nachricht
- `loadbang` — sendet beim Laden des Patches einen Bang · Inlets: —
- `max` — größerer der beiden Werte · Inlets: 0: Wert (heiß) · 1: Vergleichswert (kalt)
- `mod` — Modulo (Rest) · Inlets: 0: Wert (heiß) · 1: Teiler (kalt)
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `outlet` — Ausgang eines Unterpatches · Inlets: 0: Wert
- `r` — Empfänger eines globalen Namens · Inlets: —
- `restore` — Unterpatch/Graph (Box, deren Inhalt separat liegt) · Inlets: 0: je nach Inhalt
- `route` — verteilt Listen nach erstem Element auf Outlets · Inlets: 0: Liste
- `s` — Sender an globalen Namen · Inlets: 0: Nachricht
- `sel` — vergleicht die Eingabe, feuert den passenden Outlet · Inlets: 0: Wert
- `t` — verteilt die Eingabe auf mehrere Outlets · Inlets: 0: Wert

## Objekte

- `outlet` ×5
- `inlet` ×5
- `f` ×4
- `+ 1` ×3
- `mod 4` ×3
- `5 0 0 0 - - - 0` ×15
- `list length` ×3
- `t l l` ×3
- `array size \$0-pitches`
- `array size \$0-velocities`
- `bng 15 50 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000` ×2
- `s \$0-reset` ×2
- `loadbang`
- `array set \$0-velocities`
- `array set \$0-pitches`
- `array size \$0-durations`
- `array set \$0-durations`
- `f \$1`
- `f \$2`
- `f \$3`
- `expr if($f1 == 0 \, 1 \, $f1)`
- `t f f f f`
- `array get \$0-durations \$1 1`
- `array get \$0-velocities \$1 1`
- `array get \$0-pitches \$1 1`
- `r \$0-reset` ×2
- `0` ×3
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000`
- `max 1`
- `int`
- `1`
- `sel 4`
- `route float bang`
- `sel 0` ×2
- `t b f`
- `mod 16`
- `r lct-cycle-reset`

