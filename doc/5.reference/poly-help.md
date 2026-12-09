# poly-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/poly-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/poly-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/poly-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 117 |
| Verbindungen | 67 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 4 |

## Beschreibung

see also:
- MIDI-style polyphonic voice allocator
clear memory
flush hanging note on messages
- MIDI-style polyphonic voice allocator.
float - MIDI pitch value., f 40
clear -
clear memory., f 32
stop -
flush hanging note on messages., f 32
float - set velocity value., f 40
float - the voice number., f 40
1) float - number of voices (default 1)., f 43
float - note velocity., f 40
float - note pitch., f 40
steal <float> -
resize <float> -
set number of voices., f 32
turn voice stealing on/off., f 32
2) float - non-zero sets to voice stealing (default 0).
<= click
<-- emulating note on/off messages
An approach that is more useful in this case is to use [clone] to load copies of an abstraction , see below. Here we use [makenote] but you can also try your MIDI keyboard input with [notein]., f 50
In [clone] , we use the "-s" flag to set the starting copy number to 1 , so it matches the voice numbers from [poly] (which is indexed from 1)., f 43
You'll usually want [poly] to control many copies (or multiple voices) of the same polyphonic synth patch. The "route" method shown in the parent patch would then imply that you'd have the same subpatch or abstraction taking the note message., f 50
set number of voices, f 10
argument selects voice stealing
The [poly] object takes pitch in the left inlet and velocity in the right inlet , but the example here takes a list input , which gets spread at inlets (as is common in Pd). The output is voice number (left outlet) , pitch (mid outlet) and velocity (right outlet)., f 68
You can pack the output and use the [route] object to route messages to different voices (as below) or feed it [clone] (see example in [pd clone]). The [poly] object can be configured to do voice stealing with the 2nd argument (the default is 'no stealing')., f 68
Note however that some monophonic synths may have a more sophisticated management where it goes back to the previously pressed key (if you're still pressing it) , but [poly] can only manage this in a much simpler way., f 45
you can also try your MIDI keyboard., f 19
If you set [poly] to a single voice and voice stealing you can make it manage a monophonic synth. Without this minimum management you may end up getting undesired note off messages from releasing keys that were previously pressed instead of the note offs from the currently sounding key pressed for last., f 51
<-- first argument , number of voices. Second
voice stealing on/off
set number of voices, f 10
updated for Pd version 0.56-0

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „stop“
└─▶ poly 4 1  (inlet 0: Note)
    ├─▶ pack f f f  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    │   └─▶ listbox #7  (inlet 0: Liste)
    │       └─▶ route 1 2 3 4, f 39  (inlet 0: Liste)
    │           ├─▶ listbox #17  (inlet 0: Liste)
    │           │   └─▶ print v1  (inlet 0: beliebige Nachricht)
    │           ├─▶ listbox #19  (inlet 0: Liste)
    │           │   └─▶ print v2  (inlet 0: beliebige Nachricht)
    │           ├─▶ listbox #20  (inlet 0: Liste)
    │           │   └─▶ print v3  (inlet 0: beliebige Nachricht)
    │           ├─▶ listbox #21  (inlet 0: Liste)
    │           │   └─▶ print v4  (inlet 0: beliebige Nachricht)
    │           └─▶ listbox #39  (inlet 0: Liste)
    ├─▶ pack f f f  (inlet 1: Wert 2 (kalt))
    │   └─▶ listbox #7  (inlet 0: Liste)  … bereits oben
    └─▶ pack f f f  (inlet 2: Wert 3 (kalt))
        └─▶ listbox #7  (inlet 0: Liste)  … bereits oben

msg „clear“
└─▶ poly 4 1  (inlet 0: Note)
    ├─▶ pack f f f  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))  … bereits oben
    ├─▶ pack f f f  (inlet 1: Wert 2 (kalt))  … bereits oben
    └─▶ pack f f f  (inlet 2: Wert 3 (kalt))  … bereits oben

tgl #34
└─▶ msg „steal \$1“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ poly 4 1  (inlet 0: Note)
        ├─▶ pack f f f  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))  … bereits oben
        ├─▶ pack f f f  (inlet 1: Wert 2 (kalt))  … bereits oben
        └─▶ pack f f f  (inlet 2: Wert 3 (kalt))  … bereits oben

floatatom [1–100]
└─▶ msg „resize \$1“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ poly 4 1  (inlet 0: Note)
        ├─▶ pack f f f  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))  … bereits oben
        ├─▶ pack f f f  (inlet 1: Wert 2 (kalt))  … bereits oben
        └─▶ pack f f f  (inlet 2: Wert 3 (kalt))  … bereits oben

tgl #42
└─▶ msg „81 \$1“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ listbox #41  (inlet 0: Liste)
        └─▶ poly 4 1  (inlet 0: Note)
            ├─▶ pack f f f  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))  … bereits oben
            ├─▶ pack f f f  (inlet 1: Wert 2 (kalt))  … bereits oben
            └─▶ pack f f f  (inlet 2: Wert 3 (kalt))  … bereits oben

tgl #43
└─▶ msg „72 \$1“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ listbox #41  (inlet 0: Liste)
        └─▶ poly 4 1  (inlet 0: Note)  … bereits oben

tgl #44
└─▶ msg „74 \$1“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ listbox #41  (inlet 0: Liste)
        └─▶ poly 4 1  (inlet 0: Note)  … bereits oben

tgl #45
└─▶ msg „77 \$1“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ listbox #41  (inlet 0: Liste)
        └─▶ poly 4 1  (inlet 0: Note)  … bereits oben
```

## Objekte

- `poly` ×2
- `makenote`
- `poly 4 1` ×2
- `stop`
- `clear`
- `13 0 0 0 - - - 0` ×2
- `pack f f f` ×2
- `cnv 1 550 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 450 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 2 450 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 450 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 450 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 450 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0` ×2
- `cnv 1 450 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0` ×2
- `cnv 1 450 1 empty empty 3rd: 8 12 0 13 #7c7c7c #000000 0`
- `route 1 2 3 4, f 39`
- `7 0 0 0 - - - 0` ×5
- `print v1`
- `print v2`
- `print v3`
- `print v4`
- `output~` ×2
- `declare -stdpath ./, f 11`
- `clone -s 1 clone-abs-c 4`
- `makenote 55 1500`
- `60`
- `62`
- `65`
- `69`
- `5 0 0 0 - - - 0`
- `notein` ×3
- `resize \$1` ×2
- `5 1 100 0 - - - 0` ×2
- `clone`
- `osc~`
- `*~`
- `mtof`
- `pow~ 4`
- `/ 127`
- `line~`
- `\$1 150`
- `poly 1 1`
- `tgl 19 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000 0 64` ×9
- `72 \$1` ×2
- `77 \$1` ×2
- `81 \$1` ×2
- `10 0 0 0 - - - 0` ×2
- `74 \$1` ×2
- `steal \$1`

