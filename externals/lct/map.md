# map

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/map.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/map.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/map.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 23 |
| Verbindungen | 22 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

Y = (X-A)/(B-A) * (D-C) + C

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet input
└─▶ clip 0 127  (inlet 0: Wert)
    └─▶ expr ($f1-$f2)/($f3-$f2)*($f5-$f4)+$f4  (inlet 0: variabler Eingang 1)
        └─▶ outlet  (inlet 0: Wert)

inlet in-min
└─▶ floatatom #8  (inlet 0: Wert)
    └─▶ expr ($f1-$f2)/($f3-$f2)*($f5-$f4)+$f4  (inlet 1: variabler Eingang 2)
        └─▶ outlet  (inlet 0: Wert)  … bereits oben

inlet in-max
└─▶ floatatom #12  (inlet 0: Wert)
    └─▶ expr ($f1-$f2)/($f3-$f2)*($f5-$f4)+$f4  (inlet 2)
        └─▶ outlet  (inlet 0: Wert)  … bereits oben

inlet out-min
└─▶ floatatom #15  (inlet 0: Wert)
    └─▶ expr ($f1-$f2)/($f3-$f2)*($f5-$f4)+$f4  (inlet 3)
        └─▶ outlet  (inlet 0: Wert)  … bereits oben

inlet out-max
└─▶ floatatom #18  (inlet 0: Wert)
    └─▶ expr ($f1-$f2)/($f3-$f2)*($f5-$f4)+$f4  (inlet 4)
        └─▶ outlet  (inlet 0: Wert)  … bereits oben

loadbang
└─▶ s \$0-lb  (inlet 0: Nachricht)

r \$0-lb #11
└─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    ├─▶ floatatom #8  (inlet 0: Wert)
    │   └─▶ expr ($f1-$f2)/($f3-$f2)*($f5-$f4)+$f4  (inlet 1: variabler Eingang 2)  … bereits oben
    └─▶ clip 0 127  (inlet 1: untere Grenze)
        └─▶ expr ($f1-$f2)/($f3-$f2)*($f5-$f4)+$f4  (inlet 0: variabler Eingang 1)  … bereits oben

r \$0-lb #13
└─▶ f \$2  (inlet 0: setzen und ausgeben (heiß))
    ├─▶ floatatom #12  (inlet 0: Wert)
    │   └─▶ expr ($f1-$f2)/($f3-$f2)*($f5-$f4)+$f4  (inlet 2)  … bereits oben
    └─▶ clip 0 127  (inlet 2: obere Grenze)
        └─▶ expr ($f1-$f2)/($f3-$f2)*($f5-$f4)+$f4  (inlet 0: variabler Eingang 1)  … bereits oben

r \$0-lb #16
└─▶ f \$3  (inlet 0: setzen und ausgeben (heiß))
    └─▶ floatatom #15  (inlet 0: Wert)
        └─▶ expr ($f1-$f2)/($f3-$f2)*($f5-$f4)+$f4  (inlet 3)  … bereits oben

r \$0-lb #19
└─▶ f \$4  (inlet 0: setzen und ausgeben (heiß))
    └─▶ floatatom #18  (inlet 0: Wert)
        └─▶ expr ($f1-$f2)/($f3-$f2)*($f5-$f4)+$f4  (inlet 4)  … bereits oben
```

**Beteiligte Klassen**

- `clip` — begrenzt Werte auf [min, max] · Inlets: 0: Wert · 1: untere Grenze · 2: obere Grenze
- `expr` — berechnet einen Ausdruck · Inlets: 0: variabler Eingang 1 · 1: variabler Eingang 2
- `f` — speichert einen Wert · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen, ohne Ausgabe (kalt)
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `inlet` — Eingang eines Unterpatches · Inlets: —
- `loadbang` — sendet beim Laden des Patches einen Bang · Inlets: —
- `outlet` — Ausgang eines Unterpatches · Inlets: 0: Wert
- `r` — Empfänger eines globalen Namens · Inlets: —
- `s` — Sender an globalen Namen · Inlets: 0: Nachricht

## Objekte

- `expr ($f1-$f2)/($f3-$f2)*($f5-$f4)+$f4`
- `inlet input`
- `inlet in-min`
- `inlet in-max`
- `inlet out-min`
- `inlet out-max`
- `outlet`
- `5 0 0 0 - - - 0` ×4
- `f \$1`
- `loadbang`
- `r \$0-lb` ×4
- `f \$2`
- `f \$3`
- `f \$4`
- `s \$0-lb`
- `clip 0 127`

