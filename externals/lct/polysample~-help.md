# polysample~-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/polysample~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/polysample~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/polysample~-help.pd.txt#L1>

_26 Objekte · 21 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

Either 1 or 60 is normal speed
Play 4 notes
An 8 voice version of sample~
All voices share the one sample
Chord

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

bng
└─▶ polysample~ samples/hello.wav  (inlet 0: Pitch/Note)
    ├─▶ out~ 0.1  (inlet 0: Audiosignal)
    └─▶ out~ 0.1  (inlet 1: Volume)

msg „samples/hello.wav“
└─▶ polysample~ samples/hello.wav  (inlet 2)

msg „samples/C4EP.wav“
└─▶ polysample~ samples/hello.wav  (inlet 2)

floatatom „Speed“ [0–127]
└─▶ polysample~ samples/hello.wav  (inlet 3)

floatatom „Start“ [0–1]
└─▶ polysample~ samples/hello.wav  (inlet 4)

floatatom „End“ [0–1]
└─▶ polysample~ samples/hello.wav  (inlet 5)

floatatom „Vel“ [0–127]
└─▶ polysample~ samples/hello.wav  (inlet 1: Trigger)

tgl
└─▶ tempo 120 1  (inlet 0: Start/Stopp)
    └─▶ msg „4“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ until  (inlet 0: Anzahl)
            └─▶ t b b  (inlet 0: Wert)
                ├─▶ random 36  (inlet 0: Bang (heiß))
                │   └─▶ + 36  (inlet 0: Wert (heiß))
                │       └─▶ quant 0 2 4 7 9  (inlet 0: Pitch)
                │           └─▶ polysample~ samples/hello.wav  (inlet 0: Pitch/Note)
                └─▶ random 50  (inlet 0: Bang (heiß))
                    └─▶ + 60  (inlet 0: Wert (heiß))
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

