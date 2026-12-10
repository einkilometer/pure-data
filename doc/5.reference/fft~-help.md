# fft~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/fft~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/fft~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/fft~-help.pd.txt#L1>

_107 Objekte · 32 Verbindungen · Tiefe 2 · 6 Canvas-Ebene(n)_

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

