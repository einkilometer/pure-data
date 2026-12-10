# sizingtest

Pure Data documentation (doc) / 7.stuff/tools · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/tools/sizingtest.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/tools/sizingtest.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/tools/sizingtest.pd.txt#L1>

_53 Objekte · 27 Verbindungen · Tiefe 1 · 3 Canvas-Ebene(n)_

## Beschreibung

This is a very long comment which should wrap right
layout and object sizing test patch

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

floatatom #6
└─▶ vsl 15 128 0 127 0 0 empty empty vslider 17 2 0 10 #fcc4c4
#00fc04 #000000 0 0  (inlet 0: Wert)
    └─▶ floatatom #5  (inlet 0: Wert)

floatatom #7
└─▶ hsl  (inlet 0: Wert)
    └─▶ floatatom #3  (inlet 0: Wert)

floatatom #10
└─▶ osc~  (inlet 0: Frequenz)
    └─▶ dac~ 1  (inlet 0: linkes Signal)

floatatom #23
└─▶ tgl „toggle“  (inlet 0: 0/1)
    └─▶ floatatom #22  (inlet 0: Wert)

tgl
└─▶ route 1 2 3 4  (inlet 0: Liste)
    ├─▶ bng #12  (inlet 0: beliebige Nachricht → Bang)
    ├─▶ bng #13  (inlet 0: beliebige Nachricht → Bang)
    ├─▶ bng #14  (inlet 0: beliebige Nachricht → Bang)
    └─▶ bng #15  (inlet 0: beliebige Nachricht → Bang)

floatatom #27
└─▶ nbx „-1e+37“ #26  (inlet 0: Wert)
    └─▶ floatatom #28  (inlet 0: Wert)

floatatom #31
└─▶ hradio 15 1 0 8 empty empty hradio 8 -8 0 10 #fcfcc4
#0c4044 #000000 0  (inlet 0: Wert)
    └─▶ floatatom #32  (inlet 0: Wert)

floatatom #33
└─▶ vradio „vradio“  (inlet 0: Wert)
    └─▶ floatatom #34  (inlet 0: Wert)
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

