# bp~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/bp~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/bp~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/bp~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 49 |
| Verbindungen | 7 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

The left inlet is the incoming audio signal , the middle control input sets center frequency and the right input sets "Q"., f 63
Listen to how the white noise input is filtered. The higher the Q , the more attenuation we have for frequencies besides the center frequency , so the less wide the frequency band is., f 38
see also:
updated for Pd version 0.46
- 2-pole band-pass filter
signal - input signal to be filtered., f 56
clear - clear filter's memory., f 55
signal - the filtered signal output., f 49
float - center frequency in Hz., f 49
float - Q (controls bandwidth)., f 49
1) float - initial center frequency in Hz (default 0).
2) float - initial Q (default 0).
<= click
- 2-pole band-pass filter
<-- reinitialize internal state
<-- Q (controls bandwidth)
NOTE: the maximum center frequency is sample rate divided by 6.28 , or about 12kHz at the "usual" rates - for a more general and stable (but slightly more CPU-expensive) filter , try [vcf~].
<-- center frequency in hertz
<-- arguments: frequency and Q
[bp~] passes a sinusoid at the center frequency at unit gain (approximately). Other frequencies are attenuated., f 63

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

msg „clear“
└─▶ bp~ 500 10  (inlet 0: Signal)
    └─▶ output~  (inlet 0: Signal)

noise~
└─▶ bp~ 500 10  (inlet 0: Signal)

hsl #29
└─▶ floatatom  (inlet 0: Wert)
    └─▶ bp~ 500 10  (inlet 1: Mittenfrequenz)

hsl #30
└─▶ floatatom [1–50]  (inlet 0: Wert)
    └─▶ bp~ 500 10  (inlet 2: Q)
```

## Objekte

- `7 0 0 0 - - - 0`
- `clear`
- `5 1 50 0 - - - 0`
- `output~`
- `noise~`
- `declare -stdpath ./`
- `bp~ 500 10`
- `bp~` ×2
- `vcf~`
- `bob~`
- `lop~`
- `hip~`
- `cnv 1 470 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 550 1 empty empty 3rd: 8 12 0 13 #7c7c7c #000000 0`
- `biquad~`
- `slop~, f 7`
- `cpole~, f 7`
- `fexpr~`
- `hsl 169 18 200 2000 0 0 empty empty empty -2 -10 0 12 #dfdfdf #000000 #000000 0 1`
- `hsl 169 18 1 20 0 0 empty empty empty -2 -10 0 12 #dfdfdf #000000 #000000 0 1`

