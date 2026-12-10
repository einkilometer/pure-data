# rzero_rev~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/rzero_rev~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/rzero_rev~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/rzero_rev~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 83 |
| Verbindungen | 17 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 4 |

## Beschreibung

Stuff to test it:
where y[n] is the output , x[n] the input , and a[n] the filter coefficient. The filter is always stable., f 56
y[n] = -a[n] * x[n] + x[n-1]
The transfer function is H(Z) = -a + Z^-1.
<= creation argument initializes filter coefficient
<= filter coefficient (may be a signal)
<= set internal state
<= clear internal state to zero
<= signal to filter
see also:
real
complex
1-pole
1-zero
1-zero , reversed, f 8
summary of raw filters:, f 12
- user-friendly filters
- not so friendly
real one-zero "reverse" filter
signal -
signal -
clear -
- real one-zero "reverse" filter.
real signal to filter., f 49
set <float> -
set internal state., f 49
clear internal state to zero (same as "set 0")., f 49
filter coefficient., f 49
signal - filtered signal.
1) float - filter coefficient (default 0)., f 43
<= click
updated for Pd version 0.38
[rzero_rev~] filters an audio signal (left inlet) via a raw one-zero (non-recursive) real filter , whose coefficient is controlled by a creation argument or by an audio signal (right inlet). The impulse response is that of [rzero~] reversed in time., f 68
The action of [rzero_rev~] is:, f 31
Pd also provides a suite of user-friendly filters. This and other raw filters are provided for situations which the user-friendly ones can't handle. See Chapter 8 of http://msp.ucsd.edu/techniques.htm for an introduction to the necessary theory (click) ->, f 69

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

floatatom
└─▶ rzero_rev~ 1  (inlet 1: Koeffizient)

osc~ 100
└─▶ rzero_rev~ 1  (inlet 0: Signal)

msg „clear“
└─▶ rzero_rev~ 1  (inlet 0: Signal)

msg „set 1“
└─▶ rzero_rev~ 1  (inlet 0: Signal)

bng
└─▶ Unterpatch #35  (inlet 0: je nach Inhalt)
```

## Objekte

- `4 0 0 0 - - - 0`
- `osc~ 100`
- `clear`
- `set 1` ×2
- `osc~`
- `5 0 0 0 - - - 0` ×2
- `env~ 16384`
- `tgl 19 0 empty empty empty 0 -6 0 8 #dfdfdf #000000 #000000 0 1`
- `*~`
- `4 -100 100 0 - - - 0`
- `/ 100`
- `rzero_rev~` ×4
- `output~`
- `declare -stdpath ./`
- `rzero_rev~ 1`
- `lop~`
- `rzero~`
- `cpole~`
- `rpole~`
- `czero~`
- `czero_rev~`
- `hip~`
- `bp~`
- `vcf~`
- `bob~`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000`
- `inlet`
- `pdcontrol`
- `browse http://msp.ucsd.edu/techniques/latest/book-html/node127.html`
- `biquad~`
- `fexpr~`
- `slop~, f 7`
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENT: 8 12 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 1 520 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2

