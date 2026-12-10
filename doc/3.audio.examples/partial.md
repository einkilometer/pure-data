# partial

Pure Data documentation (doc) / 3.audio.examples · `External / Abstraktion`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/partial.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/partial.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/partial.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 48 |
| Verbindungen | 35 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

trigger
relative frequency, f 9
relative duration
normalize to 0.1
attack time 5 msec
decay after 5 msec
attack
actual duration
times global freq.
plus detune
decay msg to [line~]
take fourth root (square root twice) because we'll raise [line~] output to fourth power, f 30
partial -- sinusoidal partial for additive synthesis used as an abstraction in the additive synthesis example , D07.additive.pd, f 64
raise to fourth power for natural-sounding decay shape, f 29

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

inlet #26
└─▶ route bang  (inlet 0: Liste)
    ├─▶ bng  (inlet 0: beliebige Nachricht → Bang)
    │   ├─▶ trigger bang bang  (inlet 0: Wert)
    │   │   ├─▶ del 5  (inlet 0: Wert)
    │   │   │   └─▶ v rdur_\$0 #35  (inlet 0: Wert)
    │   │   │       └─▶ * #18  (inlet 0: Wert (heiß))
    │   │   │           └─▶ msg „0 \$1“  (inlet 0: Bang löst Ausgabe aus)
    │   │   │               └─▶ line~  (inlet 0: Zielwert)
    │   │   └─▶ v amp_\$0 #37  (inlet 0: Wert)
    │   │       └─▶ * 0.1  (inlet 0: Wert (heiß))
    │   │           └─▶ sqrt #0  (inlet 0: Wert (heiß))
    │   │               └─▶ sqrt #8  (inlet 0: Wert (heiß))
    │   │                   └─▶ msg „\$1 5“  (inlet 0: Bang löst Ausgabe aus)
    │   └─▶ v rfreq_\$0 #34  (inlet 0: Wert)
    │       └─▶ * #20  (inlet 0: Wert (heiß))
    │           └─▶ expr $f1 + detune_\$0  (inlet 0: variabler Eingang 1)
    │               └─▶ osc~  (inlet 0: Frequenz)
    │                   └─▶ *~ #3  (inlet 0: Signal)
    │                       └─▶ outlet~  (inlet 0: Audiosignal)
    └─▶ unpack f f f f  (inlet 0: Liste)
        ├─▶ v amp_\$0 #33  (inlet 0: Wert)
        ├─▶ v rdur_\$0 #31  (inlet 0: Wert)
        ├─▶ v rfreq_\$0 #32  (inlet 0: Wert)
        └─▶ v detune_\$0  (inlet 0: Wert)

inlet #39
└─▶ mtof  (inlet 0: MIDI-Note)
    └─▶ s \$0-frequency  (inlet 0: Nachricht)

inlet #40
└─▶ s \$0-duration  (inlet 0: Nachricht)

r \$0-frequency
└─▶ * #20  (inlet 1: Faktor (kalt))

r \$0-duration
└─▶ * #18  (inlet 1: Faktor (kalt))
```

## Objekte

- `sqrt` ×2
- `*~` ×3
- `line~`
- `0 \$1`
- `bng 19 250 50 0 empty empty empty 0 -6 0 8 #dfdfdf #000000 #000000`
- `\$1 5`
- `del 5`
- `* 0.1`
- `*` ×2
- `osc~`
- `trigger bang bang`
- `inlet` ×3
- `unpack f f f f`
- `outlet~`
- `v detune_\$0`
- `expr $f1 + detune_\$0`
- `v rdur_\$0` ×2
- `v rfreq_\$0` ×2
- `v amp_\$0` ×2
- `route bang`
- `mtof`
- `r \$0-frequency`
- `s \$0-frequency`
- `r \$0-duration`
- `s \$0-duration`

