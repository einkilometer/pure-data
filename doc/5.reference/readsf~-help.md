# readsf~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/readsf~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/readsf~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/readsf~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 88 |
| Verbindungen | 25 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 3 |

## Beschreibung

see also:
<= click
open <list> -
float -
nonzero starts playback , zero stops., f 54
print - prints information on Pd's terminal window., f 62
signal -
channel output of a given file., f 46
bang - when finishing playing file., f 54
1) float - sets number of output channels (default 1 , max 64)., f 62
('n' number of outlets specified by argument)
start -
stop -
stop playback., f 54
- soundfile playback from disk.
start playback., f 54
2) float - per channel buffer size in bytes (default/min 262144)., f 65
(needed before start playback) sets a filename and optionally: samples onset , header size to skip , number of channels , bytes per sample , and endianness., f 54
signals -
a multichannel output if invoked with the -m flag.
channels <float> -
sets number of output channels iinvoked with the -m flag.
-m:
creates a multichannel signal with number of input channels given as the 1st argument., f 54
Arguments:, f 20
nonzero starts playback , zero stops it, f 24
start playback
stop playback
- soundfile playback from disk
"bang" when file reaches the end., f 16
- number of channels - per channel buffer size in bytes, f 20
The [readsf~] object streams a soundfile from the hard disk. That is , it doesn't fully load it into the memory , but into a small local buffer first. The "open" message starts filling this buffer but a playback only starts when you send a "1" or "start" message. A "0" or "stop" message stops it. You may get audio dropouts if you "start" right after the "open" message , so you should wait a few milliseconds between "open" and "start" to ensure that the buffer is filled in time. You can also increase the default buffer size as the 2nd argument , but it shouldn't really be necessary. The 1st argument initializes the number of channel outputs., f 94
open at half a second into the file and start right away. Since it's mono , we only have the left output., f 35
The 'wave' , 'aiff' , 'caf' , and 'next' formats are supported , although only uncompressed 2- or 3-byte integer ("pcm") and 4- or 8-byte floating point samples are accepted., f 94
print info on Pd window, f 12
NOTE: check also [soundfiler] , which allows you to load a file into memory by filling it into an array. This also gives you more playback possibilities with table reading objects., f 89
HINT: The 'open' message can take "~" to define the home directory. Also note you can use [openpanel] to find sound files., f 94
ALSO NOTE: As of Pd 0.55-1 , [readsf~]'s "open" method searches in the canvas environment , just like [soundfiler] and similar objects. This means you can now use paths added via [declare] (which wasn't possible before)., f 89
(By overriding the header here , we force this mono file to be played as a stereo twice as fast), f 41
The open message takes filename and optionally: onset in samples , header size to skip , channels number , bytes per sample and endianness.
mutichannel signal support ----->, f 20
A '-m' flag turns the output into a multichannel signal connection with the given number of channels., f 36
The channels message is able to change the number of channels in the connection dynamically, f 31
updated for Pd version 0.56

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „print“
└─▶ readsf~ 2 262144, f 55  (inlet 0: open/start (Nachricht))
    ├─▶ output~  (inlet 0: Signal)
    ├─▶ env~ #23  (inlet 0: Signal)
    │   └─▶ floatatom #1  (inlet 0: Wert)
    ├─▶ env~ #24  (inlet 0: Signal)
    │   └─▶ floatatom #12  (inlet 0: Wert)
    ├─▶ output~  (inlet 1: Verstärkung)
    └─▶ bng #8  (inlet 0: beliebige Nachricht → Bang)
        └─▶ print didit  (inlet 0: beliebige Nachricht)

tgl
└─▶ floatatom #15  (inlet 0: Wert)
    └─▶ readsf~ 2 262144, f 55  (inlet 0: open/start (Nachricht))
        ├─▶ output~  (inlet 0: Signal)  … bereits oben
        ├─▶ env~ #23  (inlet 0: Signal)  … bereits oben
        ├─▶ env~ #24  (inlet 0: Signal)  … bereits oben
        ├─▶ output~  (inlet 1: Verstärkung)  … bereits oben
        └─▶ bng #8  (inlet 0: beliebige Nachricht → Bang)  … bereits oben

msg „start“
└─▶ readsf~ 2 262144, f 55  (inlet 0: open/start (Nachricht))
    ├─▶ output~  (inlet 0: Signal)  … bereits oben
    ├─▶ env~ #23  (inlet 0: Signal)  … bereits oben
    ├─▶ env~ #24  (inlet 0: Signal)  … bereits oben
    ├─▶ output~  (inlet 1: Verstärkung)  … bereits oben
    └─▶ bng #8  (inlet 0: beliebige Nachricht → Bang)  … bereits oben

msg „stop“
└─▶ readsf~ 2 262144, f 55  (inlet 0: open/start (Nachricht))
    ├─▶ output~  (inlet 0: Signal)  … bereits oben
    ├─▶ env~ #23  (inlet 0: Signal)  … bereits oben
    ├─▶ env~ #24  (inlet 0: Signal)  … bereits oben
    ├─▶ output~  (inlet 1: Verstärkung)  … bereits oben
    └─▶ bng #8  (inlet 0: beliebige Nachricht → Bang)  … bereits oben

msg „open ../sound/bell.aiff 0 200 2 2 b“
└─▶ readsf~ 2 262144, f 55  (inlet 0: open/start (Nachricht))
    ├─▶ output~  (inlet 0: Signal)  … bereits oben
    ├─▶ env~ #23  (inlet 0: Signal)  … bereits oben
    ├─▶ env~ #24  (inlet 0: Signal)  … bereits oben
    ├─▶ output~  (inlet 1: Verstärkung)  … bereits oben
    └─▶ bng #8  (inlet 0: beliebige Nachricht → Bang)  … bereits oben

bng #39
└─▶ openpanel #37  (inlet 0: Bang)
    └─▶ msg „open \$1“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ readsf~ 2 262144, f 55  (inlet 0: open/start (Nachricht))
            ├─▶ output~  (inlet 0: Signal)  … bereits oben
            ├─▶ env~ #23  (inlet 0: Signal)  … bereits oben
            ├─▶ env~ #24  (inlet 0: Signal)  … bereits oben
            ├─▶ output~  (inlet 1: Verstärkung)  … bereits oben
            └─▶ bng #8  (inlet 0: beliebige Nachricht → Bang)  … bereits oben

msg „open ../sound/stereo.wav 24000“
└─▶ readsf~ 2 262144, f 55  (inlet 0: open/start (Nachricht))
    ├─▶ output~  (inlet 0: Signal)  … bereits oben
    ├─▶ env~ #23  (inlet 0: Signal)  … bereits oben
    ├─▶ env~ #24  (inlet 0: Signal)  … bereits oben
    ├─▶ output~  (inlet 1: Verstärkung)  … bereits oben
    └─▶ bng #8  (inlet 0: beliebige Nachricht → Bang)  … bereits oben
```

## Objekte

- `print didit`
- `6 0 0 0 - - - 0` ×2
- `print`
- `soundfiler`
- `readsf~` ×2
- `output~` ×2
- `writesf~`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000`
- `cnv 1 695 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 590 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 590 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 2 590 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 590 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 590 1 empty empty rightmost: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 590 1 empty empty n: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 590 1 empty empty 1st: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 1 590 1 empty empty flags: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 1 590 1 empty empty arguments: 8 12 0 13 #9f9f9f #000000 0`
- `tgl 19 0 empty empty empty 0 -10 0 12 #dfdfdf #000000 #000000 0 1`
- `3 0 0 0 - - - 0`
- `start` ×2
- `stop`
- `env~` ×2
- `open ../sound/bell.aiff 0 200 2 2 b`
- `readsf~ 2 262144, f 55`
- `openpanel` ×2
- `open \$1`
- `bng 19 250 50 0 empty empty empty 0 -10 0 12 #dfdfdf #000000 #000000`
- `readsf~ -m 2, f 17`
- `snake~ out`
- `channels 1`
- `channels 2`
- `declare -stdpath ./, f 20`
- `open ../sound/stereo.wav`
- `open ../sound/stereo.wav 24000`

