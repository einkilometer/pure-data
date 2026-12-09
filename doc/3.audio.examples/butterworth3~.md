# butterworth3~

Pure Data documentation (doc) / 3.audio.examples · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/butterworth3~.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/butterworth3~.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/butterworth3~.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 43 |
| Verbindungen | 55 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

audio
lp freq
hp freq
hi/lo norm
clear
3-pole , 3-zero butterworth lp/hp/shelving filter. Args: lp freq , hp freq , normalize-hi. Inlets: input signal , lo freq , hi freq , hi norm , reset., f 74
For high-pass: set LP freq =0 and hi/lo to 1, f 74
For low-pass: set HP freq >= SR/2 and hi/lo to 0, f 74
Shelving: HP and LP specify shelving band. Gain difference is about HP/LP cubed (so HP=2LP should give about 18 dB , for example.), f 74

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

loadbang #5
└─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    └─▶ t f b #16  (inlet 0: Wert)
        ├─▶ / 24000 #41  (inlet 0: Wert (heiß))
        │   └─▶ buttercoef3 #39  (inlet 0: Frequenz)
        │       ├─▶ *~ #11  (inlet 1: Faktor)
        │       │   └─▶ rpole~  (inlet 0: Signal)
        │       │       └─▶ *~ #3  (inlet 0: Signal)
        │       │           └─▶ cpole~ #1  (inlet 0: Signal (Realteil))
        │       ├─▶ *~ #3  (inlet 1: Faktor)
        │       │   └─▶ cpole~ #1  (inlet 0: Signal (Realteil))  … bereits oben
        │       ├─▶ rpole~  (inlet 1: Koeffizient)
        │       │   └─▶ *~ #3  (inlet 0: Signal)  … bereits oben
        │       ├─▶ cpole~ #1  (inlet 2: Koeffizient)
        │       │   ├─▶ cpole~ #2  (inlet 0: Signal (Realteil))
        │       │   │   └─▶ /~ #12  (inlet 0: Signal)
        │       │   │       └─▶ rzero~  (inlet 0: Signal)
        │       │   └─▶ cpole~ #2  (inlet 1: Signal (Imaginärteil))
        │       │       └─▶ /~ #12  (inlet 0: Signal)  … bereits oben
        │       ├─▶ cpole~ #2  (inlet 2: Koeffizient)
        │       │   └─▶ /~ #12  (inlet 0: Signal)  … bereits oben
        │       ├─▶ cpole~ #1  (inlet 3)
        │       │   ├─▶ cpole~ #2  (inlet 0: Signal (Realteil))  … bereits oben
        │       │   └─▶ cpole~ #2  (inlet 1: Signal (Imaginärteil))  … bereits oben
        │       └─▶ cpole~ #2  (inlet 3)
        │           └─▶ /~ #12  (inlet 0: Signal)  … bereits oben
        └─▶ samplerate~ #13  (inlet 0)
            └─▶ / 2 #14  (inlet 0: Wert (heiß))
                └─▶ / 24000 #41  (inlet 1: Divisor (kalt))
                    └─▶ buttercoef3 #39  (inlet 0: Frequenz)  … bereits oben

inlet #17
└─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    └─▶ t f b #16  (inlet 0: Wert)  … bereits oben

loadbang #18
└─▶ f \$3  (inlet 0: setzen und ausgeben (heiß))
    └─▶ tgl  (inlet 0: 0/1)
        ├─▶ buttercoef3 #39  (inlet 1)
        │   ├─▶ *~ #11  (inlet 1: Faktor)  … bereits oben
        │   ├─▶ *~ #3  (inlet 1: Faktor)  … bereits oben
        │   ├─▶ rpole~  (inlet 1: Koeffizient)  … bereits oben
        │   ├─▶ cpole~ #1  (inlet 2: Koeffizient)  … bereits oben
        │   ├─▶ cpole~ #2  (inlet 2: Koeffizient)  … bereits oben
        │   ├─▶ cpole~ #1  (inlet 3)  … bereits oben
        │   └─▶ cpole~ #2  (inlet 3)  … bereits oben
        └─▶ buttercoef3 #40  (inlet 1)
            ├─▶ /~ #12  (inlet 1: Divisor)
            │   └─▶ rzero~  (inlet 0: Signal)  … bereits oben
            ├─▶ /~ #9  (inlet 1: Divisor)
            │   └─▶ czero~ #7  (inlet 0: Signal (Realteil))
            │       ├─▶ czero~ #8  (inlet 0: Signal (Realteil))
            │       │   └─▶ outlet~  (inlet 0: Audiosignal)
            │       └─▶ czero~ #8  (inlet 1: Signal (Imaginärteil))
            │           └─▶ outlet~  (inlet 0: Audiosignal)  … bereits oben
            ├─▶ rzero~  (inlet 1: Koeffizient)
            │   └─▶ /~ #9  (inlet 0: Signal)
            │       └─▶ czero~ #7  (inlet 0: Signal (Realteil))  … bereits oben
            ├─▶ czero~ #7  (inlet 2: Koeffizient)
            │   ├─▶ czero~ #8  (inlet 0: Signal (Realteil))  … bereits oben
            │   └─▶ czero~ #8  (inlet 1: Signal (Imaginärteil))  … bereits oben
            ├─▶ czero~ #8  (inlet 2: Koeffizient)
            │   └─▶ outlet~  (inlet 0: Audiosignal)  … bereits oben
            ├─▶ czero~ #7  (inlet 3)
            │   ├─▶ czero~ #8  (inlet 0: Signal (Realteil))  … bereits oben
            │   └─▶ czero~ #8  (inlet 1: Signal (Imaginärteil))  … bereits oben
            └─▶ czero~ #8  (inlet 3)
                └─▶ outlet~  (inlet 0: Audiosignal)  … bereits oben

inlet #19
└─▶ f \$3  (inlet 0: setzen und ausgeben (heiß))
    └─▶ tgl  (inlet 0: 0/1)  … bereits oben

loadbang #20
└─▶ f \$2  (inlet 0: setzen und ausgeben (heiß))
    └─▶ t f b #23  (inlet 0: Wert)
        ├─▶ / 24000 #42  (inlet 0: Wert (heiß))
        │   └─▶ buttercoef3 #40  (inlet 0: Frequenz)
        │       ├─▶ /~ #12  (inlet 1: Divisor)  … bereits oben
        │       ├─▶ /~ #9  (inlet 1: Divisor)  … bereits oben
        │       ├─▶ rzero~  (inlet 1: Koeffizient)  … bereits oben
        │       ├─▶ czero~ #7  (inlet 2: Koeffizient)  … bereits oben
        │       ├─▶ czero~ #8  (inlet 2: Koeffizient)  … bereits oben
        │       ├─▶ czero~ #7  (inlet 3)  … bereits oben
```

_(Darstellung gekürzt — der Patch hat mehr als 90 Kanten)_

## Objekte

- `rpole~`
- `cpole~` ×2
- `*~` ×2
- `clear`
- `loadbang` ×3
- `rzero~`
- `czero~` ×2
- `/~` ×2
- `tgl 15 0 empty empty empty 0 -6 0 8 #fcfcfc #000000 #000000 0 50`
- `samplerate~` ×2
- `/ 2` ×2
- `f \$1`
- `t f b` ×2
- `inlet` ×4
- `inlet~`
- `outlet~`
- `f \$2`
- `f \$3`
- `buttercoef3` ×2
- `/ 24000` ×2

