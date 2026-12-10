# fm~-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/fm~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/fm~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/fm~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 11 |
| Verbindungen | 9 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

args = mod depth , mod index , attack , release
Simple 2-operator Frequency Modulation synthesizer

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

floatatom „MIDI_Pitch_(0-127)“ [0–127]
└─▶ fm~ 20 1, f 11  (inlet 0: Frequenz)
    ├─▶ out~ 0.1  (inlet 0: Audiosignal)
    └─▶ out~ 0.1  (inlet 1: Volume)

floatatom „MIDI_Velocity_(0-127)“ [0–127]
└─▶ fm~ 20 1, f 11  (inlet 1: Trigger)

floatatom „Modulation_Index_(0-100+)“ [0–1000]
└─▶ fm~ 20 1, f 11  (inlet 2: Modulationstiefe)

floatatom „Attack_(ms)“ [0–1000]
└─▶ fm~ 20 1, f 11  (inlet 4)

floatatom „Release_(ms)“ [0–2000]
└─▶ fm~ 20 1, f 11  (inlet 5)

floatatom „Modulator_Frequency_Ratio_(0-20+)“ [0–1000]
└─▶ fm~ 20 1, f 11  (inlet 3: Modulationsindex)

floatatom „Glide_(ms)“ [0–2000]
└─▶ fm~ 20 1, f 11  (inlet 6)
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `fm~` — 2-Operator-FM-Synth · Inlets: 0: Frequenz · 1: Trigger · 2: Modulationstiefe · 3: Modulationsindex
- `out~` — Audioausgang des Toolkits (Argument = Volume, intern auf dac~) · Inlets: 0: Audiosignal · 1: Volume

## Objekte

- `5 0 127 2 MIDI_Pitch_(0-127) - - 0`
- `5 0 127 2 MIDI_Velocity_(0-127) - - 0`
- `5 0 1000 2 Modulation_Index_(0-100+) - - 0`
- `5 0 1000 2 Attack_(ms) - - 0`
- `5 0 2000 2 Release_(ms) - - 0`
- `5 0 1000 2 Modulator_Frequency_Ratio_(0-20+) -`
- `out~ 0.1`
- `fm~ 20 1, f 11`
- `5 0 2000 2 Glide_(ms) - - 0`

