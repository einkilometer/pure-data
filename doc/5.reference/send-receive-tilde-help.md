# send-receive-tilde-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/send-receive-tilde-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/send-receive-tilde-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/send-receive-tilde-help.pd.txt#L1>

_109 Objekte · 32 Verbindungen · Tiefe 1 · 5 Canvas-Ebene(n)_

## Beschreibung

see also:
- abbreviation
You have to get the [send~] sorted before the [receive~] or else you'll potentially get a one block delay. Although this is inevitable for feedback loops , it should be mostly desired in other cases. You can use the strategy given in the example below to control this., f 61
NONE
1) symbol - send symbol name (default: empty symbol).
1) symbol - receive name symbol (default: empty symbol).
2) float - number of channels (default: 1)., f 52
- send signal(s) to one or more [receive~] objects.
- receive signal(s) from a [send~] object.
signal - signal(s) to send to matching [receive~] object(s).
channels <float> - set number of channels to send.
signal(s) - outputs signal(s) from a matching [send~] object., f 61
set <symbol> - set receive name (just 'set' unsets the object)., f 63
\$0 needs to be expanded from objects., f 23
see also:
<-- receive outputs the same number of channels, f 23
This example shows how to set number of channels as the 2nd argument to [send~] , so it can take a multichannel signal. You can also change the number of channels with the 'channels' message., f 52
set number of channels., f 12
<-- 2nd argument sets number of channels, f 21
<-- change values
<--
DSP on/off
Note: you can use "set" messages to switch a [receive~] between multichannel [send~] objects with different numbers of channels , but this can only be done while DSP is off. When DSP is on the [send~] channel counts stays fixed!, f 55
see multi channel example here -->
- one-to-many nonlocal signal(s) connection
Example for feedback loops -->
You can use [send~]/[receive~] for feedback loops. Feedback loops are also useful in delay lines as shown in some of the examples in the 'G' series of the audio examples. Feedback loops with delay lines are useful when you need to change the delay size , but sometimes you want a fixed delay time.
Note that feedback loops usually requites a single connection , in this case you can also use [throw~]/[catch~]. Hence , the decision to focus on [send~]/[receive~] instead is a bit arbitrary., f 62
For reference , below we have an implementation of [rpole~] real one pole filter (like ), f 60
filter coefficient
see also:
The delay time for [send~]/[receive~] is fixed at one block and you can use it as the desired fixed delay time. You can change the block size for a patch window with the [block~] object , the default block size is 64 but common examples are a single sample feedback loop (block size of 1 for things like filter design and more) or FFT processing with block sizes that are much larger (like 1024 or 2048).
click =>
How to prevent delays -->
DSP on/off
[send~]/[receive~] must have matching block sizes., f 62
updated for Pd version 0.55-0
unset
A [send~] object copies its input to a local buffer which all [receive~] objects of the same name read from. They may be in different windows or even different patches. Any number of [receive~] may be associated with one [send~] , but it is an error to have two [send~] objects of the same name. A [receive~] takes "set" messages with address names to switch between different [send~] objects (just 'set' unsets the object). Multi channel connections is supported., f 73

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

loadbang
└─▶ metro 200  (inlet 0: Start/Stopp (ungleich 0 startet))
    ├─▶ snapshot~ #2  (inlet 0: Signal)
    │   └─▶ floatatom #0  (inlet 0: Wert)
    └─▶ snapshot~ #14  (inlet 0: Signal)
        └─▶ floatatom #13  (inlet 0: Wert)

floatatom #12
└─▶ sig~ 50  (inlet 0: Zahl)
    └─▶ send~ \$0-signal  (inlet 0: Signal)

msg „set signal“
└─▶ receive~ \$0-signal  (inlet 0)
    └─▶ snapshot~ #2  (inlet 0: Signal)

bng
└─▶ f \$0  (inlet 0: setzen und ausgeben (heiß))
    └─▶ msg „set \$1-signal“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ receive~ \$0-signal  (inlet 0)

floatatom #23
└─▶ sig~ 25  (inlet 0: Zahl)
    └─▶ send~ signal  (inlet 0: Signal)

r~ signal
└─▶ snapshot~ #14  (inlet 0: Signal)

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)

msg „set“
└─▶ receive~ \$0-signal  (inlet 0)
```

