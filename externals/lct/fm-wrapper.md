# fm-wrapper

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/fm-wrapper.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/fm-wrapper.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/fm-wrapper.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 10 |
| Verbindungen | 14 |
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

inlet
└─▶ unpack f f f f f f  (inlet 0: Liste)
    ├─▶ fm~ 20 1 12 350  (inlet 0: Frequenz)
    │   └─▶ panner~  (inlet 0: Signal)
    │       ├─▶ outlet~ #1  (inlet 0: Audiosignal)
    │       └─▶ outlet~ #6  (inlet 0: Audiosignal)
    ├─▶ fm~ 20 1 12 350  (inlet 1: Trigger)
    ├─▶ fm~ 20 1 12 350  (inlet 2: Modulationstiefe)
    ├─▶ fm~ 20 1 12 350  (inlet 3: Modulationsindex)
    ├─▶ fm~ 20 1 12 350  (inlet 4)
    └─▶ fm~ 20 1 12 350  (inlet 5)

msg „loadbang“
└─▶ random 6  (inlet 0: Bang (heiß))
    └─▶ + 2  (inlet 0: Wert (heiß))
        └─▶ / 10  (inlet 0: Wert (heiß))
            └─▶ panner~  (inlet 1: Position 0..1)
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `+` — Addition · Inlets: 0: Wert (heiß) · 1: Summand (kalt)
- `/` — Division · Inlets: 0: Wert (heiß) · 1: Divisor (kalt)
- `fm~` — 2-Operator-FM-Synth · Inlets: 0: Frequenz · 1: Trigger · 2: Modulationstiefe · 3: Modulationsindex
- `inlet` — Eingang eines Unterpatches · Inlets: —
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `outlet~` — Signal-Ausgang eines Unterpatches · Inlets: 0: Audiosignal
- `panner~` — verteilt ein Signal auf links/rechts · Inlets: 0: Signal · 1: Position 0..1
- `random` — Zufallszahl 0..N-1 · Inlets: 0: Bang (heiß) · 1: Bereich N (kalt)
- `unpack` — vereinzelt eine Liste auf mehrere Outlets · Inlets: 0: Liste

## Objekte

- `inlet`
- `outlet~` ×2
- `+ 2`
- `random 6`
- `/ 10`
- `loadbang`
- `unpack f f f f f f`
- `panner~`
- `fm~ 20 1 12 350`

