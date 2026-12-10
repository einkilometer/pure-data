# acoustics-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/acoustics-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/acoustics-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/acoustics-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 68 |
| Verbindungen | 12 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

- acoustic conversions
see also:
(etc.) - acoustic conversions for audio signals
NONE, f 52
float - incoming value to be converted., f 52
- MIDI pitch to Frequency in hertz.
- Frequency in hertz to MIDI pitch.
- dB to linear "RMS".
- dB to power unit (square of "RMS").
Acoustic conversions for control data:
float - the converted value., f 52
- Linear "RMS" to dB.
- Power unit (square of "RMS") to dB.
click =>
The [mtof] object converts a MIDI pitch value to a frequency in Hertz (so that "69" converts to "440"). Microtonal pitches are possible , where "69.5" is a quarter tone higher than 69 (or 50 cents higher , so 0.01 = 1 cent)., f 76
The [ftom] object does the reverse. A frequency of zero Hertz is given a MIDI value of -1500 (strictly speaking , it's negative infinity.), f 76
A dBFS scale is possible if you simply add 100 to the dB input value or subtract 100 from the dB output value (in this case , minus infinity dB is clipped to -100 dBFS)., f 76
Finally , [dbtopow] and [powtodb] convert decibels to and from power units , equal to the square of the "RMS" amplitude., f 76
MIDI
Hertz
MIDI
dB
linear
"RMS"
dB
dB
dB
Power
unit
The [rmstodb] object does the opposite conversion , where 1e-05 "RMS" amplitude corresponds to 0 dB. Values below 1e-05 down to 0 would output negative values (where 0 corresponds to minus infinity dB) , but these are clipped to 0 dB instead. Note that "RMS" is misleading because the linear amplitude value maey refer to "peak" amplitude as well. Also , RMS can be equally be measured in dB., f 76
The [dbtorms] object converts from dB to linear ("RMS") amplitude. Decibels in Pd are basically dBFS with an offset of 100! Hence , the typical range is arbitrarily set from 0 to 100 dB (where 100 dB corresponds to an "RMS" of 1). Zero dB , which should correspond to 1e-05 in linear "RMS" , is rounded down to zero instead. Values below 0 are also rounded down to to 0 (which would correspond to an input of minus infinity)., f 76
updated for Pd version 0.4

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

floatatom [-10–140] #9
└─▶ mtof #1  (inlet 0: MIDI-Note)
    └─▶ floatatom #2  (inlet 0: Wert)
        └─▶ ftom #0  (inlet 0: Frequenz)
            └─▶ floatatom #11  (inlet 0: Wert)

floatatom [-10–140] #10
└─▶ dbtopow #5  (inlet 0: dB)
    └─▶ floatatom #8  (inlet 0: Wert)
        └─▶ powtodb #6  (inlet 0: Leistung)
            └─▶ floatatom #13  (inlet 0: Wert)

floatatom [-10–140] #43
└─▶ dbtorms #3  (inlet 0: dB)
    └─▶ floatatom #7  (inlet 0: Wert)
        └─▶ rmstodb #4  (inlet 0: Amplitude)
            └─▶ floatatom #12  (inlet 0: Wert)
```

## Objekte

- `ftom` ×3
- `mtof` ×3
- `9 0 0 0 - - - 0` ×3
- `dbtorms` ×3
- `rmstodb` ×3
- `dbtopow` ×3
- `powtodb` ×3
- `6 -10 140 0 - - - 0` ×3
- `6 0 0 0 - - - 0` ×3
- `mtof~`
- `expr`
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 560 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2

