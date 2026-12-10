# clip-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/clip-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/clip-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/clip-help.pd.txt#L1>

_41 Objekte · 6 Verbindungen · Tiefe 1 · 2 Canvas-Ebene(n)_

## Beschreibung

lower limit
upper limit
optional creation arguments initialize lower and upper limits, f 34
incoming number to clip
updated for Pd version 0.47
see also:
- bound a number between two limits.
float - the clipped value., f 49
float - set lower limit., f 49
float - set upper limit., f 49
float - number to clip., f 61
bang - re clip last incoming number between the two limits.
1) float - initial lower limit (default 0)., f 49
2) float - initial upper limit (default 0)., f 49
<= click
- bound a number between two limits.
re clip
The [clip] object passes its signal input to its output , clipping it to lie between two limits.

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

floatatom #0
└─▶ clip 20 50  (inlet 1: untere Grenze)
    └─▶ floatatom #3  (inlet 0: Wert)
        └─▶ print clip  (inlet 0: beliebige Nachricht)

floatatom #1
└─▶ clip 20 50  (inlet 2: obere Grenze)

floatatom #8
└─▶ clip 20 50  (inlet 0: Wert)

bng
└─▶ clip 20 50  (inlet 0: Wert)
```

