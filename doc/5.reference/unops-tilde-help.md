# unops-tilde-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/unops-tilde-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/unops-tilde-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/unops-tilde-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 111 |
| Verbindungen | 41 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 4 |

## Beschreibung

see also:
- calculate absolute value function., f 66
- calculate exponential function (raise to the power of 'e')., f 66
- calculate square root function., f 66
- calculate remainder of "modulo 1" (wrap input between 0 and 1)., f 66
NONE, f 5
signal(s) - signal with one or more channels input.
signal(s) - absolute value of input signal(s).
Audio rate unary (one-input) operators:
<= click
DSP on/off
[wrap~] wraps the input between 0 and 1 by giving the difference between the input and the largest integer not exceeding it (for positive numbers this is the fractional part)., f 88
[exp~] raises the Euler number 'e' (about 2.718) to the power of the input signal., f 34
COMPATIBILITY NOTE: in Pd versions before 0.48 , [wrap~] with an input of 0 did output 1 (but now correctly outputs 0). To get the old behavior , set "compatibility" to 0.47 or below in Pd's command line or via the message:, f 43
DSP on/off
Also , in Pd versions before 0.55 , [sqrt~] and [rsqrt~] were using a less accurate and slower algorithm. Set "compatibility" to 0.54 or below to get the old and bad behaviour back., f 41
DSP on/off
All of these objects work with multichannel signals , where the operation is performed in all existing channels., f 32
mutichannel signal support ----------->, f 20
<-- shift-drag here to get non-integers to try, f 23
- signal unary operators
(etc.) - binary signal operators
(etc.) - control rate versions
updated for Pd version 0.55
compatibility notes (open):, f 13
(deprecated)
The [abs~] object passes nonnegative values unchanged , but replaces negative ones with their (positive) inverses. The [sqrt~] and [rsqrt~] output , respectively , the square root and inverse square root - the same as 1/sqrt(input). By the way , there used to be cheap versions accurate to 8 bits ([q8_sqrt~] and [q8_rsqrt~]) that have been "deleted" and are now the same as [sqrt~] and [rsqrt~]:, f 87
see also:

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

floatatom #9
└─▶ sig~ -10  (inlet 0: Zahl)
    └─▶ abs~ #11  (inlet 0: Signal)
        └─▶ snapshot~ #8  (inlet 0: Signal)
            └─▶ floatatom #10  (inlet 0: Wert)

floatatom #13
└─▶ sig~ 4  (inlet 0: Zahl)
    └─▶ sqrt~ #15  (inlet 0: Signal)
        └─▶ snapshot~ #16  (inlet 0: Signal)
            └─▶ floatatom #14  (inlet 0: Wert)

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)

loadbang
└─▶ metro 100  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ s bang  (inlet 0: Nachricht)

r bang #25
└─▶ snapshot~ #8  (inlet 0: Signal)

floatatom #28
└─▶ sig~ 0.25  (inlet 0: Zahl)
    └─▶ rsqrt~ #31  (inlet 0: Signal)
        └─▶ snapshot~ #30  (inlet 0: Signal)
            └─▶ floatatom #29  (inlet 0: Wert)

floatatom #33
└─▶ sig~  (inlet 0: Zahl)
    └─▶ wrap~ #37  (inlet 0: Signal)
        └─▶ snapshot~ #35  (inlet 0: Signal)
            └─▶ floatatom #34  (inlet 0: Wert)

r bang #39
└─▶ snapshot~ #35  (inlet 0: Signal)

floatatom #41
└─▶ sig~ 1  (inlet 0: Zahl)
    └─▶ exp~ #43  (inlet 0: Signal)
        └─▶ snapshot~ #40  (inlet 0: Signal)
            └─▶ floatatom #42  (inlet 0: Wert)

r bang #46
└─▶ snapshot~ #40  (inlet 0: Signal)

r bang #47
├─▶ snapshot~ #30  (inlet 0: Signal)
└─▶ snapshot~ #16  (inlet 0: Signal)
```

## Objekte

- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `abs~` ×4
- `exp~` ×3
- `sqrt~` ×4
- `wrap~` ×4
- `cnv 1 675 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `snapshot~` ×7
- `5 0 0 0 - - - 0` ×6
- `7 0 0 0 - - - 0` ×3
- `sig~ -10`
- `9 0 0 0 - - - 0` ×2
- `q8_sqrt~`
- `sig~ 4`
- `\; pd dsp \$1` ×3
- `set-dsp-tgl` ×3
- `metro 100`
- `loadbang` ×2
- `s bang`
- `r bang` ×5
- `rsqrt~` ×3
- `q8_rsqrt~`
- `sig~ 0.25`
- `sig~`
- `6 0 0 0 - - - 0`
- `8 0 0 0 - - - 0`
- `sig~ 1`
- `\; pd compatibility 0.47`
- `metro 250`
- `sig~ 0`
- `\; pd compatibility 0.48`
- `\; pd compatibility 0.54`
- `\; pd compatibility 0.55`
- `12 0 0 0 - - - 0`
- `sig~ -2 -5`
- `abs`
- `+~`
- `expr~`
- `cos~`
- `clip~`
- `expr~ fmod($v1 \, $v2)`

