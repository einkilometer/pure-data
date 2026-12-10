# acoustics-tilde-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/acoustics-tilde-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/acoustics-tilde-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/acoustics-tilde-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 105 |
| Verbindungen | 40 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 3 |

## Beschreibung

DSP on/off
see also:
- acoustic conversions for audio signals, f 22
(etc.) - acoustic conversions for control data
NONE, f 50
- MIDI pitch to Frequency in hertz.
- Frequency in hertz to MIDI pitch.
- dB to linear "RMS".
- linear "RMS" to dB.
- dB to power unit (square of "RMS").
- power unit (square of "RMS") to dB.
Acoustic conversions for audio signals, f 41
signal(s) - incoming value(s) to be converted., f 52
signal(s) - the converted value(s)., f 52
click =>
Boundary conditions are handled "reasonably". 100 db is assigned an RMS of 1 , and [dbtorms~] and [dbtopow~] output true zero for 0 dB and less. See the help file for acoustic conversions of control data for more details on the conversions and boundary conditions., f 68
These objects convert MIDI pitch to frequency and back , and dB to and from RMS and power. The input and output are audio signals (and the conversion works sample by sample.) Since they call library math functions , they may be much more expensive than other workaday tilde objects such as [*~] and [osc~] , depending on your hardware and math library., f 89
MIDI
Hertz
MIDI
Hertz
dB
linear "RMS"
linear "RMS"
dB
dB
dB
Power unit
Power unit
DSP on/off
All of these objects work with multichannel signals , where the operation is performed in all existing channels., f 33
mutichannel signal support ----------->, f 20
updated for Pd version 0.54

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

loadbang
└─▶ metro 100  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ s \$0-metro  (inlet 0: Nachricht)

floatatom #4
└─▶ sig~ #8  (inlet 0: Zahl)
    └─▶ ftom~ #5  (inlet 0: Signal)
        └─▶ snapshot~ #3  (inlet 0: Signal)
            └─▶ floatatom #22  (inlet 0: Wert)

floatatom #28
└─▶ sig~ #9  (inlet 0: Zahl)
    └─▶ mtof~ #1  (inlet 0: MIDI-Note (Signal))
        └─▶ snapshot~ #2  (inlet 0: Signal)
            └─▶ floatatom #21  (inlet 0: Wert)

floatatom #29
└─▶ sig~ #10  (inlet 0: Zahl)
    └─▶ dbtorms~ #7  (inlet 0: Signal (dB))
        └─▶ snapshot~ #6  (inlet 0: Signal)
            └─▶ floatatom #23  (inlet 0: Wert)

floatatom #30
└─▶ sig~ #15  (inlet 0: Zahl)
    └─▶ rmstodb~ #18  (inlet 0: Signal)
        └─▶ snapshot~ #12  (inlet 0: Signal)
            └─▶ floatatom #25  (inlet 0: Wert)

floatatom #31
└─▶ sig~ #16  (inlet 0: Zahl)
    └─▶ dbtopow~ #19  (inlet 0: Signal (dB))
        └─▶ snapshot~ #11  (inlet 0: Signal)
            └─▶ floatatom #24  (inlet 0: Wert)

floatatom #32
└─▶ sig~ #17  (inlet 0: Zahl)
    └─▶ powtodb~ #20  (inlet 0: Signal)
        └─▶ snapshot~ #13  (inlet 0: Signal)
            └─▶ floatatom #14  (inlet 0: Wert)

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)

r \$0-metro #68
└─▶ snapshot~ #2  (inlet 0: Signal)

r \$0-metro #69
└─▶ snapshot~ #13  (inlet 0: Signal)

r \$0-metro #70
└─▶ snapshot~ #11  (inlet 0: Signal)

r \$0-metro #71
└─▶ snapshot~ #12  (inlet 0: Signal)

r \$0-metro #72
└─▶ snapshot~ #6  (inlet 0: Signal)

r \$0-metro #73
└─▶ snapshot~ #3  (inlet 0: Signal)
```

## Objekte

- `loadbang`
- `mtof~` ×4
- `snapshot~` ×7
- `6 0 0 0 - - - 0` ×6
- `ftom~` ×3
- `dbtorms~` ×3
- `sig~` ×6
- `9 0 0 0 - - - 0` ×6
- `rmstodb~` ×3
- `dbtopow~` ×3
- `powtodb~` ×3
- `metro 100`
- `\; pd dsp \$1` ×2
- `mtof`
- `expr~`
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 670 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `set-dsp-tgl` ×2
- `5 0 0 0 - - - 0` ×2
- `r \$0-metro` ×7
- `14 0 0 0 - - - 0`
- `sig~ 60 69`
- `s \$0-metro`

