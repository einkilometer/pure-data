# writesf~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/writesf~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/writesf~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/writesf~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 82 |
| Verbindungen | 26 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 4 |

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

## Objekte

- `print`
- `start` ×2
- `stop` ×2
- `del 1000`
- `writesf~ 2, f 15`
- `soundfiler`
- `osc~ 440` ×2
- `readsf~`
- `writesf~` ×2
- `noise~` ×2
- `cnv 1 620 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENT: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty n: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×3
- `\; pd dsp \$1`
- `set-dsp-tgl`
- `open ~/foo.wav`
- `open -bytes 3 ~/foo.wav`
- `open -bytes 4 ~/foo.wav`
- `savepanel` ×2
- `open \$1`
- `bng 19 250 50 0 empty empty empty 0 -10 0 12 #dfdfdf #000000 #000000`
- `del 1500`
- `open ~/MC.wav`
- `snake~ in 2`
- `*~ 0.1`
- `writesf~, f 9`

