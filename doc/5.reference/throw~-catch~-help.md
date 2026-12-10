# throw~-catch~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/throw~-catch~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/throw~-catch~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/throw~-catch~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 84 |
| Verbindungen | 27 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 4 |

## Beschreibung

see also:
DSP on/off
- summing signal bus and
non-local connection, f 22
You have to get the throw~ sorted before the catch~ or else you'll never get less than a block's delay. You can use the strategy given in the example below to control this.
NONE
1) symbol -
2) number -
number of channels (default: one).
channels <float> - set number of channels to output.
symbol - signal from matching [throw~] object(s).
- throw signal to a matching [catch~] object.
signal - signal to throw to a matching [catch~] object.
1) symbol - throw symbol name (default: empty symbol).
- catch signal from one or more [throw~] objects.
catch name symbol (default: empty symbol).
set <symbol> - set throw name (just 'set' unsets the object)., f 61
<= click
You can redirect [throw~] via a "set" message., f 16
<- \$0 needs to be expanded from objects., f 23
A [catch~] object may be directed to output multichannel signals via its second optional argument. A [throw~] object automatically uses as many channels as its input signal provides. If the matching [catch~] has fewer channels than that the extras are ignored. If the [throw~] object has fewer than the catch the extra output channels are left unchanged.
see also:
message to set number of channels, f 18
DSP on/off
updated for Pd version 0.55-0
unset
A pair of [throw~]/[catch~] objects must have matching block sizes , but they may be in different windows or even different patches., f 54
A [throw~] object copies its input to a local buffer which a [catch~] object of the same name reads from. Any number of [throw~] objects can add into one [catch~] object (but two [catch~] objects cannot share the same name). The [throw~] object takes "set" messages with address names to switch between different [catch~] objects (just 'set' unsets the object).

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
└─▶ metro 200  (inlet 0: Start/Stopp (ungleich 0 startet))
    ├─▶ snapshot~ #1  (inlet 0: Signal)
    │   └─▶ floatatom #0  (inlet 0: Wert)
    └─▶ snapshot~ #5  (inlet 0: Signal)
        └─▶ floatatom #8  (inlet 0: Wert)

floatatom #11
└─▶ sig~ 25  (inlet 0: Zahl)
    └─▶ throw~ bus1 #32  (inlet 0: Signal)

floatatom #12
└─▶ sig~ 50  (inlet 0: Zahl)
    └─▶ throw~ bus1 #30  (inlet 0: Signal)

bng
└─▶ f \$0  (inlet 0: setzen und ausgeben (heiß))
    └─▶ msg „set \$1-bus2“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ throw~ bus1 #32  (inlet 0: Signal)

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)

msg „set bus1“
└─▶ throw~ bus1 #32  (inlet 0: Signal)

catch~ \$0-bus2
└─▶ snapshot~ #5  (inlet 0: Signal)

catch~ bus1
└─▶ snapshot~ #1  (inlet 0: Signal)

msg „set“
└─▶ throw~ bus1 #32  (inlet 0: Signal)
```

## Objekte

- `5 0 0 0 - - - 0` ×6
- `snapshot~` ×3
- `throw~`
- `catch~`
- `metro 200` ×2
- `send~`
- `loadbang` ×2
- `f \$0`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000`
- `../3.audio.examples/G05.execution.order`
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0` ×2
- `cnv 2 550 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENT: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0` ×2
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `throw~ y`
- `catch~ y`
- `cnv 1 510 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `tabsend~`
- `snake~`
- `clone`
- `channels 1`
- `channels 2`
- `throw~ bus3`
- `catch~ bus3 2`
- `sig~ 1.1 2.2`
- `14 0 0 0 - - - 0`
- `\; pd dsp 1`
- `set-dsp-tgl` ×2
- `set \$1-bus2`
- `set bus1`
- `catch~ \$0-bus2`
- `throw~ bus1` ×2
- `catch~ bus1`
- `sig~ 25`
- `sig~ 50`
- `set`
- `\; pd dsp \$1`

