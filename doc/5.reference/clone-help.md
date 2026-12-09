# clone-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/clone-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/clone-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/clone-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 131 |
| Verbindungen | 51 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 4 |

## Beschreibung

"next" forwards a message to the next instance (incrementing and repeating circularly)., f 37
"this" forwards a message to the previous instance sent to by "this" or "next", f 42
list -
next <list> -
this <list> -
set <list> - sets the "next"/"this" counter., f 67
"-s <float>" - sets starting voice number (default 0)., f 70
"-x" - avoids including a first argument setting voice number., f 62
1) symbol - abstraction name., f 49
2) float - number of copies., f 49
3) list - optional arguments to the abstraction., f 49
first number sets the copy number and the rest of the list is sent to that instance's inlet., f 54
forwards a message to the next instance's inlet (incrementing and repeating circularly)., f 54
forwards a message to the previous instance's inlet sent to by "this" or "next"., f 54
all <list> - sends a message to all instances' inlet., f 67
(number and type depends on the abstraction)
signal -
for signal inlets , audio is sent to all copies., f 54
- make multiple copies of an abstraction.
vis <list> -
opens a copy , takes copy number and visualization status (1 to open , 0 to close)., f 54
resize <float> -
resizes the number of copies., f 54
control outlets - message with a prepended copy number., f 68
signal outlets -
either a multichannel output with signals from all copies or the sum of all copies as a mono output., f 50
-di - distribute multichannel input signals across cloned patches., f 66
-do - combine signal outputs to make a multichannel signal.
-d - set both -di and -do flags.
(number and type depends on the abstraction)
<= click
A list beginning with a number dispatches the rest of the list as a message to a copy of the abstraction defined by the first number., f 69
click to open --> (first copy only), f 17
- make multiple copies of an abstraction
see also:
mutichannel signal support ----------->, f 20
The '-di' flag distributes a multichannel signal to different copies inside [clone]., f 32
The '-do' flag combines the audio of all copies into a multichannel signal output., f 27
By default , for signal inlets , [clone] expects a single mono channel and distributes it to all copies of the abstraction. If you have a multichannel input you need to use a flag to split and distribute the channels separately to each copy. By default , an outlet connection gets the sum of all copies , but you can also get a multichannel output that combines the output of all copies with a flag., f 70
When distributing a mutichannel input into copies , if the number of channels is less than the number of copies , [clone] will wrap around and copy the first channels until reaching the number of copies. This is specially useful if you have like an actual multichannel input in the leftmost inlet and other secondary signal inlets that just receive a single channel signal , in which case the single channels are sent to all copies., f 97
The '-d' flag sets both -di and -do flags , so it takes and generates multichannel signals. Also note that in the case of '-d' or '-di' flags you can have the number of copies set to '0' and the actual number of copies are set automatically from the number of input channels., f 46
<-- file name and number of copies
"set" sets the "next" and "this" counter, f 15
"all" sends a message to all instances, f 13
<-- resize the number of instances
[clone] creates any number of copies of an abstraction (a patch loaded as an object in another patch). By default "\$1" is set to the instance number within each copy (counted from 0 unless overridden by the "-s" flag). You can prevent '\$1' from reflecting the instance number with the "-x" flag. Arguments must be filename and number of copies , additional arguments are passed to the copies and appear as \$2 and onward (or \$1 and onward with the "-x" flag)., f 104
control data is preceded by instance number
Note: for backwards compatibility , you can also invoke this as "clone 16 clone-abstraction" (for instance) , swapping the abstraction name and the number of voices., f 91
Open or close copy number 2:, f 14
Just a float sends an empty list to the instance , which becomes a bang!, f 19
[clone]'s inlets/outlets correspond to those of the contained patch and may be control and/or signal inlets/outlets. This example has one control inlet. It also has a signal and another control outlet. You can click on the [clone] object to see the first of the cloned instances. At least one control inlet is present even if the abstraction has none , so [clone] can receive the 'vis' and 'resize' messages. The way control inlets/outlets forward messages is shown below., f 104
Signal inlets can get non float control messages via their 2nd outlet in the same way , but signals are sent to all the instances. See [pd multichannel] example for more details on how signal distribution works in [clone]., f 104
Check [poly]'s help for a polyphonic synth example with [clone] and a list input, f 22
Example on how to use [clone] with [savestate], f 17
When using a [savestate] object inside the abstraction , each copy saves its own state separately. In this example we set values for all instances and they get saved. The output is then the sum of all values (60 or 66)., f 38
DSP on/off
Updated for Pd version 0.57

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

floatatom [57–83] #0
└─▶ t b f, f 9  (inlet 0: Wert)
    ├─▶ f  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ mod 4  (inlet 0: Wert (heiß))
    │       ├─▶ pack f f  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    │       │   └─▶ listbox #12  (inlet 0: Liste)
    │       │       └─▶ clone clone-abs-a 4  (inlet 0: je nach Inhalt)
    │       │           ├─▶ output~  (inlet 0: Signal)
    │       │           └─▶ listbox #42  (inlet 0: Liste)
    │       └─▶ + 1  (inlet 0: Wert (heiß))
    │           └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    └─▶ pack f f  (inlet 1: Wert 2 (kalt))
        └─▶ listbox #12  (inlet 0: Liste)  … bereits oben

floatatom [0–3] #26
└─▶ msg „set \$1“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ clone clone-abs-a 4  (inlet 0: je nach Inhalt)
        ├─▶ output~  (inlet 0: Signal)  … bereits oben
        └─▶ listbox #42  (inlet 0: Liste)  … bereits oben

msg „vis 2 0“
└─▶ clone clone-abs-a 4  (inlet 0: je nach Inhalt)
    ├─▶ output~  (inlet 0: Signal)  … bereits oben
    └─▶ listbox #42  (inlet 0: Liste)  … bereits oben

msg „vis 2 1“
└─▶ clone clone-abs-a 4  (inlet 0: je nach Inhalt)
    ├─▶ output~  (inlet 0: Signal)  … bereits oben
    └─▶ listbox #42  (inlet 0: Liste)  … bereits oben

floatatom [57–83] #31
└─▶ msg „all \$1“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ clone clone-abs-a 4  (inlet 0: je nach Inhalt)
        ├─▶ output~  (inlet 0: Signal)  … bereits oben
        └─▶ listbox #42  (inlet 0: Liste)  … bereits oben

floatatom [0–3] #32
└─▶ msg „this \$1“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ clone clone-abs-a 4  (inlet 0: je nach Inhalt)
        ├─▶ output~  (inlet 0: Signal)  … bereits oben
        └─▶ listbox #42  (inlet 0: Liste)  … bereits oben

floatatom [0–3] #33
└─▶ msg „next \$1“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ clone clone-abs-a 4  (inlet 0: je nach Inhalt)
        ├─▶ output~  (inlet 0: Signal)  … bereits oben
        └─▶ listbox #42  (inlet 0: Liste)  … bereits oben

floatatom
├─▶ msg „resize \$1“  (inlet 0: Bang löst Ausgabe aus)
│   └─▶ clone clone-abs-a 4  (inlet 0: je nach Inhalt)
│       ├─▶ output~  (inlet 0: Signal)  … bereits oben
│       └─▶ listbox #42  (inlet 0: Liste)  … bereits oben
└─▶ mod 4  (inlet 1: Teiler (kalt))
    ├─▶ pack f f  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))  … bereits oben
    └─▶ + 1  (inlet 0: Wert (heiß))  … bereits oben

floatatom [0–3] #47
└─▶ clone clone-abs-a 4  (inlet 0: je nach Inhalt)
    ├─▶ output~  (inlet 0: Signal)  … bereits oben
    └─▶ listbox #42  (inlet 0: Liste)  … bereits oben
```

## Objekte

- `5 57 83 0 - - - 0` ×2
- `t b f, f 9`
- `f`
- `next \$1` ×2
- `this \$1`
- `set \$1`
- `all \$1`
- `output~` ×4
- `clone` ×2
- `pack f f`
- `5 0 0 0 - - - 0` ×7
- `declare -stdpath ./`
- `cnv 1 775 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `+ 1`
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 'n': 8 12 0 13 #9f9f9f #000000 0` ×2
- `cnv 2 550 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty flags: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 550 1 empty empty args: 8 12 0 13 #7c7c7c #000000 0`
- `inlet`
- `snake~`
- `5 0 3 0 - - - 0` ×4
- `snake~ out` ×2
- `snake~ in` ×2
- `osc~ 444` ×2
- `osc~ 666` ×2
- `clone -do clone-abs-a 2`
- `clone -di clone-abs-b 2`
- `clone -d clone-abs-b 0`
- `mod 4`
- `vis 2 0`
- `vis 2 1`
- `4 57 83 0 - - - 0`
- `clone clone-abs-a 4`
- `resize \$1`
- `7 0 0 0 - - - 0`
- `poly` ×2
- `notein`
- `clone clone-abs-d 4`
- `0 0 \, 1 10 \, 2 20 \, 3 30`
- `bng 19 250 50 0 empty empty empty 0 -10 0 12 #dfdfdf #000000 #000000`
- `snapshot~`
- `loadbang`
- `0 0 \, 1 11 \, 2 22 \, 3 33`
- `\; pd dsp \$1`
- `set-dsp-tgl`
- `savestate`

