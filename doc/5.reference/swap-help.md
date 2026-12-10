# swap-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/swap-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/swap-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/swap-help.pd.txt#L1>

_42 Objekte · 12 Verbindungen · Tiefe 1 · 2 Canvas-Ebene(n)_

## Beschreibung

sets second value and outputs both
sets first value
creation argument initializes first value
A common use of swap is to reverse the operands in arithmetic objects like this:, f 29
updated for Pd version 0.41
- swap two numbers , respecting right-to-left order, f 30
- swap two numbers , respecting right-to-left order., f 53
float - set left value , swap and output., f 42
float - set left value , swap and output.
bang - outputs the stored values swapped.
float - value from right/2nd inlet.
float - value from left/1st inlet.
1) float - initial right inlet value (default 0).
<= click
outputs the stored values swapped
The [swap] object swaps the positions of two incoming numbers. The number coming in through the right inlet will be sent to the left outlet and the number coming in left will come out right. Only the left inlet is hot and triggers output on both outlets. Output order is right to left as in [trigger]., f 62

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

floatatom #1
└─▶ swap 6.5, f 10  (inlet 0: Wert A)
    ├─▶ floatatom #0  (inlet 0: Wert)
    │   └─▶ print L  (inlet 0: beliebige Nachricht)
    └─▶ floatatom #8  (inlet 0: Wert)
        └─▶ print R  (inlet 0: beliebige Nachricht)

floatatom #2
└─▶ swap 6.5, f 10  (inlet 1: Wert B)

floatatom #13
└─▶ swap, f 6  (inlet 1: Wert B)
    ├─▶ -  (inlet 0: Wert (heiß))
    │   └─▶ floatatom #12  (inlet 0: Wert)
    └─▶ -  (inlet 1: Subtrahend (kalt))

floatatom #14
└─▶ swap, f 6  (inlet 0: Wert A)

bng
└─▶ swap 6.5, f 10  (inlet 0: Wert A)
```

