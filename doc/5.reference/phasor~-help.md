# phasor~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/phasor~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/phasor~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/phasor~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 53 |
| Verbindungen | 9 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 3 |

## Beschreibung

see also:
updated for Pd version 0.33
- phase ramp generator
The right inlet resets the phase with values from 0 to 1 (where '1' is the same as '0' and '0.5' is half the cycle)., f 69
-1
0
1
the frequency
signal -
float -
phase cycle reset (from 0 to 1)., f 46
- phase ramp generator.
frequency value in Hz., f 46
signal - phase ramp (in the range of 0 to 1)., f 54
1) float - initial frequency value in Hz (default 0).
<= click
<-- graph the output, f 10
<-- specify frequency
<-- right inlet resets phase, f 15
<------- signal controlling
DSP on/off
The [phasor~] object outputs phase ramps whose values are from 0 to 1 and it repeats this cycle depending on the frequency input. It looks like a sawtooth signal but it's traditionally used for table lookup via [cos~] or [tabread4~]. The frequency input can be either a float or a signal. Positive frequency values generate upwards ramps and negative values generate downwards ramps., f 69
If used in conjunction with [cos~] you have an osicllator with access to the phase., f 22
This way you can implement phase modulation , check the help file of [cos~] for an example., f 26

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

floatatom [-100–100]
└─▶ phasor~ 21  (inlet 0: Frequenz)
    └─▶ tabwrite~ \$0-phasor  (inlet 0: Start-Bang)

msg „0“
└─▶ phasor~ 21  (inlet 1)

msg „0.5“
└─▶ phasor~ 21  (inlet 1)

sig~ 440
└─▶ phasor~ #15  (inlet 0: Frequenz)
    └─▶ cos~ #31  (inlet 0: Phasenindex)

loadbang
└─▶ metro 100  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ tabwrite~ \$0-phasor  (inlet 0: Start-Bang)

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)
```

## Objekte

- `5 -100 100 0 - - - 0`
- `phasor~` ×3
- `osc~`
- `cos~` ×2
- `tabread4~`
- `0`
- `metro 100`
- `0.5`
- `sig~ 440`
- `loadbang`
- `\; pd dsp \$1`
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENT: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 550 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `set-dsp-tgl`
- `phasor~ 21`
- `cnv 19 198 98 empty empty empty 20 12 0 12 #e0e0e0 #404040 0`
- `tabwrite~ \$0-phasor`

