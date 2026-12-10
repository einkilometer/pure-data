# fft~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/fft~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/fft~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/fft~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 107 |
| Verbindungen | 32 |
| Verschachtelungstiefe | 2 |
| Canvas-Ebenen | 6 |

## Beschreibung

- forward and inverse complex FFT
- forward and inverse real FFT
There is no normalization , so that an FFT followed by an IFFT has a gain of N., f 57
See the FFT examples (section "I" of audio examples) to see how to use these in practice., f 57
see also:
frequency in bins, f 9
frequency in Hz, f 9
- forward real FFT
NONE
NONE
- inverse real FFT
- forward and inverse complex FFT
NONE
signal(s) - real part of frequency domain.
signal(s) - time domain real signal(s) to transform.
signal(s) - imaginary part of frequency.
signal(s) - real part of frequency domain signal(s).
signal(s) - imaginary part of frequency domain signal(s).
signal(s) - transformed time domain real signal(s).
signal(s) - real part of signal(s) to transform.
signal(s) - imaginary part of signal(s) to transform.
signal(s) - real part of transformed signal(s).
signal(s) - imaginary part of transformed signal(s).
<= click
<-- renormalize
<-- print resynthesis
DSP on/off
The real FFT outputs N/2+1 real parts and N/2-1 imaginary parts. The other outputs are zero. At DC and Nyquist there's no imaginary part , but the second through Nth output is as a real and imaginary pair , which can be thought of as the cosine and sin component strengths., f 57
DSP on/off
These objects have multichannel support., f 22
mutichannel signal support ----------->, f 20
updated for Pd version 0.54
graph --> analysis, f 9
<-- bash phase
The FFT objects do Fourier analyses and resynthesis of incoming real or complex signals. Complex signals are handled as pairs of signals (real and imaginary part.) The analysis size is one block and you can use [block~] or [switch~] to control the size (128 in this example)., f 57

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

floatatom #2
└─▶ * 48000  (inlet 0: Wert (heiß))
    └─▶ / 128  (inlet 0: Wert (heiß))
        └─▶ floatatom #0  (inlet 0: Wert)
            └─▶ osc~  (inlet 0: Frequenz)
                └─▶ fft~ #36  (inlet 0: Signal (re))
                    ├─▶ ifft~ #37  (inlet 0: Spektrum (re))
                    │   └─▶ /~ 128  (inlet 0: Signal)
                    │       └─▶ print~ resynthesized  (inlet 0: Signal)
                    ├─▶ Unterpatch #38  (inlet 0: je nach Inhalt)
                    ├─▶ ifft~ #37  (inlet 1: Spektrum (im))
                    └─▶ Unterpatch #38  (inlet 1)

msg „0.25“
└─▶ osc~  (inlet 1)

msg „0“
└─▶ osc~  (inlet 1)

bng #26
└─▶ Unterpatch #38  (inlet 2)

bng #28
└─▶ print~ resynthesized  (inlet 0: Signal)

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)
```

## Objekte

- `7 0 0 0 - - - 0`
- `* 48000`
- `4 0 0 0 - - - 0`
- `osc~`
- `fft~` ×3
- `ifft~` ×3
- `rfft~` ×3
- `rifft~` ×3
- `print~ resynthesized`
- `block~ 128`
- `/ 128`
- `/~ 128`
- `\; pd dsp \$1` ×2
- `0.25`
- `0`
- `cnv 1 700 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 450 5 empty empty INLET: 8 18 0 13 #202020 #000000 0` ×3
- `cnv 2 450 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 2 450 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0` ×2
- `cnv 1 450 1 empty empty 1st: 8 12 0 13 #9f9f9f #000000 0` ×2
- `cnv 1 450 1 empty empty 2nd: 8 12 0 13 #9f9f9f #000000 0` ×2
- `cnv 2 450 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 5 430 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 5 430 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 2 430 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 2 430 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 1 430 1 empty empty 1st: 8 12 0 13 #9f9f9f #000000 0` ×2
- `cnv 1 430 1 empty empty 2nd: 8 12 0 13 #9f9f9f #000000 0` ×2
- `cnv 5 450 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×2
- `set-dsp-tgl` ×2
- `snapshot~`
- `block~ 512`
- `/~ 512`
- `5 0 0 0 - - - 0` ×2
- `loadbang`
- `metro 100`
- `sig~ 5 15`
- `13 0 0 0 - - - 0`
- `inlet~` ×2
- `inlet`
- `tabwrite~ real`
- `tabwrite~ imaginary`
- `bng 19 250 50 0 empty empty empty 0 -10 0 12 #dfdfdf #000000 #000000`

