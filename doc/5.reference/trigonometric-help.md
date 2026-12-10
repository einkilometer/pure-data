# trigonometric-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/trigonometric-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/trigonometric-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/trigonometric-help.pd.txt#L1>

_75 Objekte · 15 Verbindungen · Tiefe 1 · 2 Canvas-Ebene(n)_

## Beschreibung

see also:
NONE, f 5
bang - output the function on the previously set values.
float -
float - function result output.
float - function result output., f 51
float -
float - input value to the function and output result.
1) float -
initialize right inlet (default 0).
Trigonometric functions:
- calculate sine (input in radians)., f 66
- calculate cosine (input in radians)., f 66
- calculate tangent (input in radians)., f 66
- calculate arc-tangent (input in radians)., f 66
right side input ('x' coordinate)., f 56
left side input ('y' coordinate)., f 56
- calculate arc-tangent from coordinate pairs (y , x)., f 66
<= click
<-- convert to radians, f 11
updated for Pd version 0.54
- trigonometric functions
Here are some control rate trigonometric funtcions. Unlike [cos~] , which is a cosine wavetable reader , these functions take inputs in radians., f 27
(etc.) - unary operators
(etc.) - binary operators
(etc.) - other binary operators
<-- degrees
Y
X
The arc tangent ([atan]) takes two forms. The [atan2] version takes a coordinate pair (y-vertical / x-horizontal) and gives you an angle in radians between -pi and pi. It also takes a bang message in the left inlet to evaluate the operation with the values that were previously set., f 43

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

floatatom #0
└─▶ t b f  (inlet 0: Wert)
    ├─▶ atan2 #23  (inlet 0: y (heiß))
    │   └─▶ floatatom #1  (inlet 0: Wert)
    └─▶ atan2 #23  (inlet 1: x (kalt))

floatatom #2
└─▶ atan2 #23  (inlet 0: y (heiß))

floatatom #4
└─▶ atan #14  (inlet 0: Wert (heiß))
    └─▶ floatatom #3  (inlet 0: Wert)

floatatom #8
└─▶ / 360  (inlet 0: Wert (heiß))
    └─▶ * 6.28319  (inlet 0: Wert (heiß))
        ├─▶ sin #7  (inlet 0: Wert (heiß))
        │   └─▶ floatatom #9  (inlet 0: Wert)
        ├─▶ cos #12  (inlet 0: Wert (heiß))
        │   └─▶ floatatom #6  (inlet 0: Wert)
        └─▶ tan #13  (inlet 0: Wert (heiß))
            └─▶ floatatom #5  (inlet 0: Wert)
```

