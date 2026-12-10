# defer-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/defer-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/defer-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/defer-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 11 |
| Verbindungen | 10 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

Schedule an event into the future
by delaying it by a number of beats.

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

floatatom „data“ [30–90]
├─▶ defer 120 4  (inlet 0: Wert (wird verzögert gesendet))
│   └─▶ floatatom  (inlet 0: Wert)
│       └─▶ mtof  (inlet 0: MIDI-Note)
│           └─▶ osc~  (inlet 0: Frequenz)
│               ├─▶ out~ 0.1  (inlet 0: Audiosignal)
│               └─▶ out~ 0.1  (inlet 1: Volume)
└─▶ mtof  (inlet 0: MIDI-Note)

floatatom „beats“
└─▶ defer 120 4  (inlet 2: Beats (kalt))

floatatom „BPM“
└─▶ defer 120 4  (inlet 1: Tempo in BPM (kalt))

floatatom „Vol“ [0–1]
└─▶ out~ 0.1  (inlet 2)
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `defer` — verzögert die Ausführung um Beats (Tempo/Beats als Inlets) · Inlets: 0: Wert (wird verzögert gesendet) · 1: Tempo in BPM (kalt) · 2: Beats (kalt)
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `mtof` — MIDI-Note → Frequenz in Hz · Inlets: 0: MIDI-Note
- `osc~` — Sinusoszillator · Inlets: 0: Frequenz
- `out~` — Audioausgang des Toolkits (Argument = Volume, intern auf dac~) · Inlets: 0: Audiosignal · 1: Volume

## Objekte

- `5 30 90 2 data - - 0`
- `5 0 0 0 - - - 0`
- `5 0 0 2 beats - - 0`
- `5 0 0 2 BPM - - 0`
- `defer 120 4`
- `osc~`
- `mtof`
- `5 0 1 1 Vol - - 0`
- `out~ 0.1`

