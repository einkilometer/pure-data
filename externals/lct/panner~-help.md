# panner~-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/panner~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/panner~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/panner~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 5 |
| Verbindungen | 5 |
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

osc~ 220
└─▶ panner~ 0.5  (inlet 0: Signal)
    ├─▶ out~ 0.1  (inlet 0: Audiosignal)
    └─▶ out~ 0.1  (inlet 1: Volume)

floatatom „Pan_position_(0.0_-_1.0)“ [0–1]
└─▶ panner~ 0.5  (inlet 1: Position 0..1)

floatatom „Volume_(0.0_-_1.0)“ [0–1]
└─▶ out~ 0.1  (inlet 2)
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `osc~` — Sinusoszillator · Inlets: 0: Frequenz
- `out~` — Audioausgang des Toolkits (Argument = Volume, intern auf dac~) · Inlets: 0: Audiosignal · 1: Volume
- `panner~` — verteilt ein Signal auf links/rechts · Inlets: 0: Signal · 1: Position 0..1

## Objekte

- `osc~ 220`
- `5 0 1 2 Pan_position_(0.0_-_1.0) - - 0`
- `5 0 1 2 Volume_(0.0_-_1.0) - - 0`
- `out~ 0.1`
- `panner~ 0.5`

