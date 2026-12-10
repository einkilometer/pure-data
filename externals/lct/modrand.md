# modrand

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/modrand.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/modrand.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/modrand.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 16 |
| Verbindungen | 16 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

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

inlet #4
└─▶ mod 1  (inlet 0: Wert (heiß))
    └─▶ sel 0  (inlet 0: Wert)
        └─▶ random 1  (inlet 0: Bang (heiß))
            └─▶ sel 0 1 2 3  (inlet 0: Wert)
                ├─▶ outlet #2  (inlet 0: Wert)
                ├─▶ outlet #3  (inlet 0: Wert)
                ├─▶ outlet #7  (inlet 0: Wert)
                └─▶ outlet #8  (inlet 0: Wert)

inlet #5
└─▶ max 1  (inlet 0: Wert (heiß))
    └─▶ mod 1  (inlet 1: Teiler (kalt))

inlet #6
└─▶ clip 1 4  (inlet 0: Wert)
    └─▶ random 1  (inlet 1: Bereich N (kalt))

loadbang
├─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
│   └─▶ max 1  (inlet 0: Wert (heiß))
└─▶ f \$2  (inlet 0: setzen und ausgeben (heiß))
    └─▶ clip 1 4  (inlet 0: Wert)
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `clip` — begrenzt Werte auf [min, max] · Inlets: 0: Wert · 1: untere Grenze · 2: obere Grenze
- `f` — speichert einen Wert · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen, ohne Ausgabe (kalt)
- `inlet` — Eingang eines Unterpatches · Inlets: —
- `loadbang` — sendet beim Laden des Patches einen Bang · Inlets: —
- `max` — größerer der beiden Werte · Inlets: 0: Wert (heiß) · 1: Vergleichswert (kalt)
- `mod` — Modulo (Rest) · Inlets: 0: Wert (heiß) · 1: Teiler (kalt)
- `outlet` — Ausgang eines Unterpatches · Inlets: 0: Wert
- `random` — Zufallszahl 0..N-1 · Inlets: 0: Bang (heiß) · 1: Bereich N (kalt)
- `sel` — vergleicht die Eingabe, feuert den passenden Outlet · Inlets: 0: Wert

## Objekte

- `sel 0 1 2 3`
- `sel 0`
- `outlet` ×4
- `inlet` ×3
- `clip 1 4`
- `f \$1`
- `f \$2`
- `max 1`
- `mod 1`
- `loadbang`
- `random 1`

