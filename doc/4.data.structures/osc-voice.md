# osc-voice

Pure Data documentation (doc) / 4.data.structures · `External / Abstraktion`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/4.data.structures/osc-voice.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/4.data.structures/osc-voice.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/4.data.structures/osc-voice.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 38 |
| Verbindungen | 41 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

track ID
on/off , track-id , pointer
when done , send track id back to poly object so it can reuse us, f 22
This abstraction is used inside [clone] for the 17.partialtracer example and reads tracks information from [sigmund~] recorded into data structures to feed an oscillator bank., f 46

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
└─▶ route 1  (inlet 0: Liste)
    └─▶ unpack float pointer  (inlet 0: Liste)
        ├─▶ float  (inlet 1: nur setzen (kalt))
        │   └─▶ pack f 0  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
        │       └─▶ s osc-noteoff  (inlet 0: Nachricht)
        └─▶ trigger bang pointer, f 40  (inlet 0: Wert)
            ├─▶ msg „0“ #11  (inlet 0: Bang löst Ausgabe aus)
            │   └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
            │       ├─▶ + 1  (inlet 0: Wert (heiß))
            │       │   └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
            │       ├─▶ moses  (inlet 0: Wert)
            │       │   ├─▶ element trace-template partial  (inlet 0: Zeiger)
            │       │   │   └─▶ get point-template y amp  (inlet 0: Zeiger)
            │       │   └─▶ msg „0“ #37  (inlet 0: Bang löst Ausgabe aus)
            │       │       └─▶ pack float float  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
            │       └─▶ >=  (inlet 0: Wert (heiß))
            │           └─▶ change  (inlet 0: Wert)
            │               └─▶ sel 1  (inlet 0: Wert)
            ├─▶ element trace-template partial  (inlet 1: Index)
            ├─▶ getsize trace-template partial  (inlet 0: Zeiger)
            │   ├─▶ - 1  (inlet 0: Wert (heiß))
            │   │   └─▶ moses  (inlet 1: Schwelle (kalt))
            │   └─▶ >=  (inlet 1: Vergleichswert (kalt))
            └─▶ get trace-template y  (inlet 0: Zeiger)
                └─▶ +  (inlet 1: Summand (kalt))
                    └─▶ mtof  (inlet 0: MIDI-Note)
                        └─▶ osc~  (inlet 0: Frequenz)
                            └─▶ *~  (inlet 0: Signal)

r osc-tick
└─▶ f  (inlet 0: setzen und ausgeben (heiß))

r osc-speed
└─▶ pack float float  (inlet 1: Wert 2 (kalt))
    └─▶ line~  (inlet 0: Zielwert)
        └─▶ *~  (inlet 1: Faktor)
            └─▶ outlet~  (inlet 0: Audiosignal)

r osc-stop #32
└─▶ msg „0“ #33  (inlet 0: Bang löst Ausgabe aus)
    └─▶ moses  (inlet 1: Schwelle (kalt))

r osc-stop #36
└─▶ msg „0 10“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ line~  (inlet 0: Zielwert)
```

## Objekte

- `element trace-template partial`
- `getsize trace-template partial`
- `line~`
- `inlet`
- `dbtorms`
- `mtof`
- `*~`
- `f`
- `+ 1`
- `moses`
- `get point-template y amp`
- `0` ×3
- `r osc-tick`
- `get trace-template y`
- `+`
- `osc~`
- `r osc-speed`
- `- 1`
- `>=`
- `sel 1`
- `route 1`
- `s osc-noteoff`
- `unpack float pointer`
- `float`
- `trigger bang pointer, f 40`
- `outlet~`
- `pack f 0`
- `change`
- `pack float float`
- `r osc-stop` ×2
- `0 10`

