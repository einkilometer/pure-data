# synthvoice

Pure Data documentation (doc) / 7.stuff/synth · `External / Abstraktion`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/synth/synthvoice.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/synth/synthvoice.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/synth/synthvoice.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 27 |
| Verbindungen | 44 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

on/off pitch amp a d s r filt filt-bias a d s r filt-q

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
└─▶ unpack f f f f f f f f f f f f f f f f  (inlet 0: Liste)
    ├─▶ +  (inlet 0: Wert (heiß))
    │   └─▶ mtof #19  (inlet 0: MIDI-Note)
    │       └─▶ + 0.3  (inlet 0: Wert (heiß))
    │           └─▶ phasor~ #15  (inlet 0: Frequenz)
    │               └─▶ *~ 1  (inlet 0: Signal)
    │                   └─▶ +~ #16  (inlet 1: Summand)
    │                       └─▶ *~ 2  (inlet 0: Signal)
    ├─▶ mtof #4  (inlet 0: MIDI-Note)
    │   └─▶ phasor~ #13  (inlet 0: Frequenz)
    │       └─▶ +~ #16  (inlet 0: Signal)
    ├─▶ gadsr #7  (inlet 1)
    │   ├─▶ *~ #2  (inlet 0: Signal)
    │   │   ├─▶ *~ #3  (inlet 0: Signal)
    │   │   │   └─▶ *~ #1  (inlet 1: Faktor)
    │   │   │       └─▶ outlet~  (inlet 0: Audiosignal)
    │   │   └─▶ *~ #3  (inlet 1: Faktor)
    │   └─▶ *~ #2  (inlet 1: Faktor)
    ├─▶ gadsr #6  (inlet 0: Gate)
    │   └─▶ +~ #11  (inlet 1: Summand)
    │       └─▶ mtof~  (inlet 0: MIDI-Note (Signal))
    │           └─▶ vcf~, f 11  (inlet 1: Frequenz)
    │               └─▶ *~ #1  (inlet 0: Signal)
    ├─▶ dbtorms  (inlet 0: dB)
    │   └─▶ sqrt #9  (inlet 0: Wert (heiß))
    │       └─▶ sqrt #10  (inlet 0: Wert (heiß))
    │           └─▶ gadsr #7  (inlet 0: Gate)
    ├─▶ gadsr #7  (inlet 2)
    ├─▶ gadsr #7  (inlet 3)
    ├─▶ gadsr #7  (inlet 4)
    ├─▶ gadsr #7  (inlet 5)
    ├─▶ gadsr #6  (inlet 1)
    ├─▶ +~ #11  (inlet 0: Signal)
    ├─▶ gadsr #6  (inlet 2)
    ├─▶ gadsr #6  (inlet 3)
    ├─▶ gadsr #6  (inlet 4)
    ├─▶ gadsr #6  (inlet 5)
    ├─▶ vcf~, f 11  (inlet 2: Q)
    ├─▶ * 0.01 #22  (inlet 0: Wert (heiß))
    │   └─▶ +  (inlet 1: Summand (kalt))
    └─▶ * 0.01 #21  (inlet 0: Wert (heiß))
        └─▶ *~ 1  (inlet 1: Faktor)
```

## Objekte

- `outlet~`
- `*~` ×3
- `mtof` ×2
- `inlet`
- `gadsr` ×2
- `dbtorms`
- `sqrt` ×2
- `+~` ×2
- `vcf~, f 11`
- `phasor~` ×2
- `+ 0.3`
- `+`
- `*~ 1`
- `* 0.01` ×2
- `unpack f f f f f f f f f f f f f f f f`
- `*~ 2`
- `-~ 1`
- `mtof~`

