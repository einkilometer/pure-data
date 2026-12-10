# rand-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/rand-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/rand-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/rand-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 24 |
| Verbindungen | 12 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

Null
Linear
Gaussian
Walk
Mean-Dev
Start-Dev-Min-Max
Centre-Dev
inlets - trig , centre , dev , min , max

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

bng #1
└─▶ rand  (inlet 0: Bang)
    ├─▶ floatatom #2  (inlet 0: Wert)
    └─▶ bng #3  (inlet 0: beliebige Nachricht → Bang)

bng #4
└─▶ rand 5 5  (inlet 0: Bang)
    ├─▶ floatatom #5  (inlet 0: Wert)
    └─▶ bng #6  (inlet 0: beliebige Nachricht → Bang)

bng #7
└─▶ rand 60 3  (inlet 0: Bang)
    ├─▶ floatatom #9  (inlet 0: Wert)
    └─▶ bng #8  (inlet 0: beliebige Nachricht → Bang)

bng #14
└─▶ rand 60 4 20 90  (inlet 0: Bang)
    ├─▶ floatatom #16  (inlet 0: Wert)
    └─▶ bng #15  (inlet 0: beliebige Nachricht → Bang)
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `rand` — Zufallswert (linear oder normalverteilt) · Inlets: 0: Bang · 1: Bereich

## Objekte

- `rand`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000` ×5
- `5 0 0 0 - - - 0` ×4
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc` ×3
- `rand 60 4 20 90`
- `rand 60 3`
- `rand 5 5`

