# clip-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/clip-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/clip-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/clip-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 41 |
| Verbindungen | 6 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

lower limit
upper limit
optional creation arguments initialize lower and upper limits, f 34
incoming number to clip
updated for Pd version 0.47
see also:
- bound a number between two limits.
float - the clipped value., f 49
float - set lower limit., f 49
float - set upper limit., f 49
float - number to clip., f 61
bang - re clip last incoming number between the two limits.
1) float - initial lower limit (default 0)., f 49
2) float - initial upper limit (default 0)., f 49
<= click
- bound a number between two limits.
re clip
The [clip] object passes its signal input to its output , clipping it to lie between two limits.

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

floatatom #0
└─▶ clip 20 50  (inlet 1: untere Grenze)
    └─▶ floatatom #3  (inlet 0: Wert)
        └─▶ print clip  (inlet 0: beliebige Nachricht)

floatatom #1
└─▶ clip 20 50  (inlet 2: obere Grenze)

floatatom #8
└─▶ clip 20 50  (inlet 0: Wert)

bng
└─▶ clip 20 50  (inlet 0: Wert)
```

## Objekte

- `4 0 0 0 - - - 0` ×4
- `clip` ×2
- `clip 20 50`
- `min`
- `max`
- `clip~`
- `expr`
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 550 1 empty empty 3rd: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 490 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000`
- `print clip`

