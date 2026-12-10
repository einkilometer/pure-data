# tabosc4~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabosc4~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabosc4~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabosc4~-help.pd.txt#L1>

_80 Objekte · 23 Verbindungen · Tiefe 2 · 5 Canvas-Ebene(n)_

## Beschreibung

message to switch tables
see also:
<= resets phase
For good results use 512 points for up to about 15 partials , or 32*npartials (rounded up to a power of 2) for more than 15 partials. Don't send new "sinesum" messages to tables while you're running - instead , use "set" messages to switch between tables., f 77
The frequency input can be either a float or a signal. The right inlet resets the phase with values from 0 to 1 (where '1' is the same as '0' and '0.5' is half the cycle)., f 77
creation argument initializes the table name
frequency (Hz.)
<= array with local name, f 13
You can also load '\$0' in a float object and send it to a message that works like a send to send messages to an array., f 40
click to set name
You can use "\$0" in an array name and if you need to set the array name you can load it in a symbol object , since "\$0" doesn't work in messages., f 70
'\$0' - the patch ID number used to force locality in Pd - is widely used in send/receive names as well as array names. This is especially useful in abstractions so each copy has local names instead of global., f 70
open subpatch to see how to deal with '\$0', f 21
signal -
float -
phase cycle reset (from 0 to 1)., f 46
frequency value in Hz., f 46
set <symbol> -
signal - wavetable oscillator output., f 54
set table name with the waveform., f 46
1) symbol - initializes the table name (default none)., f 55
- 4-point interpolating wavetable oscillator.
<= click
updated for Pd version 0.33
<-- click to open examples.
See also and the "array" examples from the section 2 of Pd's tutorial:, f 39
- 4-point interpolating wavetable oscillator
[tabosc4~] is a traditional computer music style wavetable lookup oscillator using 4-point polynomial interpolation. The table should have a power of two points plus three "guard points" , one at the beginning and two at the end , which should be wraparound copies of the last point and the first two points , respectively. The "sinesum" and "cosinesum" methods for arrays do this automatically for you if you just want to specify partial strengths., f 77

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

floatatom
└─▶ sig~ 100  (inlet 0: Zahl)
    └─▶ tabosc4~ wave1  (inlet 0: Frequenz)
        └─▶ output~  (inlet 0: Signal)

loadbang
└─▶ msg „; wave1 sinesum 512 1 1 1 1 , normalize “  (inlet 0: Bang löst Ausgabe aus)

msg „0“
└─▶ tabosc4~ wave1  (inlet 1: Tabellenname)

msg „0.5“
└─▶ tabosc4~ wave1  (inlet 1: Tabellenname)

msg „set wave1“
└─▶ tabosc4~ wave1  (inlet 0: Frequenz)

msg „set wave2“
└─▶ tabosc4~ wave1  (inlet 0: Frequenz)
```

