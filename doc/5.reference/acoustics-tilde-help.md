# acoustics-tilde-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/acoustics-tilde-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/acoustics-tilde-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/acoustics-tilde-help.pd.txt#L1>

_105 Objekte · 40 Verbindungen · Tiefe 1 · 3 Canvas-Ebene(n)_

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
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

