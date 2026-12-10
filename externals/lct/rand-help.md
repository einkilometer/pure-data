# rand-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/rand-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/rand-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/rand-help.pd.txt#L1>

_24 Objekte · 12 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

Null
Linear
Gaussian
Walk
Mean-Dev
Start-Dev-Min-Max
Centre-Dev
inlets - trig , centre , dev , min , max

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

bng #1
└─▶ rand  (inlet 0: Bang)
    ├─▶ floatatom #2  (inlet 0: Wert)
    └─▶ bng #3  (inlet 0: beliebige Nachricht → Bang)

bng #4
└─▶ rand 5 5  (inlet 0: Bang)
    ├─▶ floatatom #5  (inlet 0: Wert)
    └─▶ bng #6  (inlet 0: beliebige Nachricht → Bang)

bng #7
└─▶ rand 60 3  (inlet 0: Bang)
    ├─▶ floatatom #9  (inlet 0: Wert)
    └─▶ bng #8  (inlet 0: beliebige Nachricht → Bang)

bng #14
└─▶ rand 60 4 20 90  (inlet 0: Bang)
    ├─▶ floatatom #16  (inlet 0: Wert)
    └─▶ bng #15  (inlet 0: beliebige Nachricht → Bang)
```

