# clone-abs-c

Pure Data documentation (doc) / 5.reference · `External / Abstraktion`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/clone-abs-c.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/clone-abs-c.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/clone-abs-c.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 11 |
| Verbindungen | 10 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

This is the abstraction for the [poly] help patch., f 26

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

inlet
└─▶ unpack, f 7  (inlet 0: Liste)
    ├─▶ mtof  (inlet 0: MIDI-Note)
    │   └─▶ osc~  (inlet 0: Frequenz)
    │       └─▶ *~  (inlet 0: Signal)
    │           └─▶ outlet~  (inlet 0: Audiosignal)
    └─▶ / 127  (inlet 0: Wert (heiß))
        └─▶ msg „\$1 150“  (inlet 0: Bang löst Ausgabe aus)
            └─▶ line~  (inlet 0: Zielwert)
                └─▶ pow~ 4  (inlet 0: Signal)
                    └─▶ *~  (inlet 1: Faktor)
```

## Objekte

- `osc~`
- `outlet~`
- `*~`
- `mtof`
- `pow~ 4`
- `inlet`
- `unpack, f 7`
- `/ 127`
- `line~`
- `\$1 150`

