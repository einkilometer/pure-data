# stairs-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/stairs-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/stairs-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/stairs-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 10 |
| Verbindungen | 8 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

or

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

floatatom „start_val“
└─▶ ramp 16 0 10  (inlet 2)
    └─▶ floatatom  (inlet 0: Wert)

floatatom „end_val“
└─▶ ramp 16 0 10  (inlet 3)

floatatom „Step“
└─▶ ramp 16 0 10  (inlet 0: Zielwert)

bng „Reset“
└─▶ ramp 16 0 10  (inlet 5)

floatatom „Number_of_Steps“ [0–100]
└─▶ ramp 16 0 10  (inlet 1: Dauer in ms)

bng „Inc“
└─▶ ramp 16 0 10  (inlet 0: Zielwert)

floatatom „power“
└─▶ ramp 16 0 10  (inlet 4)
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `ramp` — Rampenregler: fährt in einer Dauer auf einen neuen Wert · Inlets: 0: Zielwert · 1: Dauer in ms

## Objekte

- `5 0 0 2 start_val - - 0`
- `5 0 0 2 end_val - - 0`
- `5 0 0 2 Step - - 0`
- `bng 15 250 50 0 empty empty Reset 0 -10 0 12 #fcfcfc`
- `ramp 16 0 10`
- `5 0 0 0 - - - 0`
- `5 0 100 2 Number_of_Steps - - 0`
- `bng 15 250 50 0 empty empty Inc 0 -10 0 12 #fcfcfc #000000`
- `5 0 0 2 power - - 0`

