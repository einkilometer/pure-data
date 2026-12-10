# swap-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/swap-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/swap-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/swap-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 42 |
| Verbindungen | 12 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

sets second value and outputs both
sets first value
creation argument initializes first value
A common use of swap is to reverse the operands in arithmetic objects like this:, f 29
updated for Pd version 0.41
- swap two numbers , respecting right-to-left order, f 30
- swap two numbers , respecting right-to-left order., f 53
float - set left value , swap and output., f 42
float - set left value , swap and output.
bang - outputs the stored values swapped.
float - value from right/2nd inlet.
float - value from left/1st inlet.
1) float - initial right inlet value (default 0).
<= click
outputs the stored values swapped
The [swap] object swaps the positions of two incoming numbers. The number coming in through the right inlet will be sent to the left outlet and the number coming in left will come out right. Only the left inlet is hot and triggers output on both outlets. Output order is right to left as in [trigger]., f 62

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

floatatom #1
└─▶ swap 6.5, f 10  (inlet 0: Wert A)
    ├─▶ floatatom #0  (inlet 0: Wert)
    │   └─▶ print L  (inlet 0: beliebige Nachricht)
    └─▶ floatatom #8  (inlet 0: Wert)
        └─▶ print R  (inlet 0: beliebige Nachricht)

floatatom #2
└─▶ swap 6.5, f 10  (inlet 1: Wert B)

floatatom #13
└─▶ swap, f 6  (inlet 1: Wert B)
    ├─▶ -  (inlet 0: Wert (heiß))
    │   └─▶ floatatom #12  (inlet 0: Wert)
    └─▶ -  (inlet 1: Subtrahend (kalt))

floatatom #14
└─▶ swap, f 6  (inlet 0: Wert A)

bng
└─▶ swap 6.5, f 10  (inlet 0: Wert A)
```

## Objekte

- `6 0 0 0 - - - 0` ×2
- `4 0 0 0 - - - 0` ×4
- `swap` ×2
- `swap 6.5, f 10`
- `swap, f 6`
- `-`
- `5 0 0 0 - - - 0`
- `print L`
- `print R`
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENT: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0` ×2
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0` ×2
- `cnv 1 490 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000`

