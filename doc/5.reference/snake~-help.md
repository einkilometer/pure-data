# snake~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/snake~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/snake~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/snake~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 206 |
| Verbindungen | 75 |
| Verschachtelungstiefe | 2 |
| Canvas-Ebenen | 10 |

## Beschreibung

see also:
symbol -
For specific references , go to parent patch and open the subpatches detailing each function., f 48
- manage and manipulate multichannel signals
sets the function of [snake~] , possible values: in , out , sum , pick , split. The default value is "in"., f 51
<= click
updated for Pd version 0.57
<= click
('n' inlets depending on creation argument)
1) number of channels (default: 2).
float/signal - mono or multichannel signals to merge into one multichannel signal.
1) float - number of input signals (default: 2).
- split multichannel signal into mono signals.
- combine signals into multichannel signal.
('n' outlets depending on creation argument)
signal - the multichannel result.
signal - a multichannel signal to break into mono tracks.
signals - mono outputs from multichannel input.
DSP on/off
- combine or split multichannel signals, f 21
<= enter 2 numbers here
The [snake~] object can be invoked as [snake~ in] to create a multichannel signal from a set of single or multichannel inputs , or [snake~ out] to extract single channels from a multi-channel signal. Typing just [snake~] defaults to [snake~ in]. In either case , a numeric argument sets the number of channels (defaults to 2)., f 68
The first argument sets its function:
click for details:
<= click
- sum multichannel signal into mono channel.
signals - multichannel signal to sum into mono signal.
none
signal - the summed mono output.
DSP on/off
[snake~ sum] combines all channels of a multichannel signal into one mono signal output., f 69
- sum multichannel signal into mono channel
<= click
signal - multichannel signal of combined channels.
signal - multichannel signal to pick channels from., f 53
list - update channels to be picked (updates DSP)., f 51
- pick specific channels
channels <list> - update channels to be picked (updates DSP)., f 62
list - channels to be picked (default: empty list).
DSP on/off
- pick specific channels
empty list (original input)
empty list (original input), f 10
[snake~ pick] combines specific channels of a multichannel signal into a new multichannel signal. A list of channels is given as arguments , via the "channels" message or the right input. If no list of channels is given , it forwards the original input. Changing the channel list updates the DSP graph., f 75
<= click
- split multichannel signal into 2 output signals
float - sets new 'n' split point (updates DSP).
float - initialize split point (default: 0).
index <float> - sets new 'n' split point (updates DSP).
signals - the first 'n' channels of the input.
signals - the remaining channels.
signals - multichannel signal.
DSP on/off
- split signal at channel index
[snake~ split] splits a multichannel into 2 output signals (mono or multichannel). The left outlets contains the first 'n' channels of the input. If 'n' is 0 (default) , the left output is a mono signal of zeroes. Similarly , if 'n' equals the amount of input channels , the right outlet will be a mono signal of zeroes. The index is set via the argument , the 'index' message or a float into the right inlet. An index change updates the DSP graph., f 86
- pick specific channels
- split signal at channel index
- combine signals into snake
- split snake into mono signals
- sum channels into mono signal
- manage multichannel signals (defaults to [snake~ in]), f 29
Sound engineers call multichannel audio cables "snakes". The [snake~] object provides several options to create and manipulate multi-channel signals (see details below)., f 58
For counting number of channels , see:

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
(keine Quellen mit ausgehenden Kanten gefunden)
```

## Objekte

- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0` ×7
- `cnv 2 550 2 empty empty ARGUMENT: 8 12 0 13 #202020 #000000 0` ×3
- `snake~` ×2
- `send~`
- `inlet~`
- `clone`
- `throw~`
- `cnv 1 575 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×3
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0` ×4
- `cnv 2 550 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0` ×2
- `snake~ in` ×3
- `snake~ out` ×3
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0` ×3
- `cnv 1 550 1 empty empty 'n': 8 12 0 13 #9f9f9f #000000 0` ×2
- `5 0 0 0 - - - 0` ×15
- `snapshot~` ×12
- `\; pd dsp \$1` ×4
- `set-dsp-tgl` ×4
- `sig~ 1`
- `sig~ 2`
- `sig~ 3 4`
- `snake~ in 3, f 16`
- `12 0 0 0 - - - 0`
- `snake~ out 4, f 16`
- `metro 200` ×4
- `loadbang` ×4
- `snake~ pick` ×4
- `snake~ sum` ×4
- `cnv 1 550 1 empty empty args: 8 12 0 13 #7c7c7c #000000 0` ×3
- `cnv 1 625 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×3
- `sig~ 1 2`
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0` ×3
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0` ×3
- `10 0 0 0 - - - 0` ×8
- `snake~ pick 1 0`
- `snake~ pick 2 0 1`
- `sig~ 1 2 3, f 21` ×2
- `2 1 0`
- `bng 19 250 50 0 empty empty empty 0 -10 0 12 #dfdfdf #000000 #000000`
- `channels 2`
- `channels 1 0`
- `channels`
- `snake~ split` ×4
- `snake~ split 2`
- `5 0 3 0 - - - 0` ×3
- `index \$1`
- `siginfo~`

