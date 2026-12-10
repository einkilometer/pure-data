# cos~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/cos~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/cos~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/cos~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 78 |
| Verbindungen | 29 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 5 |

## Beschreibung

see also:
- cosine wavetable.
signal(s) - input from 0-1 (wraps into 0-1 if outside this range)., f 67
signal(s) - cosine output according to the input., f 63
1) float - sets a single input value.
click =>
<-- scroll to set input value, f 16
- cosine wavetable
For a proper cosine function with input in radians and other trigonometric functions , see [expr~]., f 64
DSP on/off
carrier
modulator
index
This is a simple phase modulation patch., f 22
[cos~] works with multichannel signals , here's an example., f 31
DSP on/off
mutichannel signal support ----------->, f 20
The [cos~] object is a cosine wavetable reader. The input is a linear index from 0 to 1 and you can also consider it a cosine trigonometric function of the input multiplied by two pi. Values outside the 0-1 range get wrapped inside this range like in the [wrap~] object., f 64
You can use [cos~] in conjunction with [phasor~] to implement an osicllator just like [osc~] , but you then have access to the phase signal and this way you can also achieve phase modulation , see example in the subpatch -->, f 61
(old table size)
(new table size)
Up to version 0.54 , [cos~] relied on a 512-point cosine table , which was adequate for most "computer music" applications in the 90s with a signal-to-noise ratio of about 110 dB. The default table size is now increased to 2048 points , improving signal-to-noise by an additional 36 dB. To get the original 512-point tables you can run Pd with compatibility level set to 0.54., f 56
compatibility note (open):, f 13
updated for Pd version 0.55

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

hsl
└─▶ floatatom #4  (inlet 0: Wert)
    └─▶ sig~  (inlet 0: Zahl)
        └─▶ cos~ #14  (inlet 0: Phasenindex)
            └─▶ snapshot~  (inlet 0: Signal)
                └─▶ floatatom #3  (inlet 0: Wert)

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)

r bang
└─▶ snapshot~  (inlet 0: Signal)
```

## Objekte

- `cos~` ×5
- `snapshot~` ×2
- `sig~`
- `10 0 0 0 - - - 0` ×2
- `osc~`
- `tabread4~`
- `cos`
- `expr~`
- `\; pd dsp \$1` ×2
- `cnv 1 515 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENT: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `hsl 162 19 0 1 0 0 empty empty empty -2 -10 0 12 #dfdfdf #000000 #000000 0 1` ×2
- `set-dsp-tgl` ×2
- `+~`
- `output~`
- `declare -stdpath ./`
- `5 0 0 0 - - - 0` ×4
- `phasor~ 400`
- `osc~ 50`
- `*~`
- `line~`
- `\$1 10`
- `8 0 0 0 - - - 0`
- `loadbang` ×2
- `0.5`
- `r bang`
- `metro 100`
- `s bang`
- `20 0 0 0 - - - 0`
- `sig~ 0.5 0.75`
- `wrap~`
- `\; pd compatibility 0.54`
- `\; pd compatibility 0.55`

