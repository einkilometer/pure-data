# bang-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/bang-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/bang-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/bang-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 31 |
| Verbindungen | 4 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

The [bang] object outputs a "bang" message for whatever message it receives., f 46
updated for Pd version 0.27
- abbreviation
<= click
NONE, f 44
anything - any message outputs a bang., f 48
bang - a bang message for any input message.
- converto to a "bang" message.
see also:
This is quite similar to a bang message or bang GUI. The difference is that you can't click on it., f 40
It's about the same as using [trigger bang] as well , but it's a tiny bit more efficient than all previous options (not that it makes a big difference in real life)., f 40
- convert to a "bang" message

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

msg „walk the cat“
└─▶ bang #3  (inlet 0: beliebige Nachricht → Bang)
    ├─▶ print  (inlet 0: beliebige Nachricht)
    └─▶ bng #4  (inlet 0: beliebige Nachricht → Bang)

msg „45“
└─▶ bang #3  (inlet 0: beliebige Nachricht → Bang)
```

## Objekte

- `print`
- `walk the cat`
- `45`
- `bang` ×4
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000`
- `b` ×2
- `cnv 1 450 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000 #000000`
- `trigger`

