# gate~-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/gate~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/gate~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/gate~-help.pd.txt#L1>

_15 Objekte · 11 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

Probabilistically let audio through or not
0 = never , 1 = always
0.5 = half the time
Arg 1 is likelihood value
Audio
Trig

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl „Repeat_on-off“
└─▶ gate 0  (inlet 1: Wahrscheinlichkeit 0..1)
    └─▶ bng „Start“  (inlet 0: beliebige Nachricht → Bang)
        ├─▶ gate~ 0.5  (inlet 1: Wahrscheinlichkeit)
        │   ├─▶ out~ 0.2  (inlet 0: Audiosignal)
        │   └─▶ out~ 0.2  (inlet 1: Volume)
        └─▶ sample~ samples/hello.wav  (inlet 0: Start)
            ├─▶ gate~ 0.5  (inlet 0: Signal)
            └─▶ gate 0  (inlet 0: Bang)

hsl
└─▶ out~ 0.2  (inlet 2)

floatatom „Probability_(0-1)“ [0–1]
└─▶ gate~ 0.5  (inlet 2)

tgl „Toggle“
└─▶ gate~ 0.5  (inlet 2)
```

