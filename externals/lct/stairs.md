# stairs

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/stairs.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/stairs.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/stairs.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 52 |
| Verbindungen | 67 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

power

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

bng
└─▶ route bang float  (inlet 0: Liste)
    ├─▶ f  (inlet 0: setzen und ausgeben (heiß))
    │   ├─▶ floatatom „step“ [0–1000]  (inlet 0: Wert)
    │   │   └─▶ max 0  (inlet 0: Wert (heiß))
    │   │       └─▶ min #12  (inlet 0: Wert (heiß))
    │   │           └─▶ *  (inlet 0: Wert (heiß))
    │   │               └─▶ floatatom #7  (inlet 0: Wert)
    │   │                   └─▶ + #8  (inlet 0: Wert (heiß))
    │   └─▶ + 1  (inlet 0: Wert (heiß))
    │       └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))

floatatom #20
└─▶ route bang float  (inlet 0: Liste)

inlet #28
└─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    └─▶ floatatom „steps“ #26  (inlet 0: Wert)
        └─▶ t b b f  (inlet 0: Wert)
            ├─▶ floatatom „start“ #9  (inlet 0: Wert)
            │   ├─▶ - #0  (inlet 0: Wert (heiß))
            │   │   └─▶ floatatom „diff“  (inlet 0: Wert)
            │   │       ├─▶ * -1  (inlet 0: Wert (heiß))
            │   │       │   └─▶ /  (inlet 0: Wert (heiß))
            │   │       ├─▶ / 1  (inlet 1: Divisor (kalt))
            │   │       │   └─▶ pow 1  (inlet 0: Basis (heiß))
            │   │       └─▶ * 1  (inlet 1: Faktor (kalt))
            │   │           └─▶ + #42  (inlet 0: Wert (heiß))
            │   ├─▶ + #8  (inlet 1: Summand (kalt))
            │   │   └─▶ floatatom #10  (inlet 0: Wert)
            │   │       └─▶ - #38  (inlet 0: Wert (heiß))
            │   │           └─▶ / 1  (inlet 0: Wert (heiß))
            │   └─▶ min #43  (inlet 0: Wert (heiß))
            │       └─▶ floatatom #44  (inlet 0: Wert)
            │           └─▶ - #38  (inlet 1: Subtrahend (kalt))
            ├─▶ floatatom „end“ #14  (inlet 0: Wert)
            │   ├─▶ - #0  (inlet 1: Subtrahend (kalt))
            │   └─▶ min #43  (inlet 1: Vergleichswert (kalt))
            └─▶ floatatom „steps“ #13  (inlet 0: Wert)
                ├─▶ /  (inlet 1: Divisor (kalt))
                │   └─▶ floatatom „inc“  (inlet 0: Wert)
                │       └─▶ *  (inlet 1: Faktor (kalt))
                └─▶ min #12  (inlet 1: Vergleichswert (kalt))

inlet #29
└─▶ f \$2  (inlet 0: setzen und ausgeben (heiß))
    └─▶ floatatom „start“ #22  (inlet 0: Wert)
        └─▶ t f b b  (inlet 0: Wert)
            ├─▶ floatatom „start“ #9  (inlet 0: Wert)
            ├─▶ floatatom „end“ #14  (inlet 0: Wert)
            └─▶ floatatom „steps“ #13  (inlet 0: Wert)

inlet #30
└─▶ f \$3  (inlet 0: setzen und ausgeben (heiß))
    └─▶ floatatom „end“ #24  (inlet 0: Wert)
        └─▶ t b f b  (inlet 0: Wert)
            ├─▶ floatatom „start“ #9  (inlet 0: Wert)
            ├─▶ floatatom „end“ #14  (inlet 0: Wert)
            └─▶ floatatom „steps“ #13  (inlet 0: Wert)

inlet #31
└─▶ bng „reset“  (inlet 0: beliebige Nachricht → Bang)
    └─▶ msg „0“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))

inlet #32
└─▶ route bang float  (inlet 0: Liste)

loadbang
├─▶ f \$2  (inlet 0: setzen und ausgeben (heiß))
├─▶ f \$3  (inlet 0: setzen und ausgeben (heiß))
├─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
└─▶ f \$4  (inlet 0: setzen und ausgeben (heiß))
    └─▶ sel 0  (inlet 0: Wert)
        └─▶ floatatom #51  (inlet 0: Wert)
            └─▶ pow 1  (inlet 1: Exponent (kalt))
                └─▶ * 1  (inlet 0: Wert (heiß))

inlet #47
└─▶ floatatom #51  (inlet 0: Wert)
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `*` — Multiplikation · Inlets: 0: Wert (heiß) · 1: Faktor (kalt)
- `+` — Addition · Inlets: 0: Wert (heiß) · 1: Summand (kalt)
- `-` — Subtraktion · Inlets: 0: Wert (heiß) · 1: Subtrahend (kalt)
- `/` — Division · Inlets: 0: Wert (heiß) · 1: Divisor (kalt)
- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `f` — speichert einen Wert · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen, ohne Ausgabe (kalt)
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `inlet` — Eingang eines Unterpatches · Inlets: —
- `loadbang` — sendet beim Laden des Patches einen Bang · Inlets: —
- `max` — größerer der beiden Werte · Inlets: 0: Wert (heiß) · 1: Vergleichswert (kalt)
- `min` — kleinerer der beiden Werte · Inlets: 0: Wert (heiß) · 1: Vergleichswert (kalt)
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `outlet` — Ausgang eines Unterpatches · Inlets: 0: Wert
- `pow` — Potenz · Inlets: 0: Basis (heiß) · 1: Exponent (kalt)
- `route` — verteilt Listen nach erstem Element auf Outlets · Inlets: 0: Liste
- `sel` — vergleicht die Eingabe, feuert den passenden Outlet · Inlets: 0: Wert
- `t` — verteilt die Eingabe auf mehrere Outlets · Inlets: 0: Wert

## Objekte

- `-` ×2
- `5 0 0 1 diff - - 0`
- `/`
- `10 0 0 1 inc - - 0`
- `* -1`
- `5 0 1000 2 step - - 0`
- `*`
- `5 0 0 0 - - - 0` ×6
- `+` ×2
- `5 0 0 1 start - - 0`
- `max 0`
- `min` ×2
- `5 0 0 1 steps - - 0`
- `5 0 0 1 end - - 0`
- `f`
- `+ 1`
- `0`
- `bng 15 250 50 0 empty empty reset 17 7 0 10 #fcfcfc`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000`
- `route bang float`
- `5 0 0 2 start\ in - - 0`
- `t f b b`
- `5 0 0 2 end\ in - - 0`
- `t b f b`
- `5 0 0 2 steps\ in - - 0`
- `t b b f`
- `inlet` ×6
- `f \$1`
- `f \$2`
- `f \$3`
- `outlet, f 7`
- `loadbang`
- `/ 1`
- `pow 1`
- `* 1`
- `t a`
- `f \$4`
- `sel 0`

