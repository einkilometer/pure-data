# butterworth3~

Pure Data documentation (doc) / 3.audio.examples · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/butterworth3~.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/butterworth3~.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/butterworth3~.pd.txt#L1>

_43 Objekte · 55 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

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
        │       ├─▶ rpole~  (inlet 1: Koeffizient)
        │       ├─▶ cpole~ #1  (inlet 2: Koeffizient)
        │       │   ├─▶ cpole~ #2  (inlet 0: Signal (Realteil))
        │       │   │   └─▶ /~ #12  (inlet 0: Signal)
        │       │   │       └─▶ rzero~  (inlet 0: Signal)
        │       │   └─▶ cpole~ #2  (inlet 1: Signal (Imaginärteil))
        │       ├─▶ cpole~ #2  (inlet 2: Koeffizient)
        │       ├─▶ cpole~ #1  (inlet 3)
        │       └─▶ cpole~ #2  (inlet 3)
        └─▶ samplerate~ #13  (inlet 0)
            └─▶ / 2 #14  (inlet 0: Wert (heiß))
                └─▶ / 24000 #41  (inlet 1: Divisor (kalt))

inlet #17
└─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))

loadbang #18
└─▶ f \$3  (inlet 0: setzen und ausgeben (heiß))
    └─▶ tgl  (inlet 0: 0/1)
        ├─▶ buttercoef3 #39  (inlet 1)
        └─▶ buttercoef3 #40  (inlet 1)
            ├─▶ /~ #12  (inlet 1: Divisor)
            ├─▶ /~ #9  (inlet 1: Divisor)
            │   └─▶ czero~ #7  (inlet 0: Signal (Realteil))
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

