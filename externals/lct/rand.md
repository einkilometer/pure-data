# rand

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/rand.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/rand.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/rand.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 67 |
| Verbindungen | 81 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

Linear
Gaussian
Walk
Low Lim
High Lim
Centre
Deviation
bang or int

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

inlet #0
└─▶ route bang float  (inlet 0: Liste)
    ├─▶ bng  (inlet 0: beliebige Nachricht → Bang)
    │   ├─▶ random 0 #10  (inlet 0: Bang (heiß))
    │   │   └─▶ * 0.01 #50  (inlet 0: Wert (heiß))
    │   │       └─▶ + #45  (inlet 0: Wert (heiß))
    │   │           └─▶ / 2  (inlet 0: Wert (heiß))
    │   │               └─▶ - #48  (inlet 0: Wert (heiß))
    │   │                   └─▶ floatatom #12  (inlet 0: Wert)
    │   ├─▶ random 0 #11  (inlet 0: Bang (heiß))
    │   │   └─▶ * 0.01 #49  (inlet 0: Wert (heiß))
    │   │       └─▶ + #45  (inlet 1: Summand (kalt))
    │   ├─▶ random #17  (inlet 0: Bang (heiß))
    │   │   └─▶ - #19  (inlet 0: Wert (heiß))
    │   │       └─▶ * 0.01 #59  (inlet 0: Wert (heiß))
    │   │           └─▶ t f b, f 6  (inlet 0: Wert)
    │   │               ├─▶ floatatom #22  (inlet 0: Wert)
    │   │               │   └─▶ + #20  (inlet 0: Wert (heiß))
    │   │               └─▶ f  (inlet 0: setzen und ausgeben (heiß))
    │   │                   └─▶ + #20  (inlet 1: Summand (kalt))
    │   └─▶ random #43  (inlet 0: Bang (heiß))
    │       └─▶ * 0.01 #57  (inlet 0: Wert (heiß))
    │           └─▶ - #40  (inlet 0: Wert (heiß))
    │               └─▶ + #39  (inlet 0: Wert (heiß))
    │                   └─▶ clip -20000 20000  (inlet 0: Wert)
    │                       └─▶ floatatom #44  (inlet 0: Wert)
    └─▶ floatatom #61  (inlet 0: Wert)
        └─▶ t b f b  (inlet 0: Wert)
            ├─▶ bng  (inlet 0: beliebige Nachricht → Bang)
            ├─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
            │   ├─▶ f  (inlet 0: setzen und ausgeben (heiß))
            │   ├─▶ floatatom #34  (inlet 0: Wert)
            │   │   └─▶ + #13  (inlet 1: Summand (kalt))
            │   │       ├─▶ outlet #14  (inlet 0: Wert)
            │   │       └─▶ floatatom #35  (inlet 0: Wert)
            │   └─▶ + #39  (inlet 1: Summand (kalt))
            └─▶ f \$2  (inlet 0: setzen und ausgeben (heiß))
                ├─▶ expr if ($f1 > $f2 , $f1 - $f3 , $f1)  (inlet 2)
                │   └─▶ floatatom #30  (inlet 0: Wert)
                │       ├─▶ outlet #31  (inlet 0: Wert)
                │       └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
                ├─▶ expr if ($f1 < $f2 , $f1 + $f3 , $f1)  (inlet 2)
                │   └─▶ expr if ($f1 > $f2 , $f1 - $f3 , $f1)  (inlet 0: variabler Eingang 1)
                ├─▶ * 2 #38  (inlet 0: Wert (heiß))
                │   └─▶ * 100 #55  (inlet 0: Wert (heiß))
                │       └─▶ + 1 #56  (inlet 0: Wert (heiß))
                │           └─▶ random #43  (inlet 1: Bereich N (kalt))
                ├─▶ * 2 #47  (inlet 0: Wert (heiß))
                │   ├─▶ * 100 #51  (inlet 0: Wert (heiß))
                │   │   └─▶ + 1 #52  (inlet 0: Wert (heiß))
                │   │       └─▶ random 0 #10  (inlet 1: Bereich N (kalt))
                │   └─▶ * 100 #53  (inlet 0: Wert (heiß))
                │       └─▶ + 1 #54  (inlet 0: Wert (heiß))
                │           └─▶ random 0 #11  (inlet 1: Bereich N (kalt))
                ├─▶ - #48  (inlet 1: Subtrahend (kalt))
                ├─▶ - #40  (inlet 1: Subtrahend (kalt))
                └─▶ * 100 #58  (inlet 0: Wert (heiß))
                    ├─▶ - 1  (inlet 0: Wert (heiß))
                    │   └─▶ - #19  (inlet 1: Subtrahend (kalt))
                    └─▶ * 2 #18  (inlet 0: Wert (heiß))
                        └─▶ random #17  (inlet 1: Bereich N (kalt))

loadbang
└─▶ t b b b  (inlet 0: Wert)
    ├─▶ f \$2  (inlet 0: setzen und ausgeben (heiß))
    ├─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    ├─▶ f \$3  (inlet 0: setzen und ausgeben (heiß))
    │   ├─▶ expr if ($f1 < $f2 , $f1 + $f3 , $f1)  (inlet 1: variabler Eingang 2)
    │   └─▶ clip -20000 20000  (inlet 1: untere Grenze)
    └─▶ f \$4  (inlet 0: setzen und ausgeben (heiß))
        └─▶ sel 0  (inlet 0: Wert)
            ├─▶ expr if ($f1 > $f2 , $f1 - $f3 , $f1)  (inlet 1: variabler Eingang 2)
            └─▶ clip -20000 20000  (inlet 2: obere Grenze)

inlet #5
└─▶ t b f b  (inlet 0: Wert)

inlet #6
└─▶ t b f  (inlet 0: Wert)
    ├─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    └─▶ f \$2  (inlet 0: setzen und ausgeben (heiß))

inlet #24
└─▶ f \$3  (inlet 0: setzen und ausgeben (heiß))

inlet #25
├─▶ expr if ($f1 > $f2 , $f1 - $f3 , $f1)  (inlet 1: variabler Eingang 2)
└─▶ clip -20000 20000  (inlet 2: obere Grenze)
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `*` — Multiplikation · Inlets: 0: Wert (heiß) · 1: Faktor (kalt)
- `+` — Addition · Inlets: 0: Wert (heiß) · 1: Summand (kalt)
- `-` — Subtraktion · Inlets: 0: Wert (heiß) · 1: Subtrahend (kalt)
- `/` — Division · Inlets: 0: Wert (heiß) · 1: Divisor (kalt)
- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `clip` — begrenzt Werte auf [min, max] · Inlets: 0: Wert · 1: untere Grenze · 2: obere Grenze
- `expr` — berechnet einen Ausdruck · Inlets: 0: variabler Eingang 1 · 1: variabler Eingang 2
- `f` — speichert einen Wert · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen, ohne Ausgabe (kalt)
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `inlet` — Eingang eines Unterpatches · Inlets: —
- `loadbang` — sendet beim Laden des Patches einen Bang · Inlets: —
- `outlet` — Ausgang eines Unterpatches · Inlets: 0: Wert
- `random` — Zufallszahl 0..N-1 · Inlets: 0: Bang (heiß) · 1: Bereich N (kalt)
- `route` — verteilt Listen nach erstem Element auf Outlets · Inlets: 0: Liste
- `sel` — vergleicht die Eingabe, feuert den passenden Outlet · Inlets: 0: Wert
- `t` — verteilt die Eingabe auf mehrere Outlets · Inlets: 0: Wert

## Objekte

- `inlet` ×5
- `f \$1`
- `loadbang`
- `f \$2`
- `t b b b`
- `outlet` ×3
- `random 0` ×2
- `5 0 0 0 - - - 0` ×8
- `+` ×4
- `f`
- `random` ×2
- `* 2` ×3
- `-` ×3
- `t f b, f 6`
- `f \$3`
- `f \$4`
- `- 1`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000`
- `expr if ($f1 > $f2 \, $f1 - $f3 \, $f1)`
- `expr if ($f1 < $f2 \, $f1 + $f3 \, $f1)`
- `/ 2`
- `* 0.01` ×4
- `* 100` ×4
- `+ 1` ×3
- `route bang float`
- `t b f`
- `sel 0`
- `clip -20000 20000`
- `t b f b`

