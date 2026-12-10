# czero_rev~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/czero_rev~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/czero_rev~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/czero_rev~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 117 |
| Verbindungen | 52 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 4 |

## Beschreibung

Stuff to test it:
coefficient (real and imaginary part)
where y[n] is the output , x[n] the input , and a[n] the filter coefficient (all complex numbers). The filter is always stable., f 64
The transfer function is H(Z) = -a + Z^-1., f 64
see also:
real
complex
1-pole
1-zero
1-zero , reversed, f 8
summary of raw filters:, f 12
- user-friendly filters
- not so friendly
updated for Pd version 0.38
- complex one-zero "reverse" filter
signal -
signal to filter (real part)., f 49
signal -
signal to filter (imaginary part)., f 49
signal -
signal -
filter coefficient (imaginary part)., f 49
filter coefficient (real part)., f 49
clear -
set internal state (real and imaginary part)., f 49
clear internal state to zero (same as "set 0 0").
1) list - real and imaginary part of coefficient (default 0 0)., f 64
signal - filtered signal , imaginary part.
signal - filtered signal , real part.
set <float , float> -
<= click
- complex one-zero "reverse" filter
[czero_rev~] filters a complex audio signal (first two inlets) via a raw one-zero (non-reccursive) filter , whose coefficients are controlled by creation arguments or by another complex audio signal (remaining two inlets). The impulse response is that of "rzero" reversed in time., f 64
<-- creation arguments initialize filter
<-- filter coefficient (imaginary part)
<-- filter coefficient (real part)
<-- signal to filter (imaginary part)
<-- clear internal state (last samples) to zero
<-- signal to filter (real part)
Pd also provides a suite of user-friendly filters. This and other raw filters are provided for situations which the user-friendly ones can't handle. See Chapter 8 of http://msp.ucsd.edu/techniques.htm for an introduction to the necessary theory (click) -->, f 69
The action of [czero_rev~] is:
y[n] = -a[n] * x[n] + x[n-1]
<-- set internal state (real & imaginary parts)

## Ablauf

> **Wie das zu lesen ist:** jede Zeile ist eine Verbindung im Patch —
> links das sendende Objekt, rechts das empfangende. `(inlet N: …)` nennt den
> Eingang, an dem die Verbindung landet, und was er bedeutet. Die Einrückung
> zeigt, was das angesprochene Objekt daraufhin weiterreicht; ein Objekt kann
> mehrere Ausgänge haben, deshalb entstehen Bäume.
>
> Pd setzt bei mehreren Eingängen zuerst den **rechten** und löst mit dem
> **linken** die Ausgabe aus („heiß“/„kalt“) — diese Reihenfolge ist Teil der
> Funktion eines Patches, nicht bloß eine Zeichenreihenfolge.

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

osc~ 100
└─▶ czero_rev~ 0.9 0.4  (inlet 0: Signal (Realteil))

msg „clear“
└─▶ czero_rev~ 0.9 0.4  (inlet 0: Signal (Realteil))

sig~ #3
└─▶ czero_rev~ 0.9 0.4  (inlet 1: Signal (Imaginärteil))

sig~ #4
└─▶ czero_rev~ 0.9 0.4  (inlet 2: Koeffizient)

sig~ #5
└─▶ czero_rev~ 0.9 0.4  (inlet 3)

msg „set 0.6 0.8“
└─▶ czero_rev~ 0.9 0.4  (inlet 0: Signal (Realteil))

bng
└─▶ Unterpatch #32  (inlet 0: je nach Inhalt)
```

## Objekte

- `osc~ 100`
- `clear` ×2
- `env~ 16384` ×4
- `5 0 0 0 - - - 0` ×7
- `4 -1000 1000 0 - - - 0`
- `cos~` ×3
- `phasor~` ×2
- `/ 1000` ×2
- `-~ 0.25`
- `*~` ×2
- `cpole~` ×3
- `*~ -1`
- `czero_rev~` ×5
- `*~ 0.02`
- `sig~ 1.1`
- `output~`
- `declare -stdpath ./`
- `sig~` ×3
- `set 0.6 0.8`
- `lop~`
- `rzero~`
- `rpole~`
- `rzero_rev~`
- `czero~`
- `hip~`
- `bp~`
- `vcf~`
- `bob~`
- `biquad~`
- `inlet`
- `pdcontrol`
- `browse http://msp.ucsd.edu/techniques/latest/book-html/node127.html`
- `fexpr~`
- `slop~, f 7`
- `cnv 1 520 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #9f9f9f #000000 0` ×2
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #9f9f9f #000000 0` ×2
- `cnv 1 550 1 empty empty 3rd: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 1 550 1 empty empty 4th: 8 12 0 13 #9f9f9f #000000 0`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000`
- `czero_rev~ 0.9 0.4`

