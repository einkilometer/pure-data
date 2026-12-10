# print~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/print~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/print~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/print~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 40 |
| Verbindungen | 9 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

bang prints one vector
see also:
NONE, f 5
bang - print one block on terminal window.
float - sets and prints number of blocks on terminal window.
1) symbol - symbol prefix (default: "print~").
- print out one or more "blocks".
signal(s) - input to print on terminal window.
<= click
The [print~] object takes a signal input and prints one or more blocks (or 'vectors') out when you send it a bang or a number. By default a block is 64 samples long., f 63
float sets number of successive vectors to print, f 20
optional symbol argument gives it a different prefix (default "print~")., f 38
- print out one or more "blocks"
DSP on/off
Updated for Pd version 0.56
Multichannel connections are supported , in which case we have blocks for each channel described as "channel 1" , "channel 2" and so on..., f 29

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

msg „2“
└─▶ floatatom  (inlet 0: Wert)
    └─▶ print~ phasor  (inlet 0: Signal)

phasor~ 1000
└─▶ print~ phasor  (inlet 0: Signal)

bng #12
└─▶ print~ phasor  (inlet 0: Signal)

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)

noise~
└─▶ snake~ in  (inlet 0: Signal)
    └─▶ print~ Multichannel-Connections  (inlet 0: Signal)

osc~ 1
└─▶ snake~ in  (inlet 1)

bng #26
└─▶ print~ Multichannel-Connections  (inlet 0: Signal)
```

## Objekte

- `2`
- `phasor~ 1000`
- `print~` ×2
- `print`
- `\; pd dsp \$1`
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENT: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 520 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `block~`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000`
- `print~ phasor`
- `4 0 0 0 - - - 0`
- `set-dsp-tgl`
- `snapshot~`
- `snake~ in`
- `noise~`
- `osc~ 1`
- `bng 19 250 50 0 empty empty empty 0 -10 0 12 #dfdfdf #000000 #000000`
- `print~ Multichannel-Connections`

