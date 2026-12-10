# clone-abs-a

Pure Data documentation (doc) / 5.reference · `External / Abstraktion`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/clone-abs-a.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/clone-abs-a.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/clone-abs-a.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 19 |
| Verbindungen | 15 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

This is the abstraction for the clone help patch. It plays tones at pitches sent to its inlet., f 64
You can access the instance number within the patch., f 27
control data is preceded by instance number in [clone]'s output., f 25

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

bng
└─▶ float \$1  (inlet 0: setzen und ausgeben (heiß))
    └─▶ floatatom #8  (inlet 0: Wert)
        └─▶ print instance number  (inlet 0: beliebige Nachricht)

inlet
└─▶ route float bang  (inlet 0: Liste)
    ├─▶ t f b, f 7  (inlet 0: Wert)
    │   ├─▶ mtof  (inlet 0: MIDI-Note)
    │   │   └─▶ osc~  (inlet 0: Frequenz)
    │   │       └─▶ *~  (inlet 0: Signal)
    │   │           └─▶ outlet~  (inlet 0: Audiosignal)
    │   └─▶ msg „0.5 50 , 0 4000 50“  (inlet 0: Bang löst Ausgabe aus)
    │       └─▶ vline~  (inlet 0: Zielwert, Dauer, Verzögerung als Liste)
    │           └─▶ pow~ 4  (inlet 0: Signal)
    │               └─▶ *~  (inlet 1: Faktor)
    └─▶ float \$1  (inlet 0: setzen und ausgeben (heiß))

floatatom #15
└─▶ outlet  (inlet 0: Wert)
```

## Objekte

- `osc~`
- `outlet~`
- `*~`
- `t f b, f 7`
- `mtof`
- `float \$1`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000`
- `5 0 0 0 - - - 0` ×2
- `vline~`
- `pow~ 4`
- `0.5 50 \, 0 4000 50`
- `inlet`
- `outlet`
- `route float bang`
- `print instance number`

