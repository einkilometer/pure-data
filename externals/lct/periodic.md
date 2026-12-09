# periodic

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/periodic.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/periodic.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/periodic.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 29 |
| Verbindungen | 29 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

Integer
Integer
Float
Float

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet step
└─▶ route float bang  (inlet 0: Liste)
    ├─▶ mod  (inlet 0: Wert (heiß))
    │   └─▶ expr cos($f1 * 6.2918 / $f2)  (inlet 0: variabler Eingang 1)
    │       └─▶ floatatom #7  (inlet 0: Wert)
    │           └─▶ * 1  (inlet 0: Wert (heiß))
    │               └─▶ + 0  (inlet 0: Wert (heiß))
    │                   ├─▶ outlet #6  (inlet 0: Wert)
    │                   └─▶ msg „\$1 200“  (inlet 0: Bang löst Ausgabe aus)
    │                       └─▶ line 0 1  (inlet 0: Zielwert)
    └─▶ f  (inlet 0: setzen und ausgeben (heiß))
        ├─▶ + 1  (inlet 0: Wert (heiß))
        │   └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
        └─▶ mod  (inlet 0: Wert (heiß))
            └─▶ expr cos($f1 * 6.2918 / $f2)  (inlet 0: variabler Eingang 1)  … bereits oben

inlet steps
├─▶ floatatom #4  (inlet 0: Wert)
│   ├─▶ mod  (inlet 1: Teiler (kalt))
│   │   └─▶ expr cos($f1 * 6.2918 / $f2)  (inlet 0: variabler Eingang 1)  … bereits oben
│   └─▶ expr cos($f1 * 6.2918 / $f2)  (inlet 1: variabler Eingang 2)
│       └─▶ floatatom #7  (inlet 0: Wert)  … bereits oben
└─▶ msg „0“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
        ├─▶ + 1  (inlet 0: Wert (heiß))  … bereits oben
        └─▶ mod  (inlet 0: Wert (heiß))  … bereits oben

inlet centre
└─▶ + 0  (inlet 1: Summand (kalt))
    ├─▶ outlet #6  (inlet 0: Wert)  … bereits oben
    └─▶ msg „\$1 200“  (inlet 0: Bang löst Ausgabe aus)  … bereits oben

inlet range
└─▶ * 1  (inlet 1: Faktor (kalt))
    └─▶ + 0  (inlet 0: Wert (heiß))  … bereits oben

loadbang #9
└─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    └─▶ expr if($f1 == 0 , 16 , $f1)  (inlet 0: variabler Eingang 1)
        └─▶ floatatom #4  (inlet 0: Wert)
            ├─▶ mod  (inlet 1: Teiler (kalt))  … bereits oben
            └─▶ expr cos($f1 * 6.2918 / $f2)  (inlet 1: variabler Eingang 2)  … bereits oben

loadbang #13
├─▶ f \$2  (inlet 0: setzen und ausgeben (heiß))
│   └─▶ + 0  (inlet 1: Summand (kalt))
│       ├─▶ outlet #6  (inlet 0: Wert)  … bereits oben
│       └─▶ msg „\$1 200“  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
└─▶ f \$3  (inlet 0: setzen und ausgeben (heiß))
    └─▶ expr if ($f1 == 0 , 1 , $f1)  (inlet 0: variabler Eingang 1)
        └─▶ * 1  (inlet 1: Faktor (kalt))
            └─▶ + 0  (inlet 0: Wert (heiß))  … bereits oben
```

**Beteiligte Klassen**

- `*` — Multiplikation · Inlets: 0: Wert (heiß) · 1: Faktor (kalt)
- `+` — Addition · Inlets: 0: Wert (heiß) · 1: Summand (kalt)
- `expr` — berechnet einen Ausdruck · Inlets: 0: variabler Eingang 1 · 1: variabler Eingang 2
- `f` — speichert einen Wert · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen, ohne Ausgabe (kalt)
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `inlet` — Eingang eines Unterpatches · Inlets: —
- `line` — Rampe auf einen Zielwert im Steuerfluss · Inlets: 0: Zielwert · 1: Dauer in ms · 2: Startwert
- `loadbang` — sendet beim Laden des Patches einen Bang · Inlets: —
- `mod` — Modulo (Rest) · Inlets: 0: Wert (heiß) · 1: Teiler (kalt)
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `outlet` — Ausgang eines Unterpatches · Inlets: 0: Wert
- `route` — verteilt Listen nach erstem Element auf Outlets · Inlets: 0: Liste

## Objekte

- `inlet step`
- `inlet steps`
- `inlet centre`
- `inlet range`
- `5 0 0 0 - - - 0` ×2
- `mod`
- `outlet` ×2
- `* 1`
- `loadbang` ×2
- `+ 0`
- `f \$1`
- `f \$2`
- `f \$3`
- `expr if ($f1 == 0 \, 1 \, $f1)`
- `expr cos($f1 * 6.2918 / $f2)`
- `expr if($f1 == 0 \, 16 \, $f1)`
- `route float bang`
- `f`
- `+ 1`
- `0`
- `line 0 1`
- `\$1 200`

