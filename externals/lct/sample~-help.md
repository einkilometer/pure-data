# sample~-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/sample~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/sample~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/sample~-help.pd.txt#L1>

_17 Objekte · 15 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

Either 1 or 60 is normal speed
load and playback a mono or stereo sample

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „samples/hello.wav“
└─▶ sample~ samples/hello.wav  (inlet 2)
    ├─▶ out~ 0.5  (inlet 0: Audiosignal)
    └─▶ out~ 0.5  (inlet 1: Volume)

bng
└─▶ sample~ samples/hello.wav  (inlet 0: Start)

msg „samples/C4EP.wav“
└─▶ sample~ samples/hello.wav  (inlet 2)

tgl
└─▶ tempo 130 0.5  (inlet 0: Start/Stopp)
    └─▶ rand 60 5 12 100  (inlet 0: Bang)
        └─▶ quant 0 2 4 7 9  (inlet 0: Pitch)
            └─▶ sample~ samples/hello.wav  (inlet 0: Start)

floatatom „Speed“ [0–127]
└─▶ sample~ samples/hello.wav  (inlet 3)

floatatom „Start“ [0–1]
└─▶ sample~ samples/hello.wav  (inlet 4)

floatatom „End“ [0–1]
└─▶ sample~ samples/hello.wav  (inlet 5)

hsl
└─▶ sample~ samples/hello.wav  (inlet 6)

floatatom „Vel“ [0–127]
└─▶ sample~ samples/hello.wav  (inlet 1: Geschwindigkeit)

msg „samples/Birds.wav“
└─▶ sample~ samples/hello.wav  (inlet 2)
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

