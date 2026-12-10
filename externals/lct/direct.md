# direct

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/direct.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/direct.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/direct.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 17 |
| Verbindungen | 14 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

Init route
Next route val
Number Data in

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

inlet #3
└─▶ t b f  (inlet 0: Wert)
    ├─▶ f  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ pack  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    │       └─▶ route 0 1 2 3  (inlet 0: Liste)
    │           ├─▶ outlet #6  (inlet 0: Wert)
    │           ├─▶ outlet #13  (inlet 0: Wert)
    │           ├─▶ outlet #7  (inlet 0: Wert)
    │           └─▶ outlet #8  (inlet 0: Wert)
    └─▶ int  (inlet 0: setzen und ausgeben (heiß))
        └─▶ pack  (inlet 1: Wert 2 (kalt))

inlet #4
└─▶ clip 0 3  (inlet 0: Wert)
    └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))

loadbang
└─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    └─▶ clip 0 3  (inlet 0: Wert)
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `clip` — begrenzt Werte auf [min, max] · Inlets: 0: Wert · 1: untere Grenze · 2: obere Grenze
- `f` — speichert einen Wert · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen, ohne Ausgabe (kalt)
- `inlet` — Eingang eines Unterpatches · Inlets: —
- `int` — speichert eine Ganzzahl (wie f, rundet) · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen (kalt)
- `loadbang` — sendet beim Laden des Patches einen Bang · Inlets: —
- `outlet` — Ausgang eines Unterpatches · Inlets: 0: Wert
- `pack` — bündelt Werte zu einer Liste · Inlets: 0: Wert 1 (heiß, löst Ausgabe aus) · 1: Wert 2 (kalt) · 2: Wert 3 (kalt)
- `route` — verteilt Listen nach erstem Element auf Outlets · Inlets: 0: Liste
- `t` — verteilt die Eingabe auf mehrere Outlets · Inlets: 0: Wert

## Objekte

- `t b f`
- `f`
- `pack`
- `inlet` ×2
- `route 0 1 2 3`
- `outlet` ×4
- `f \$1`
- `loadbang`
- `clip 0 3`
- `int`

