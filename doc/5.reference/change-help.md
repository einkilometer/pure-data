# change-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/change-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/change-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/change-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 35 |
| Verbindungen | 7 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

updated for Pd version 0.27
creation argument initializes first value
set the value
if different from current value , output and set
float -
bang -
output current value., f 46
set <float> -
set the value., f 46
float - unrepeated value., f 54
input value (repeated numbers are filtered).
1) float - initial value (default 0)., f 54
- eliminate repeated numbers
<= click
- eliminate repeated numbers
<-- resending the same number doesn't output
The [change] object outputs its input only when it changes. You can "set" the current value , or bang to force output.
<-- output current value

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

floatatom #8
└─▶ msg „set \$1“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ change 6.5  (inlet 0: Wert)
        └─▶ floatatom #0  (inlet 0: Wert)
            └─▶ print change  (inlet 0: beliebige Nachricht)

bng #13
└─▶ floatatom #9  (inlet 0: Wert)
    └─▶ change 6.5  (inlet 0: Wert)

bng #19
└─▶ change 6.5  (inlet 0: Wert)
```

## Objekte

- `5 0 0 0 - - - 0` ×3
- `change` ×2
- `change 6.5`
- `set \$1`
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENT: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 490 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×2
- `print change`

