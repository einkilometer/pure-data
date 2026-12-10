# midi-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/midi-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/midi-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/midi-help.pd.txt#L1>

_416 Objekte · 104 Verbindungen · Tiefe 2 · 10 Canvas-Ebene(n)_

## Beschreibung

pitch bend, f 5
velocity
channel
value
channel
channel aftertouch, f 10
polyphonic aftertouch, f 10
aftertouch value
value
(omni)
(channel 1)
(all controllers , omni)
value
touch
note
(controller 4)
value
channel
real-time messages
These three below are always omni , don't take arguments and output the port number on the right outlet:
controller #
controller #
note
note
velocity
note
system exclusive messages only , byte by byte, f 16
value
channel/port
(port 1)
channel/port
(controller 7 , channel 1/port 2), f 17
MIDI INPUTS: Inputs are omni by default , an optional argument sets the channel/port and removes the rightmost outlet (which outputs this information). For [ctlin] , a first optional argument sets controller number and suppresses its corresponding outlet , and a second argument sets the channel and also suppresses its corresponding outlet., f 70
(controller 7 , channel/port 1), f 15
Port number is encoded as the channel number. Channels 1 to 16 are for port 1 , channels 17 to 32 is the same as channels 1 to 16 for port 2 , channels 33 to 48 represents channels 1 to 16 in port 3 , and so on..., f 70
updated for Pd version 0.48-2
(controller 3 , channel 6/port 3), f 17
MIDI Input/Output objects
program change (channel 2), f 14
ch
ch
value
value
value
NONE
- MIDI note input
float - MIDI note pitch., f 27
float - MIDI note velocity.
float - MIDI channel (if no argument is given).
NONE
float - MIDI note pitch., f 27
float - MIDI note velocity.
- MIDI note output
float - MIDI channel.
1) float - sets MIDI channel and suppresses 3rd outlet (default OMNI)., f 70
1) float - sets MIDI channel/port (default 1).
==>
NONE
float - MIDI channel (if no argument is given).
NONE
- MIDI control input
float - control value., f 27
- MIDI control output
float - MIDI control number (if no argument is given).
float - control value., f 27
float - MIDI control number.
1) float - sets control number (default 0)., f 46
1) float - sets control number and suppresses 2nd outlet (default ALL)., f 71
2) float - sets MIDI channel and suppresses 3rd outlet (default OMNI)., f 70
float - MIDI channel.
2) float - sets MIDI channel/port (default 1).
==>
NONE
float - MIDI channel (if no argument is given).
NONE
float - control value., f 27
- MIDI pitch bend input.
1) float - sets MIDI channel and suppresses 2nd outlet (default OMNI)., f 70
float - pitch bend value., f 27
float - MIDI channel number.
- MIDI pitch bend output
1) float - sets MIDI channel/port (default 1).
==>
NONE
float - MIDI channel (if no argument is given).
NONE
1) float - sets MIDI channel and suppresses 2nd outlet (default OMNI)., f 71
float - MIDI channel number.
- MIDI program output
- MIDI program input.
1) float - sets MIDI channel/port (default 1).
float - program value (from 1 to 128).
float - program value (from 1 to 128).
==>
NONE
float - MIDI channel (if no argument is given).
NONE
1) float - sets MIDI channel and suppresses 2nd outlet (default OMNI)., f 70
float - MIDI channel number.
- MIDI channel aftertouch input.
float - channel aftertouch value.
- MIDI channel aftertouch output.
float - channel aftertouch value.
1) float - sets MIDI channel/port (default 1).
==>
NONE
float - MIDI channel (if no argument is given).
NONE
float - MIDI channel.
1) float - sets MIDI channel and suppresses 3rd outlet (default OMNI)., f 70
- MIDI polyphonic aftertouch input.
- MIDI polyphonic aftertouch output.
float - aftertouch value., f 27
float - MIDI note pitch.
float - aftertouch value., f 27
float - MIDI note pitch.
1) float - sets MIDI channel/port (default 1).
==>
NONE
NONE
none
float - port number.
float -
- raw , realtime and sysex input.
float - port number.
NONE
float - raw MIDI stream.
list - MIDI packets.
- raw MIDI output (including real time and sysex).
midiin: raw MIDI (except real-time messages) , midirealtimein: real-time messages , sysexin: system exclusive messages., f 61
==>
<= click
In order to use MIDI Input or output objects , be sure to set MIDI devices in:, f 26
Preferences --> MIDI
note on as a stream of raw MIDI., f 19
note off as a MIDI packet list, f 18
Raw MIDI output is provided by [midiout]. It deals with a stream of floats or MIDI packet lists. It doesn't take arguments and the 2nd inlet sets port number. You can use [midiout] to send raw real-time and sysex messages as well., f 70
*
**
***
*
**
***
** Known bug: [bendin] and [bendout] are inconsistent ([bendin] outputs values from 0 to 16383 and [bendout] takes values from -8192 to 8191) - this won't change., f 70
*** Program change values in [pgmin] and [pgmout] are indexed from 1 , which means that the possible values are from 1 to 128 (not 0 to 127)!, f 70
* Release velocity is not supported , [noteout] only sends Note On velocities and for [notein] a release velocity becomes 0 (commonly interpreted as a "note off"). True "note off" messages are still supported via [midiin] and [midiout]., f 70
raw MIDI byte by byte except real-time messages (sysex supported), f 28
<-- Open for MPE support
channel , controller # , value
When dealing with polyphonic synths in Pure Data , you'll probably use [clone]. An example for that is given in the help file of [poly]. Check it out., f 61
see also:
messages for "voice 1"
MIDI Polyphonic Expression (MPE) enables MIDI messages for independent voices and uses MIDI channel to distinguish them. Usually Channel 1 is used for global messages for all voices and the remaining channels (usually Channels 2–16) are used to transmit notes and expressive data., f 71
Pure Data does not have any special object to deal with MPE , but this subpatch shows a simple strategy to deal with it using regular MIDI objects. Below to the left we prepend the channel number to route Note On messages. We them route by MIDI channel (which corresponds to the voice number). Below to the left we route midi notes and to the right we make a list that starts with the MIDI channel , then controller number and value. You can furtherly route by controller number and 74 is commonly used in MPE., f 71
Note that if you have a controller in Port 2 , you should route from channel "18" instead , or from "34" if Port 3 , and so on..., f 35
Aftertouch and pitch bend are also common messages used in MPE. You can have up to 15 voices/channels in MPE , but in these examples we're only considering 4 channels/voices.
So instead of using [route] to access independent data for each voice , you can just send the list directly into [clone] , which routes the message to different cloned copies of an abstraction (use the flag "-s 2" to route from channel 2). You should then tag each MIDI message so they can be routed and managed inside the abstraction. The example below shows a template for that. The [route 1] object gets messages for "voice 1" and its output relates to the inlet of a [clone] object., f 61
see also:
note , velocity , channel
note
vel
ch
MIDI OUTPUTS: Port number is encoded as the channel number in the same way as the input objcets. By default you have channel 1 and you can also change it with arguments or the rightmost inlet. The [ctlout] object also takes a controller number argument/inlet. Inlets are not suppressed by arguments and change the parameters. A list input spreads values into the inlets as usual in Pd., f 73

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

midiin
├─▶ floatatom [0–127] #71  (inlet 0: Wert)
└─▶ floatatom [0–127] #73  (inlet 0: Wert)

sysexin
├─▶ floatatom [0–127] #74  (inlet 0: Wert)
└─▶ floatatom [0–127] #75  (inlet 0: Wert)

midirealtimein
├─▶ floatatom [0–127] #72  (inlet 0: Wert)
└─▶ floatatom [0–127] #76  (inlet 0: Wert)

touchin
├─▶ floatatom [0–127] #70  (inlet 0: Wert)
└─▶ floatatom [1–64] #92  (inlet 0: Wert)

polytouchin
├─▶ floatatom [0–127] #68  (inlet 0: Wert)
├─▶ floatatom [0–127] #67  (inlet 0: Wert)
└─▶ floatatom [1–64] #93  (inlet 0: Wert)

notein
├─▶ floatatom [0–127] #60  (inlet 0: Wert)
├─▶ floatatom [0–127] #63  (inlet 0: Wert)
└─▶ floatatom [1–64] #90  (inlet 0: Wert)

ctlin
├─▶ floatatom [0–127] #65  (inlet 0: Wert)
├─▶ floatatom [0–127] #66  (inlet 0: Wert)
└─▶ floatatom [1–64] #88  (inlet 0: Wert)

notein 1
├─▶ floatatom [0–127] #64  (inlet 0: Wert)
└─▶ floatatom [1–64] #89  (inlet 0: Wert)
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

