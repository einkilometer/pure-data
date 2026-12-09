# synthvoice

Pure Data documentation (doc) / 7.stuff/synth · `External / Abstraktion`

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
    │           └─▶ *~ 2  (inlet 0: Signal)  … bereits oben
    ├─▶ gadsr #7  (inlet 1)
    │   ├─▶ *~ #2  (inlet 0: Signal)
    │   │   ├─▶ *~ #3  (inlet 0: Signal)
    │   │   │   └─▶ *~ #1  (inlet 1: Faktor)
    │   │   │       └─▶ outlet~  (inlet 0: Audiosignal)
    │   │   └─▶ *~ #3  (inlet 1: Faktor)
    │   │       └─▶ *~ #1  (inlet 1: Faktor)  … bereits oben
    │   └─▶ *~ #2  (inlet 1: Faktor)
    │       ├─▶ *~ #3  (inlet 0: Signal)  … bereits oben
    │       └─▶ *~ #3  (inlet 1: Faktor)  … bereits oben
    ├─▶ gadsr #6  (inlet 0: Gate)
    │   └─▶ +~ #11  (inlet 1: Summand)
    │       └─▶ mtof~  (inlet 0: MIDI-Note (Signal))
    │           └─▶ vcf~, f 11  (inlet 1: Frequenz)
    │               └─▶ *~ #1  (inlet 0: Signal)
    │                   └─▶ outlet~  (inlet 0: Audiosignal)  … bereits oben
    ├─▶ dbtorms  (inlet 0: dB)
    │   └─▶ sqrt #9  (inlet 0: Wert (heiß))
    │       └─▶ sqrt #10  (inlet 0: Wert (heiß))
    │           └─▶ gadsr #7  (inlet 0: Gate)
    │               ├─▶ *~ #2  (inlet 0: Signal)  … bereits oben
    │               └─▶ *~ #2  (inlet 1: Faktor)  … bereits oben
    ├─▶ gadsr #7  (inlet 2)
    │   ├─▶ *~ #2  (inlet 0: Signal)  … bereits oben
    │   └─▶ *~ #2  (inlet 1: Faktor)  … bereits oben
    ├─▶ gadsr #7  (inlet 3)
    │   ├─▶ *~ #2  (inlet 0: Signal)  … bereits oben
    │   └─▶ *~ #2  (inlet 1: Faktor)  … bereits oben
    ├─▶ gadsr #7  (inlet 4)
    │   ├─▶ *~ #2  (inlet 0: Signal)  … bereits oben
    │   └─▶ *~ #2  (inlet 1: Faktor)  … bereits oben
    ├─▶ gadsr #7  (inlet 5)
    │   ├─▶ *~ #2  (inlet 0: Signal)  … bereits oben
    │   └─▶ *~ #2  (inlet 1: Faktor)  … bereits oben
    ├─▶ gadsr #6  (inlet 1)
    │   └─▶ +~ #11  (inlet 1: Summand)  … bereits oben
    ├─▶ +~ #11  (inlet 0: Signal)
    │   └─▶ mtof~  (inlet 0: MIDI-Note (Signal))  … bereits oben
    ├─▶ gadsr #6  (inlet 2)
    │   └─▶ +~ #11  (inlet 1: Summand)  … bereits oben
    ├─▶ gadsr #6  (inlet 3)
    │   └─▶ +~ #11  (inlet 1: Summand)  … bereits oben
    ├─▶ gadsr #6  (inlet 4)
    │   └─▶ +~ #11  (inlet 1: Summand)  … bereits oben
    ├─▶ gadsr #6  (inlet 5)
    │   └─▶ +~ #11  (inlet 1: Summand)  … bereits oben
    ├─▶ vcf~, f 11  (inlet 2: Q)
    │   └─▶ *~ #1  (inlet 0: Signal)  … bereits oben
    ├─▶ * 0.01 #22  (inlet 0: Wert (heiß))
    │   └─▶ +  (inlet 1: Summand (kalt))
    │       └─▶ mtof #19  (inlet 0: MIDI-Note)  … bereits oben
    └─▶ * 0.01 #21  (inlet 0: Wert (heiß))
        └─▶ *~ 1  (inlet 1: Faktor)
            └─▶ +~ #16  (inlet 1: Summand)  … bereits oben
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

