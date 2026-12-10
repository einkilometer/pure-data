# vcf~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/vcf~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/vcf~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/vcf~-help.pd.txt#L1>

_66 Objekte · 9 Verbindungen · Tiefe 1 · 3 Canvas-Ebene(n)_

## Beschreibung

see also:
(band-pass)
real output
imaginary output
test input, f 5
Q
- unfriendly filters
signal - audio signal to be filtered.
- voltage-controlled band/low-pass filter
signal - resonant frequency in Hz.
1) float - initial Q (default 0).
signal - real output (band-pass filtered signal).
float - resonance Q.
signal - imaginary output ("low-pass" filtered signal).
clear - clear filter's memory., f 36
<= click
- voltage-controlled band/low-pass filter
- friendly filters
[vcf~] can take a signal to set the resonant frequency as in an analog voltage controlled filter ("vcf" for short). It is thus more expensive but more powerful than [bp~]. The resonance "Q" or filter sharpness is still only set by control messages., f 83
Listen to how the white noise input is filtered. The higher the Q , the more attenuation we have for frequencies besides the center frequency , so the less wide the frequency band is., f 32
[vcf~] is a one-pole complex filter with outlets for the real (left) and imaginary (right) parts , which are , respectively , a band-pass and a low-pass filter (that can be combined to allow other possibilities). The maximum gain is constant at 0dB , what makes the lowpass output more like a bandpass really , and similar to [bp~]., f 83
(low-pass)
argument initializes Q
(old table size)
(new table size)
Up to version 0.54 , [vcf~] relied on a 512-point cosine table. The default table size is now increased to 2048 points , which improves th filter's frequency resolution. To get the original 512-point tables you can run Pd with compatibility level set to 0.54., f 56
compatibility note (open):, f 13
updated for Pd version 0.55-2
<-- resonant frequency
reinitialize internal state, f 15

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

noise~
└─▶ vcf~ 1, f 20  (inlet 0: Signal)
    ├─▶ output~ #13  (inlet 0: Signal)
    └─▶ output~ #14  (inlet 0: Signal)

hsl #27
└─▶ floatatom #0  (inlet 0: Wert)
    └─▶ sig~ 200  (inlet 0: Zahl)
        └─▶ vcf~ 1, f 20  (inlet 1: Frequenz)

hsl #28
└─▶ floatatom #1  (inlet 0: Wert)
    └─▶ vcf~ 1, f 20  (inlet 2: Q)

msg „clear“
└─▶ vcf~ 1, f 20  (inlet 0: Signal)
```

