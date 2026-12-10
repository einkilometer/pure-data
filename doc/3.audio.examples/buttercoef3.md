# buttercoef3

Pure Data documentation (doc) / 3.audio.examples · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/buttercoef3.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/buttercoef3.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/buttercoef3.pd.txt#L1>

_43 Objekte · 33 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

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
    ├─▶ msg „0.667“  (inlet 0: Bang löst Ausgabe aus)
    │   └─▶ expr $f1*1.5708  (inlet 0: variabler Eingang 1)
    │       └─▶ t f f, f 7  (inlet 0: Wert)
    │           ├─▶ expr (1 - $f2*$f2) / (1 + $f2*$f2 + 2*$f2*cos($f1)) #29  (inlet 0: variabler Eingang 1)
    │           │   ├─▶ outlet #23  (inlet 0: Wert)
    │           │   └─▶ expr (($f2-$f1)*($f2-$f1)+$f3*$f3)  (inlet 1: variabler Eingang 2)
    │           └─▶ expr 2*$f2*sin($f1) / (1 + $f2*$f2 + 2*$f2*cos($f1))  (inlet 0: variabler Eingang 1)
    │               └─▶ t f f #11  (inlet 0: Wert)
    │                   ├─▶ outlet #17  (inlet 0: Wert)
    │                   ├─▶ expr (($f2-$f1)*($f2-$f1)+$f3*$f3)  (inlet 2)
    │                   └─▶ * -1  (inlet 0: Wert (heiß))
    │                       └─▶ outlet #21  (inlet 0: Wert)
    └─▶ clip 0 1  (inlet 0: Wert)
        └─▶ expr tan($f1*1.57)  (inlet 0: variabler Eingang 1)
            └─▶ floatatom  (inlet 0: Wert)
                ├─▶ expr (1 - $f2*$f2) / (1 + $f2*$f2 + 2*$f2*cos($f1)) #29  (inlet 1: variabler Eingang 2)
                ├─▶ expr 2*$f2*sin($f1) / (1 + $f2*$f2 + 2*$f2*cos($f1))  (inlet 1: variabler Eingang 2)
                └─▶ expr (1 - $f2*$f2) / (1 + $f2*$f2 + 2*$f2*cos($f1)) #31  (inlet 1: variabler Eingang 2)

loadbang
└─▶ f #7  (inlet 0: setzen und ausgeben (heiß))
    └─▶ expr 1 - 2*$f1  (inlet 0: variabler Eingang 1)
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

