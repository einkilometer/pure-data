# polysynth~-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/polysynth~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/polysynth~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/polysynth~-help.pd.txt#L1>

_17 Objekte · 14 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

Play 4 notes
Inlet 1 - pitch
Inlet 2 - velocity
An 8 voice version of synth~

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „4“
└─▶ until  (inlet 0: Anzahl)
    └─▶ t b b  (inlet 0: Wert)
        ├─▶ random 36  (inlet 0: Bang (heiß))
        │   └─▶ + 36  (inlet 0: Wert (heiß))
        │       └─▶ quant 0 2 4 7 9  (inlet 0: Pitch)
        │           └─▶ polysynth~ 200 12 350  (inlet 0: Pitch (Inlet 1))
        │               ├─▶ out~ 0.1  (inlet 0: Audiosignal)
        │               └─▶ out~ 0.1  (inlet 1: Volume)
        └─▶ random 50  (inlet 0: Bang (heiß))
            └─▶ + 60  (inlet 0: Wert (heiß))
                └─▶ polysynth~ 200 12 350  (inlet 1: Velocity)

floatatom „Cutoff“ [0–10000]
└─▶ polysynth~ 200 12 350  (inlet 2: Trigger)

floatatom „Attack“ [0–2000]
└─▶ polysynth~ 200 12 350  (inlet 3)

floatatom „Release“ [0–2000]
└─▶ polysynth~ 200 12 350  (inlet 4)
```

