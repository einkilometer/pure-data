# reverb-echo

Pure Data documentation (doc) / 3.audio.examples · `External / Abstraktion`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/reverb-echo.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/reverb-echo.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/reverb-echo.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 10 |
| Verbindungen | 7 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

This appears as an abstraction in patch G08.reverb.pd
This network makes two copies of the (stereo) input , one in phase , the other out of phase and delayed. The total frequency response is flat. The total signal power out is exactly twice that of the input , no matter what frequencies the input contains. This is used to increase echo density , by stacking several of these units with different delay times. Each stage doubles the echo density.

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

inlet~ #0
├─▶ +~  (inlet 0: Signal)
│   └─▶ outlet~ #2  (inlet 0: Audiosignal)
└─▶ -~  (inlet 0: Signal)
    └─▶ delwrite~ \$0-echo-del \$1  (inlet 0: Signal)

inlet~ #1
├─▶ +~  (inlet 1: Summand)
└─▶ -~  (inlet 1: Subtrahend)

delread~ \$0-echo-del \$1
└─▶ outlet~ #3  (inlet 0: Audiosignal)
```

## Objekte

- `inlet~` ×2
- `outlet~` ×2
- `+~`
- `-~`
- `delwrite~ \$0-echo-del \$1`
- `delread~ \$0-echo-del \$1`

