# defer

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/defer.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/defer.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/defer.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 13 |
| Verbindungen | 13 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

_(keine Kommentare im Patch)_

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet data
└─▶ pipe  (inlet 0: Wert (heiß))
    └─▶ outlet  (inlet 0: Wert)

inlet bpm
└─▶ floatatom #5  (inlet 0: Wert)
    └─▶ expr 60 / $f1 * 1000 * $f2  (inlet 0: variabler Eingang 1)
        └─▶ pipe  (inlet 1: Verzögerung in ms)
            └─▶ outlet  (inlet 0: Wert)  … bereits oben

inlet numBeats
└─▶ floatatom #6  (inlet 0: Wert)
    ├─▶ expr 60 / $f1 * 1000 * $f2  (inlet 1: variabler Eingang 2)
    │   └─▶ pipe  (inlet 1: Verzögerung in ms)  … bereits oben
    └─▶ bng  (inlet 0: beliebige Nachricht → Bang)
        └─▶ floatatom #5  (inlet 0: Wert)
            └─▶ expr 60 / $f1 * 1000 * $f2  (inlet 0: variabler Eingang 1)  … bereits oben

loadbang #8
└─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    └─▶ floatatom #5  (inlet 0: Wert)
        └─▶ expr 60 / $f1 * 1000 * $f2  (inlet 0: variabler Eingang 1)  … bereits oben

loadbang #9
└─▶ f \$2  (inlet 0: setzen und ausgeben (heiß))
    └─▶ floatatom #6  (inlet 0: Wert)
        ├─▶ expr 60 / $f1 * 1000 * $f2  (inlet 1: variabler Eingang 2)  … bereits oben
        └─▶ bng  (inlet 0: beliebige Nachricht → Bang)  … bereits oben
```

**Beteiligte Klassen**

- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `expr` — berechnet einen Ausdruck · Inlets: 0: variabler Eingang 1 · 1: variabler Eingang 2
- `f` — speichert einen Wert · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen, ohne Ausgabe (kalt)
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `inlet` — Eingang eines Unterpatches · Inlets: —
- `loadbang` — sendet beim Laden des Patches einen Bang · Inlets: —
- `outlet` — Ausgang eines Unterpatches · Inlets: 0: Wert
- `pipe` — hält Werte eine Zeit lang zurück und gibt sie dann aus · Inlets: 0: Wert (heiß) · 1: Verzögerung in ms

## Objekte

- `inlet data`
- `inlet bpm`
- `inlet numBeats`
- `pipe`
- `expr 60 / $f1 * 1000 * $f2`
- `5 0 0 0 - - - 0` ×2
- `f \$1`
- `loadbang` ×2
- `f \$2`
- `outlet`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000`

