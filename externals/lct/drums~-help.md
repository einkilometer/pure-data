# drums~-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/drums~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/drums~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/drums~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 12 |
| Verbindungen | 8 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

Simple synthesized drum kit
Args: kick level ,
snare level ,
hats level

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

bng „Kick“
└─▶ drums~, f 9  (inlet 0: Trigger)
    ├─▶ out~ 0.1  (inlet 0: Audiosignal)
    └─▶ out~ 0.1  (inlet 1: Volume)

bng „Snare“
└─▶ drums~, f 9  (inlet 1: Level)

bng „Hats“
└─▶ drums~, f 9  (inlet 2)

floatatom „Kick_vol_(0-127)“ [0–127]
└─▶ drums~, f 9  (inlet 3)

floatatom „Snare_vol_(0-127)“ [0–127]
└─▶ drums~, f 9  (inlet 4)

floatatom „Hats_vol_(0-127)“ [0–127]
└─▶ drums~, f 9  (inlet 5)
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `drums~` — synthetisches Schlagzeug · Inlets: 0: Trigger · 1: Level
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `out~` — Audioausgang des Toolkits (Argument = Volume, intern auf dac~) · Inlets: 0: Audiosignal · 1: Volume

## Objekte

- `bng 15 250 50 0 empty empty Kick 17 7 0 10 #fcfcfc #000000`
- `bng 15 250 50 0 empty empty Snare 17 7 0 10 #fcfcfc #000000`
- `bng 15 250 50 0 empty empty Hats 17 7 0 10 #fcfcfc #000000`
- `5 0 127 1 Kick_vol_(0-127) - - 0`
- `5 0 127 1 Snare_vol_(0-127) - - 0`
- `5 0 127 1 Hats_vol_(0-127) - - 0`
- `out~ 0.1`
- `drums~, f 9`

