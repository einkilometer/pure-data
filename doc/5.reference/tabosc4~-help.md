# tabosc4~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabosc4~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabosc4~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabosc4~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 80 |
| Verbindungen | 23 |
| Verschachtelungstiefe | 2 |
| Canvas-Ebenen | 5 |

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

## Objekte

- `5 0 0 0 - - - 0`
- `sig~ 100`
- `tabosc4~` ×3
- `loadbang` ×3
- `output~` ×2
- `osc~`
- `0`
- `0.5`
- `phasor~`
- `tabread4~`
- `\; wave1 sinesum 512 1 1 1 1 \, normalize \; wave2 cosinesum 512 0 1`
- `tabosc4~ wave1`
- `set wave1`
- `set wave2`
- `declare -stdpath ./`
- `array define \$0-x`
- `f \$0`
- `\; \$1-x sinesum 512 1 1 1 1 \, normalize`
- `set \$1`
- `symbol \$0-x`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000`
- `sig~ 440`
- `array define wave1`
- `array define wave2`
- `array`
- `tabwrite~`
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENT: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 650 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `inlet`
- `pdcontrol`
- `dir`
- `pack s s`
- `\; pd open \$1 \$2`
- `makefilename %s/../2.control.examples`
- `15.array.pd`
- `16.more.arrays.pd`
- `soundfiler`

