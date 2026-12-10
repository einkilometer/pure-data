# realtime-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/realtime-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/realtime-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/realtime-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 30 |
| Verbindungen | 3 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

Output is in milliseconds
- ask OS for elapsed real time, f 18
updated for Pd version 0.33
output elapsed time. You can click multiple times since it was last reset., f 25
reset (set elapsed time to zero)
see also:
NONE
bang - reset (set elapsed time to zero)., f 43
- ask OS for elapsed real time, f 31
bang - output elapsed time., f 43
1) float - elapsed time in msec.
click =>
The [realtime] object measures elapsed real time , as measured by your operating system., f 50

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

bng #15
└─▶ realtime #3  (inlet 0: Bang)
    └─▶ floatatom  (inlet 0: Wert)

bng #17
└─▶ realtime #3  (inlet 1)
```

## Objekte

- `8 0 0 0 - - - 0`
- `realtime` ×3
- `cputime`
- `timer`
- `cnv 1 450 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 450 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 450 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 450 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 2 450 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 1 450 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 450 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×2

