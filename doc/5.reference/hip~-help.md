# hip~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/hip~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/hip~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/hip~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 43 |
| Verbindungen | 5 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

updated for Pd version 0.44
Creation argument initializes cutoff frequency.
COMPATIBILITY NOTE: in Pd versions before 0.44 , the high-frequency output gain was incorrectly greater than one (usually only slightly so , but noticeably if the cutoff frequency was more than 1/4 the Nyquist frequency). This problem was fixed INCORRECTLY in pd 0.44-0 though 0.44-2 , and is now hopefully fixed since Pd 0.44-3. To get the old (0.43 and earlier) behavior , set "compatibility" to 0.43 in Pd's command line or by a message:, f 67
see also:
- unfriendly filters
signal - audio signal to be filtered.
clear - clear filter's memory., f 36
signal - filtered signal.
1) float - rolloff frequency in Hz (default 0).
float - cutoff frequency., f 36
- 1-pole/1-zero high pass filter.
<= click
<-- reinitialize internal state
<-- set cutoff frequency
[hip~] is a one-pole/one-zero high pass filter with a specified cutoff frequency. The left inlet is the incoming audio signal to filter. The right inlet sets cutoff frequency (at control rate only)., f 72
- 1-pole/1-zero high pass filter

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
└─▶ hip~ 2000  (inlet 0: Signal)
    └─▶ output~  (inlet 0: Signal)

noise~
└─▶ hip~ 2000  (inlet 0: Signal)

hsl
└─▶ floatatom  (inlet 0: Wert)
    └─▶ hip~ 2000  (inlet 1: Grenzfrequenz)
```

## Objekte

- `8 0 0 0 - - - 0`
- `clear`
- `hip~` ×2
- `\; pd compatibility 0.43`
- `lop~`
- `bp~`
- `bob~`
- `vcf~`
- `noise~`
- `output~`
- `hip~ 2000`
- `declare -stdpath ./`
- `biquad~`
- `slop~, f 7`
- `cpole~, f 7`
- `fexpr~`
- `cnv 1 560 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 450 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 450 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 450 2 empty empty ARGUMENT: 8 12 0 13 #202020 #000000 0`
- `cnv 5 450 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 450 1 empty empty 1st: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 1 450 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0`
- `hsl 169 18 50 5000 0 0 empty empty empty -2 -10 0 12 #dfdfdf #000000 #000000 0 1`

