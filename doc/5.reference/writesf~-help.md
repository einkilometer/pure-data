# writesf~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/writesf~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/writesf~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/writesf~-help.pd.txt#L1>

_82 Objekte · 26 Verbindungen · Tiefe 1 · 4 Canvas-Ebene(n)_

## Beschreibung

start streaming audio
stop streaming audio
see also:
-rate <sample rate>
The "open" message may take flag-style arguments as follows:
create a 24-bit integer soundfile
create a 32-bit floating point soundfile, f 24
-big , -little (sample endianness), f 42
<= click
open <list> -
print - prints information on Pd's terminal window., f 64
takes a filename and optional flags: -wave , -aiff , -caf , -next , - big , -little , -bytes <float> , -rate <float>
start -
start streaming audio., f 56
stop -
stop streaming audio, f 56
'n' number of inlets specified by argument.
NONE
- record audio signals to a soundfile
signal(s) - signal(s) to write to a file., f 65
signal(s) - signal(s) to write to a file., f 65
1) float - sets number of inputs (default 1 , max 64).
-wave , -aiff , -caf , -next (file extension)
[writesf~] creates a subthread whose task is to write audio streams to disk. You need not provide any disk access time between "open" and "start" , but between "stop" and the next "open" you must give the object time to flush all the output to disk., f 85
- record audio signals to a soundfile
DSP on/off
The soundfile is uncompressed 2- or 3-byte integer ("pcm") or 4- or 8-byte floating point. The soundfile format is determined by the file extension (ie. "foo.wav" , "foo.aiff" , "foo.caf" , "foo.snd")., f 74
The precision of the 8-byte samples is based on the precision of the Pure Data build. If Pd is single precision (using 32-bit float internally) , the written samples will be cast from 4-byte float to 8-byte double when writing to a file with -bytes 8 argument. In this case it's better to write with 4-byte float samples for a smaller file with the same precision., f 63
If Pd is double-precision , writing 8-byte float samples will be full precision as Pd uses 64-bit float internally., f 63
Writing 8-byte (ie. 64-bit) floating point samples are supported for the wave , aiff/aifc , and caf file types.
-bytes <2 , 3 , 4 , or 8> (number of bytes resolution)
(affects the soundfile header but the file is NOT resampled), f 30
updated for Pd version 0.55-0
create a new 16-bit integer soundfile in the home directory.
HINT: You can use [savepanel] to set a file name to record to., f 63
choose where to save
mutichannel signal support ------>, f 20
Multichannel inputs just work! It inserts the number of channels it contains into the output file. Multiple inputs can take one or more channels and the total number of output channels is the sum of all of them., f 45
The creation argument is the number of inputs (default 1 , maximum 64)., f 35

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „print“
└─▶ writesf~ 2, f 15  (inlet 0: Signal (links))

osc~ 440
└─▶ writesf~ 2, f 15  (inlet 0: Signal (links))

noise~
└─▶ writesf~ 2, f 15  (inlet 1: Signal (rechts))

bng #23
├─▶ msg „start“  (inlet 0: Bang löst Ausgabe aus)
│   └─▶ writesf~ 2, f 15  (inlet 0: Signal (links))
└─▶ del 1000  (inlet 0: Wert)
    └─▶ msg „stop“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ writesf~ 2, f 15  (inlet 0: Signal (links))

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)

msg „open ~/foo.wav“
└─▶ writesf~ 2, f 15  (inlet 0: Signal (links))

msg „open -bytes 3 ~/foo.wav“
└─▶ writesf~ 2, f 15  (inlet 0: Signal (links))

msg „open -bytes 4 ~/foo.wav“
└─▶ writesf~ 2, f 15  (inlet 0: Signal (links))

bng #42
└─▶ savepanel #40  (inlet 0: Bang)
    └─▶ msg „open \$1“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ writesf~ 2, f 15  (inlet 0: Signal (links))
```

