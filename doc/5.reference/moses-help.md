# moses-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/moses-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/moses-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/moses-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 32 |
| Verbindungen | 4 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

- part a stream of numbers
updated for Pd version 0.33
- part a stream of numbers
float - number to be parted., f 48
float - set control value., f 48
float - input number if less than control value.
float - input number if equal or higher than control
1) float - set initial control value (default 0).
<= click
see also:
The [moses] object takes numbers and outputs them at left
<-- creation argument initializes the value and the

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

floatatom #6
└─▶ moses 10  (inlet 0: Wert)
    ├─▶ floatatom #5  (inlet 0: Wert)
    └─▶ floatatom #1  (inlet 0: Wert)

floatatom #7
└─▶ moses 10  (inlet 1: Schwelle (kalt))
```

## Objekte

- `moses 10`
- `5 0 0 0 - - - 0` ×4
- `moses` ×2
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000`
- `cnv 2 550 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000`
- `cnv 2 550 2 empty empty ARGUMENT: 8 12 0 13 #202020 #000000`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000`
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000` ×2
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000` ×2
- `cnv 1 470 1 empty empty empty 8 12 0 13 #000000 #000000` ×2
- `change`
- `select`

