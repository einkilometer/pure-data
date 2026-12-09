# shepvoice

Pure Data documentation (doc) / 3.audio.examples · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/shepvoice.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/shepvoice.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/shepvoice.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 29 |
| Verbindungen | 20 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

our local phase = overall phase + our relative phase (modulo 10000) normalized from -1 to 1, f 26
pitch is center pitch + interval * phase, f 21
amplitude is Gaussian , with peak width controlled by "dropoff", f 32
phase
pitch
interval
dropoff
relative phase
('\$1' is the copy number , with 20 copies it goes from 0 to 9500), f 25

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet #11
└─▶ expr exp(-$f1 * $f1 * $f2), f 32  (inlet 1: variabler Eingang 2)
    └─▶ pack f 50 #6  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
        └─▶ line~ #1  (inlet 0: Zielwert)
            └─▶ *~  (inlet 1: Faktor)
                └─▶ outlet~  (inlet 0: Audiosignal)

inlet #12
└─▶ +  (inlet 0: Wert (heiß))
    └─▶ expr fmod($f1 , 10000) * 0.0002 - 1  (inlet 0: variabler Eingang 1)
        ├─▶ expr exp(-$f1 * $f1 * $f2), f 32  (inlet 0: variabler Eingang 1)
        │   └─▶ pack f 50 #6  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))  … bereits oben
        └─▶ expr $f3 + $f2 * $f1  (inlet 0: variabler Eingang 1)
            └─▶ mtof  (inlet 0: MIDI-Note)
                └─▶ pack f 50 #7  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
                    └─▶ line~ #0  (inlet 0: Zielwert)
                        └─▶ osc~  (inlet 0: Frequenz)
                            └─▶ *~  (inlet 0: Signal)

inlet #13
└─▶ expr $f3 + $f2 * $f1  (inlet 2)
    └─▶ mtof  (inlet 0: MIDI-Note)  … bereits oben

inlet #14
└─▶ / 10  (inlet 0: Wert (heiß))
    └─▶ expr $f3 + $f2 * $f1  (inlet 1: variabler Eingang 2)
        └─▶ mtof  (inlet 0: MIDI-Note)  … bereits oben

loadbang
└─▶ expr \$1 * 500  (inlet 0: variabler Eingang 1)
    └─▶ floatatom  (inlet 0: Wert)
        └─▶ +  (inlet 1: Summand (kalt))
            └─▶ expr fmod($f1 , 10000) * 0.0002 - 1  (inlet 0: variabler Eingang 1)  … bereits oben
```

## Objekte

- `line~` ×2
- `*~`
- `outlet~`
- `mtof`
- `osc~`
- `pack f 50` ×2
- `inlet` ×4
- `expr exp(-$f1 * $f1 * $f2), f 32`
- `/ 10`
- `5 0 0 0 - - - 0`
- `expr \$1 * 500`
- `loadbang`
- `+`
- `expr fmod($f1 \, 10000) * 0.0002 - 1`
- `expr $f3 + $f2 * $f1`

