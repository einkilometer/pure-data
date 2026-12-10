# vcf~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/vcf~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/vcf~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/vcf~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 66 |
| Verbindungen | 9 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 3 |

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

## Objekte

- `8 0 0 0 - - - 0`
- `5 0 0 0 - - - 0`
- `vcf~` ×2
- `bp~`
- `vcf~ 1, f 20`
- `bob~`
- `noise~`
- `output~` ×2
- `lop~`
- `hip~`
- `declare -stdpath ./`
- `biquad~`
- `slop~, f 7`
- `cpole~, f 7`
- `fexpr~`
- `cnv 1 640 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 490 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 2 490 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 2 490 2 empty empty ARGUMENT: 8 12 0 13 #202020 #000000 0`
- `cnv 5 490 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 490 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0` ×2
- `cnv 1 490 1 empty empty 3rd: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 490 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0` ×2
- `hsl 169 18 200 2000 0 0 empty empty empty -2 -10 0 12 #dfdfdf #000000 #000000 0 1`
- `hsl 169 18 1 20 0 0 empty empty empty -2 -10 0 12 #dfdfdf #000000 #000000 0 1`
- `sig~ 200`
- `\; pd compatibility 0.54`
- `\; pd compatibility 0.55`
- `clear`

