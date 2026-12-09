# buttercoef3

Pure Data documentation (doc) / 3.audio.examples · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/buttercoef3.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/buttercoef3.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/buttercoef3.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 43 |
| Verbindungen | 33 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

1 to normalize at Nyquist
characteristic frequency , 0(DC) to 1(Nyquist)
imag2a
real1
real2
imag2b
normalizer1
normalizer2
0 to normalize at DC
3-pole (or zero) Butterworth filter coefficient calculator
"theta" in units of pi/2
conjugate pair of pole/zero locations:
real part: (1-r*r)/(1+r*r-2rcos(th))
imaginary part: 2rsin(th)/(...)
real-valued one , theta=0

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet #0
└─▶ t b b b f  (inlet 0: Wert)
    ├─▶ f #12  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ t f f #28  (inlet 0: Wert)
    │       ├─▶ expr abs($f1-$f2)  (inlet 0: variabler Eingang 1)
    │       │   └─▶ outlet #13  (inlet 0: Wert)
    │       └─▶ expr (($f2-$f1)*($f2-$f1)+$f3*$f3)  (inlet 0: variabler Eingang 1)
    │           └─▶ outlet #25  (inlet 0: Wert)
    ├─▶ msg „0“  (inlet 0: Bang löst Ausgabe aus)
    │   └─▶ expr (1 - $f2*$f2) / (1 + $f2*$f2 + 2*$f2*cos($f1)) #31  (inlet 0: variabler Eingang 1)
    │       ├─▶ outlet #16  (inlet 0: Wert)
    │       └─▶ expr abs($f1-$f2)  (inlet 1: variabler Eingang 2)
    │           └─▶ outlet #13  (inlet 0: Wert)  … bereits oben
    ├─▶ msg „0.667“  (inlet 0: Bang löst Ausgabe aus)
    │   └─▶ expr $f1*1.5708  (inlet 0: variabler Eingang 1)
    │       └─▶ t f f, f 7  (inlet 0: Wert)
    │           ├─▶ expr (1 - $f2*$f2) / (1 + $f2*$f2 + 2*$f2*cos($f1)) #29  (inlet 0: variabler Eingang 1)
    │           │   ├─▶ outlet #23  (inlet 0: Wert)
    │           │   └─▶ expr (($f2-$f1)*($f2-$f1)+$f3*$f3)  (inlet 1: variabler Eingang 2)
    │           │       └─▶ outlet #25  (inlet 0: Wert)  … bereits oben
    │           └─▶ expr 2*$f2*sin($f1) / (1 + $f2*$f2 + 2*$f2*cos($f1))  (inlet 0: variabler Eingang 1)
    │               └─▶ t f f #11  (inlet 0: Wert)
    │                   ├─▶ outlet #17  (inlet 0: Wert)
    │                   ├─▶ expr (($f2-$f1)*($f2-$f1)+$f3*$f3)  (inlet 2)
    │                   │   └─▶ outlet #25  (inlet 0: Wert)  … bereits oben
    │                   └─▶ * -1  (inlet 0: Wert (heiß))
    │                       └─▶ outlet #21  (inlet 0: Wert)
    └─▶ clip 0 1  (inlet 0: Wert)
        └─▶ expr tan($f1*1.57)  (inlet 0: variabler Eingang 1)
            └─▶ floatatom  (inlet 0: Wert)
                ├─▶ expr (1 - $f2*$f2) / (1 + $f2*$f2 + 2*$f2*cos($f1)) #29  (inlet 1: variabler Eingang 2)
                │   ├─▶ outlet #23  (inlet 0: Wert)  … bereits oben
                │   └─▶ expr (($f2-$f1)*($f2-$f1)+$f3*$f3)  (inlet 1: variabler Eingang 2)  … bereits oben
                ├─▶ expr 2*$f2*sin($f1) / (1 + $f2*$f2 + 2*$f2*cos($f1))  (inlet 1: variabler Eingang 2)
                │   └─▶ t f f #11  (inlet 0: Wert)  … bereits oben
                └─▶ expr (1 - $f2*$f2) / (1 + $f2*$f2 + 2*$f2*cos($f1)) #31  (inlet 1: variabler Eingang 2)
                    ├─▶ outlet #16  (inlet 0: Wert)  … bereits oben
                    └─▶ expr abs($f1-$f2)  (inlet 1: variabler Eingang 2)  … bereits oben

loadbang
└─▶ f #7  (inlet 0: setzen und ausgeben (heiß))
    └─▶ expr 1 - 2*$f1  (inlet 0: variabler Eingang 1)
        └─▶ f #12  (inlet 1: nur setzen, ohne Ausgabe (kalt))
            └─▶ t f f #28  (inlet 0: Wert)  … bereits oben

inlet #6
└─▶ f #7  (inlet 0: setzen und ausgeben (heiß))
    └─▶ expr 1 - 2*$f1  (inlet 0: variabler Eingang 1)  … bereits oben
```

## Objekte

- `inlet` ×2
- `5 0 0 0 - - - 0`
- `t f f, f 7`
- `0.667`
- `0`
- `loadbang`
- `f` ×2
- `expr 1 - 2*$f1`
- `t b b b f`
- `* -1`
- `t f f` ×2
- `outlet` ×6
- `expr (($f2-$f1)*($f2-$f1)+$f3*$f3)`
- `expr (1 - $f2*$f2) / (1 + $f2*$f2 + 2*$f2*cos($f1))` ×2
- `expr 2*$f2*sin($f1) / (1 + $f2*$f2 + 2*$f2*cos($f1))`
- `clip 0 1`
- `expr tan($f1*1.57)`
- `expr $f1*1.5708`
- `expr abs($f1-$f2)`

