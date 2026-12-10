# randseq-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/randseq-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/randseq-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/randseq-help.pd.txt#L1>

_21 Objekte · 20 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

Generate a random sequence of numbers
Outputs a list
Ranging from the base up to bass plus the rand max

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl „Start“
├─▶ tempo 120 0.25  (inlet 0: Start/Stopp)
│   └─▶ cycle 1 90  (inlet 0: Pitch)
│       ├─▶ quant 0 3 5 7 9  (inlet 0: Pitch)
│       │   └─▶ floatatom #3  (inlet 0: Wert)
│       │       └─▶ synth~, f 11  (inlet 0: Frequenz)
│       │           ├─▶ out~ 0.5  (inlet 0: Audiosignal)
│       │           └─▶ out~ 0.5  (inlet 1: Volume)
│       └─▶ floatatom #18  (inlet 0: Wert)
│           └─▶ synth~, f 11  (inlet 1: Trigger)
└─▶ sel 1  (inlet 0: Wert)
    └─▶ bng „Gen“  (inlet 0: beliebige Nachricht → Bang)
        └─▶ randseq 8 36 12  (inlet 0: Bang)
            └─▶ cycle 1 90  (inlet 1: Velocity)

bng „Resend“
└─▶ randseq 8 36 12  (inlet 5)

floatatom „Steps“ [0–100]
└─▶ randseq 8 36 12  (inlet 1)

floatatom „Rand“ [0–100000]
└─▶ randseq 8 36 12  (inlet 3)

floatatom „Base“
└─▶ randseq 8 36 12  (inlet 2)

floatatom „Expand“
└─▶ randseq 8 36 12  (inlet 4)

bng
└─▶ randseq 8 60 60  (inlet 0: Bang)
    └─▶ cycle 1 90  (inlet 2)
```

