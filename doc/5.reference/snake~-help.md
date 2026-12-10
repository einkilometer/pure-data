# snake~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/snake~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/snake~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/snake~-help.pd.txt#L1>

_206 Objekte · 75 Verbindungen · Tiefe 2 · 10 Canvas-Ebene(n)_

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

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text
(keine Quellen mit ausgehenden Kanten gefunden)
```

