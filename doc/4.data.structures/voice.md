# voice

Pure Data documentation (doc) / 4.data.structures · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/4.data.structures/voice.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/4.data.structures/voice.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/4.data.structures/voice.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 49 |
| Verbindungen | 62 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

Amplitude envelope, f 9
calculate center frequencies for [vcf~] objects, f 16
This is an abstraction used in the sequencer example. Here we synthesize each voice according to timed pointers from [pd sequence] for each scalar. The pointer is fed to [data-array] abstractions , loaded to query 'pitch' and 'amp' data. Pitch resolution is in eighth-tones (because 4 pixels per half tone looks reasonable on the screen)., f 53
ramp time, f 4
noise source to filter, f 12
amp and ramp time

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet
└─▶ unpack p f  (inlet 0: Liste)
    ├─▶ data-array pitch  (inlet 0)
    │   ├─▶ + #10  (inlet 0: Wert (heiß))
    │   │   ├─▶ -  (inlet 0: Wert (heiß))
    │   │   │   └─▶ mtof #29  (inlet 0: MIDI-Note)
    │   │   │       └─▶ sqrt #30  (inlet 0: Wert (heiß))
    │   │   │           └─▶ sqrt #31  (inlet 0: Wert (heiß))
    │   │   │               └─▶ pack #28  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    │   │   ├─▶ mtof #9  (inlet 0: MIDI-Note)
    │   │   │   └─▶ sqrt #11  (inlet 0: Wert (heiß))
    │   │   │       └─▶ sqrt #12  (inlet 0: Wert (heiß))
    │   │   │           └─▶ pack #13  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    │   │   │               └─▶ line~ #6  (inlet 0: Zielwert)
    │   │   └─▶ + #17  (inlet 0: Wert (heiß))
    │   │       └─▶ mtof #18  (inlet 0: MIDI-Note)
    │   │           └─▶ sqrt #19  (inlet 0: Wert (heiß))
    │   │               └─▶ sqrt #20  (inlet 0: Wert (heiß))
    │   │                   └─▶ pack #24  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    │   ├─▶ -  (inlet 1: Subtrahend (kalt))
    │   │   └─▶ mtof #29  (inlet 0: MIDI-Note)  … bereits oben
    │   ├─▶ + #17  (inlet 1: Summand (kalt))
    │   │   └─▶ mtof #18  (inlet 0: MIDI-Note)  … bereits oben
    │   └─▶ floatatom  (inlet 0: Wert)
    │       ├─▶ pack #24  (inlet 1: Wert 2 (kalt))
    │       │   └─▶ line~ #21  (inlet 0: Zielwert)
    │       │       ├─▶ *~ #22  (inlet 0: Signal)
    │       │       │   ├─▶ *~ #23  (inlet 0: Signal)
    │       │       │   │   └─▶ vcf~ 10 #35  (inlet 1: Frequenz)
    │       │       │   └─▶ *~ #23  (inlet 1: Faktor)
    │       │       │       └─▶ vcf~ 10 #35  (inlet 1: Frequenz)  … bereits oben
    │       │       └─▶ *~ #22  (inlet 1: Faktor)
    │       │           ├─▶ *~ #23  (inlet 0: Signal)  … bereits oben
    │       │           └─▶ *~ #23  (inlet 1: Faktor)  … bereits oben
    │       ├─▶ pack #13  (inlet 1: Wert 2 (kalt))
    │       │   └─▶ line~ #6  (inlet 0: Zielwert)  … bereits oben
    │       └─▶ pack #28  (inlet 1: Wert 2 (kalt))
    │           └─▶ line~ #25  (inlet 0: Zielwert)
    │               ├─▶ *~ #26  (inlet 0: Signal)
    │               │   ├─▶ *~ #27  (inlet 0: Signal)
    │               │   │   └─▶ vcf~ 10 #33  (inlet 1: Frequenz)
    │               │   └─▶ *~ #27  (inlet 1: Faktor)
    │               │       └─▶ vcf~ 10 #33  (inlet 1: Frequenz)  … bereits oben
    │               └─▶ *~ #26  (inlet 1: Faktor)
    │                   ├─▶ *~ #27  (inlet 0: Signal)  … bereits oben
    │                   └─▶ *~ #27  (inlet 1: Faktor)  … bereits oben
    ├─▶ data-array amp  (inlet 0)
    │   ├─▶ / 2  (inlet 0: Wert (heiß))
    │   │   └─▶ sqrt #2  (inlet 0: Wert (heiß))
    │   │       └─▶ pack #39  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    │   │           └─▶ line~ #1  (inlet 0: Zielwert)
    │   │               ├─▶ *~ #3  (inlet 0: Signal)
    │   │               │   ├─▶ *~ #4  (inlet 0: Signal)
    │   │               │   └─▶ *~ #4  (inlet 1: Faktor)
    │   │               └─▶ *~ #3  (inlet 1: Faktor)
    │   │                   ├─▶ *~ #4  (inlet 0: Signal)  … bereits oben
    │   │                   └─▶ *~ #4  (inlet 1: Faktor)  … bereits oben
    │   └─▶ pack #39  (inlet 1: Wert 2 (kalt))
    │       └─▶ line~ #1  (inlet 0: Zielwert)  … bereits oben
    └─▶ + #10  (inlet 1: Summand (kalt))
        ├─▶ -  (inlet 0: Wert (heiß))  … bereits oben
        ├─▶ mtof #9  (inlet 0: MIDI-Note)  … bereits oben
        └─▶ + #17  (inlet 0: Wert (heiß))  … bereits oben

r reset
└─▶ msg „0 20“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ line~ #1  (inlet 0: Zielwert)
        ├─▶ *~ #3  (inlet 0: Signal)  … bereits oben
        └─▶ *~ #3  (inlet 1: Faktor)  … bereits oben

noise~
├─▶ vcf~ 10 #33  (inlet 0: Signal)
│   └─▶ *~ #41  (inlet 0: Signal)
│       └─▶ outlet~  (inlet 0: Audiosignal)
├─▶ vcf~ 10 #34  (inlet 0: Signal)
│   └─▶ *~ #41  (inlet 0: Signal)
│       └─▶ outlet~  (inlet 0: Audiosignal)  … bereits oben
└─▶ vcf~ 10 #35  (inlet 0: Signal)
    └─▶ *~ #41  (inlet 0: Signal)
        └─▶ outlet~  (inlet 0: Audiosignal)  … bereits oben
```

## Objekte

- `inlet`
- `line~` ×4
- `sqrt` ×7
- `*~` ×9
- `outlet~`
- `mtof` ×3
- `+` ×2
- `pack` ×4
- `r reset`
- `0 20`
- `noise~`
- `-`
- `vcf~ 10` ×3
- `/ 2`
- `data-array amp`
- `data-array pitch`
- `5 0 0 0 - - - 0`
- `unpack p f`

