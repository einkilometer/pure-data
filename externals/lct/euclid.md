# euclid

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/euclid.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/euclid.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/euclid.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 44 |
| Verbindungen | 48 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

_(keine Kommentare im Patch)_

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet step
└─▶ route bang float  (inlet 0: Liste)
    ├─▶ f #30  (inlet 0: setzen und ausgeben (heiß))
    │   ├─▶ + 1  (inlet 0: Wert (heiß))
    │   │   └─▶ f #30  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    │   └─▶ % 16 #9  (inlet 0: Wert (heiß))
    │       ├─▶ t f f  (inlet 0: Wert)
    │       │   ├─▶ +  (inlet 0: Wert (heiß))
    │       │   │   └─▶ * 1  (inlet 0: Wert (heiß))
    │       │   │       └─▶ % 16 #10  (inlet 0: Wert (heiß))
    │       │   │           ├─▶ floatatom #40  (inlet 0: Wert)
    │       │   │           └─▶ < 1  (inlet 0: Wert (heiß))
    │       │   └─▶ f #7  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    │       │       └─▶ outlet #13  (inlet 0: Wert)
    │       └─▶ floatatom #36  (inlet 0: Wert)
    └─▶ max 0 #37  (inlet 0: Wert (heiß))
        └─▶ % 16 #9  (inlet 0: Wert (heiß))
            ├─▶ t f f  (inlet 0: Wert)  … bereits oben
            └─▶ floatatom #36  (inlet 0: Wert)  … bereits oben

inlet #12
└─▶ sel 0 #16  (inlet 0: Wert)
    └─▶ max 1 #22  (inlet 0: Wert (heiß))
        └─▶ int #23  (inlet 0: setzen und ausgeben (heiß))
            └─▶ floatatom „Bar_len“ [0–100]  (inlet 0: Wert)
                ├─▶ % 16 #9  (inlet 1: Teiler (kalt))
                │   ├─▶ t f f  (inlet 0: Wert)  … bereits oben
                │   └─▶ floatatom #36  (inlet 0: Wert)  … bereits oben
                └─▶ % 16 #10  (inlet 1: Teiler (kalt))
                    ├─▶ floatatom #40  (inlet 0: Wert)  … bereits oben
                    └─▶ < 1  (inlet 0: Wert (heiß))  … bereits oben

loadbang #15
└─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    └─▶ sel 0 #16  (inlet 0: Wert)
        └─▶ max 1 #22  (inlet 0: Wert (heiß))  … bereits oben

inlet #18
└─▶ sel 0 #20  (inlet 0: Wert)
    └─▶ max 1 #24  (inlet 0: Wert (heiß))
        └─▶ int #25  (inlet 0: setzen und ausgeben (heiß))
            └─▶ floatatom „Hits_per_bar“ [0–100]  (inlet 0: Wert)
                ├─▶ * 1  (inlet 1: Faktor (kalt))
                │   └─▶ % 16 #10  (inlet 0: Wert (heiß))  … bereits oben
                └─▶ < 1  (inlet 1: Vergleichswert (kalt))
                    └─▶ select 1  (inlet 0: Wert oder Symbol)
                        ├─▶ bng „Play“  (inlet 0: beliebige Nachricht → Bang)
                        │   └─▶ t b b  (inlet 0: Wert)
                        └─▶ bng „Rest“  (inlet 0: beliebige Nachricht → Bang)

loadbang #19
└─▶ f \$2  (inlet 0: setzen und ausgeben (heiß))
    └─▶ sel 0 #20  (inlet 0: Wert)
        └─▶ max 1 #24  (inlet 0: Wert (heiß))  … bereits oben

inlet #26
└─▶ max 0 #42  (inlet 0: Wert (heiß))
    └─▶ int #28  (inlet 0: setzen und ausgeben (heiß))
        └─▶ floatatom „Rotate“ [0–100]  (inlet 0: Wert)
            └─▶ +  (inlet 1: Summand (kalt))
                └─▶ * 1  (inlet 0: Wert (heiß))  … bereits oben

loadbang #27
└─▶ f \$3  (inlet 0: setzen und ausgeben (heiß))
    └─▶ max 0 #42  (inlet 0: Wert (heiß))
        └─▶ int #28  (inlet 0: setzen und ausgeben (heiß))  … bereits oben

inlet reset
└─▶ bng  (inlet 0: beliebige Nachricht → Bang)
    └─▶ msg „0“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ f #30  (inlet 1: nur setzen, ohne Ausgabe (kalt))
            ├─▶ + 1  (inlet 0: Wert (heiß))  … bereits oben
            └─▶ % 16 #9  (inlet 0: Wert (heiß))  … bereits oben

r lct-cycle-reset
└─▶ bng  (inlet 0: beliebige Nachricht → Bang)
    └─▶ msg „0“  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
```

**Beteiligte Klassen**

- `%` — Modulo (Rest) · Inlets: 0: Wert (heiß) · 1: Teiler (kalt)
- `*` — Multiplikation · Inlets: 0: Wert (heiß) · 1: Faktor (kalt)
- `+` — Addition · Inlets: 0: Wert (heiß) · 1: Summand (kalt)
- `<` — Vergleich kleiner → 0/1 · Inlets: 0: Wert (heiß) · 1: Vergleichswert (kalt)
- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `f` — speichert einen Wert · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen, ohne Ausgabe (kalt)
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `inlet` — Eingang eines Unterpatches · Inlets: —
- `int` — speichert eine Ganzzahl (wie f, rundet) · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen (kalt)
- `loadbang` — sendet beim Laden des Patches einen Bang · Inlets: —
- `max` — größerer der beiden Werte · Inlets: 0: Wert (heiß) · 1: Vergleichswert (kalt)
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `outlet` — Ausgang eines Unterpatches · Inlets: 0: Wert
- `r` — Empfänger eines globalen Namens · Inlets: —
- `route` — verteilt Listen nach erstem Element auf Outlets · Inlets: 0: Liste
- `sel` — vergleicht die Eingabe, feuert den passenden Outlet · Inlets: 0: Wert
- `select` — vergleicht Zahlen oder Symbole, feuert passenden Outlet · Inlets: 0: Wert oder Symbol
- `t` — verteilt die Eingabe auf mehrere Outlets · Inlets: 0: Wert

## Objekte

- `5 0 100 2 Bar_len - - 0`
- `+`
- `5 0 100 2 Hits_per_bar - - 0`
- `5 0 100 2 Rotate - - 0`
- `select 1`
- `bng 15 100 50 0 empty empty Play 17 7 0 10 #fcfcfc #000000`
- `bng 15 100 50 0 empty empty Rest 17 7 0 10 #fcfcfc #000000`
- `f` ×2
- `t f f`
- `% 16` ×2
- `inlet step`
- `inlet` ×3
- `outlet` ×2
- `f \$1`
- `loadbang` ×3
- `sel 0` ×2
- `* 1`
- `f \$2`
- `max 1` ×2
- `int` ×3
- `f \$3`
- `+ 1`
- `0`
- `route bang float`
- `inlet reset`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000`
- `5 0 0 0 - - - 0` ×2
- `max 0` ×2
- `t b b`
- `< 1`
- `r lct-cycle-reset`

