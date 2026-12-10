# load-meter

Pure Data documentation (doc) / 7.stuff/tools · `External / Abstraktion`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/tools/load-meter.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/tools/load-meter.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/tools/load-meter.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 10 |
| Verbindungen | 8 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

CPU load in percent
<-- on/off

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

loadbang
└─▶ tgl  (inlet 0: 0/1)
    └─▶ metro 1000  (inlet 0: Start/Stopp (ungleich 0 startet))
        └─▶ t b b  (inlet 0: Wert)
            ├─▶ cputime  (inlet 0: Bang)
            │   └─▶ int  (inlet 0: setzen und ausgeben (heiß))
            │       └─▶ * 0.1  (inlet 0: Wert (heiß))
            │           └─▶ floatatom  (inlet 0: Wert)
            └─▶ cputime  (inlet 1)
```

## Objekte

- `5 0 0 0 - - - 0`
- `cputime`
- `loadbang`
- `metro 1000`
- `t b b`
- `* 0.1`
- `int`
- `tgl 19 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000 0 1`

