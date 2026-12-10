# cycle-test-all

Live Coding Toolkit for Pure Data (lct) / Examples · `Beispiel-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/cycle-test-all.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/cycle-test-all.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/cycle-test-all.pd.txt#L1>

_16 Objekte · 18 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

Click message boxes

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl
└─▶ tempo 120 0.25  (inlet 0: Start/Stopp)
    ├─▶ cycle 60 100 1  (inlet 0: Pitch)
    │   ├─▶ synth~ 1500  (inlet 0: Frequenz)
    │   │   ├─▶ out~ 0.1 #13  (inlet 0: Audiosignal)
    │   │   └─▶ out~ 0.1 #13  (inlet 1: Volume)
    │   └─▶ synth~ 1500  (inlet 1: Trigger)
    └─▶ cycle 36 100 4  (inlet 0: Pitch)
        ├─▶ synth~ 500  (inlet 0: Frequenz)
        │   ├─▶ out~ 0.1 #14  (inlet 0: Audiosignal)
        │   └─▶ out~ 0.1 #14  (inlet 1: Volume)
        └─▶ synth~ 500  (inlet 1: Trigger)

msg „100 80“
└─▶ cycle 60 100 1  (inlet 2)

floatatom „Delay_offset_in_ms“ [0–1000]
└─▶ cycle 60 100 1  (inlet 4)

msg „2 1 1 2 3 1“
└─▶ cycle 60 100 1  (inlet 3)

floatatom „BPM“ [0–300]
└─▶ tempo 120 0.25  (inlet 1: BPM (kalt))

msg „60 64 67 0“
└─▶ cycle 60 100 1  (inlet 1: Velocity)

floatatom „Vol“ [0–1] #8
└─▶ out~ 0.1 #13  (inlet 2)

floatatom „Vol“ [0–1] #9
└─▶ out~ 0.1 #14  (inlet 2)
```

