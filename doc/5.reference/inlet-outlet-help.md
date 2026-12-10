# inlet-outlet-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/inlet-outlet-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/inlet-outlet-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/inlet-outlet-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 183 |
| Verbindungen | 65 |
| Verschachtelungstiefe | 2 |
| Canvas-Ebenen | 11 |

## Beschreibung

messages in and out
see also:
Upsampling methods:
sample/hold
linear interpolation
zero-padded
The default , if no method is specified , is sample/hold.
sample/hold
linear interpolation
interleaved zeros
downsampling methods:
(DSP needs to be on)
COMPATIBILITY NOTE: in Pd versions before 0.44 , the default method was "pad". You can set "compatibility" to 0.43 in Pd's command line or by a message to get the old behavior. Alternatively you can just explicitly set the patch to specify "pad" , which is preferred.
set table
When a subpatch is reblocked to a higher or lower sample rate , the [inlet~] and [outlet~] objects offer a choice of three upsampling methods. (The [inlet~] upsamples when entering a subpatch with a higher sample rate and the [outlet~] upsamples when leaving a subpatch of lower sample rate , as demonstrated below.) There is no corresponding choice of downsampling method - downsampling is done simply by dropping the extra samples., f 62
control inlet for receiving messages, f 9
control outlet for sending message, f 10
(DSP needs to be on)
Same for signals: [inlet~] objects take float messages to set the value if there's no signal connected (so it can behave like signal inlets to regulat Pd objects). You can use a [loadbang] object to pass arguments to initialize signal inlets in abstractions. You'll have to disconnect the signal connection on the parent to see this happen in this example., f 57
signal [inlet~]/[outlet~] objects also deal with up/downsampling and multichannel connections. Morevover , [inlet~] can also receive control data via its 2nd outlet - see further examples on the parent patch for more details., f 64
(DSP needs to be on)
(note: [inlet~] objects inside patches that are copied using [clone] are always connected to incoming signals , so a float message to such an [inlet~] has no effect.)
The second outlet forwards messages that aren't floats or signals. Float messages , as mentioned , set the signal output value in case the parent inlet isn't connected. Other control messages to the [inlet~] object are treated the same as messages to the inlet on the parent.
(DSP needs to be on)
anything - any message from parent patch., f 42
NONE
NONE
float - set default value for no signal connected.
1) symbol -
anything -
NONE
1) symbol -
NONE
anything - any message to send to parent patch.
NONE
sends any message from parent patch or inlet.
set upsampling method: 'hold' for sample/hold (default) , 'pad' for zero-padded and 'lin' for linear interpolation)., f 45
- add a control inlet to a subpatch/abstraction
- add a signal inlet to a subpatch/abstraction
- add a control outlet to a subpatch/abstraction
- add a signal outlet to a subpatch/abstraction
signal(s) - mono or multichannel signal to send to parent patch., f 64
signal(s) - mono or multichannel signal from parent patch.
upsampling method: 'hold' for sample/hold (default) , 'pad' for zero-padded and 'lin' for linear interpolation)., f 46
anything - any other message may be forwarded to right outlet, f 61
<= click
[inlet~] objects, f 19
for [inlet~] and [outlet~]
<-- sending messages to
updated for Pd version 0.54
details on up/downsampling
This subpatch gets a multichannel signal from the parent patch. The multichannel signal is also passed through via [outlet~] to the parent patch., f 43
<-- open for more
see also:
DSP on/off
The multichannel support for [inlet~]/[outlet~] is quite useful in [clone] , check its help file for details.
The [inlet~] and [outlet~] objects support for multichannel connections. Below , [snake~ in] creates a multichannel connection that goes into the [pd example] subpatch. You can see that the same signal comes out of [pd example] and can be split later with [snake~ out]. Change the number box values to see this.
Multichannel support for [inlet~]/[outlet~], f 22
Inlets/outlets are used to receive and send data/signals from and to a patch window. They're used in abstraction or subpatches. To create a subpatch , type "pd" into an object box , then you can put inlets and outlets by creating inlet/outlet objects in it (open the subpatches below for details.), f 65
- control/signal inlet
- control/signal outlet
signal in and out
DSP on/off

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

sig~ 12
└─▶ Unterpatch #13  (inlet 1)
    ├─▶ floatatom #7  (inlet 0: Wert)
    └─▶ print~  (inlet 0: Signal)

floatatom #6
└─▶ Unterpatch #13  (inlet 0: je nach Inhalt)

bng #11
└─▶ print~  (inlet 0: Signal)

floatatom #16
└─▶ Unterpatch #15  (inlet 0: je nach Inhalt)

msg „1 2 3“
└─▶ Unterpatch #15  (inlet 0: je nach Inhalt)

msg „poodle 50“
└─▶ Unterpatch #15  (inlet 0: je nach Inhalt)

bng #25
└─▶ Unterpatch #15  (inlet 0: je nach Inhalt)

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)
```

## Objekte

- `inlet` ×3
- `inlet~` ×5
- `outlet` ×3
- `outlet~` ×4
- `print~`
- `sig~ 12`
- `5 0 0 0 - - - 0` ×8
- `block~`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×9
- `s \$0-tab`
- `const 0 \, 0 0 1`
- `tabreceive~ \$0-tab` ×2
- `block~ 128 1 2`
- `inlet~ pad`
- `inlet~ hold`
- `inlet~ lin`
- `bng 17 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×3
- `print~ hold` ×2
- `print~ pad` ×2
- `print~ lin` ×2
- `outlet~ lin`
- `block~ 32 1 0.5`
- `outlet~ pad`
- `outlet~ hold`
- `\; pd compatibility 0.43`
- `print~ in`
- `sig~ 34`
- `print~ inlet~`
- `1 2 3` ×2
- `poodle 50` ×2
- `print~ signal`
- `print control messages`
- `4 0 0 0 - - - 0`
- `\; pd dsp \$1` ×2
- `cnv 5 530 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 5 530 5 empty empty empty 8 18 0 13 #202020 #000000 0` ×4
- `cnv 5 530 5 empty empty OUTLET: 8 18 0 13 #202020 #000000 0` ×2
- `cnv 5 530 5 empty empty ARGUMENTS: 8 18 0 13 #202020 #000000 0` ×4
- `cnv 5 530 5 empty empty INLET: 8 18 0 13 #202020 #000000 0` ×3
- `cnv 1 530 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 530 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 5 530 5 empty empty OUTLETS: 8 18 0 13 #202020 #000000 0` ×2
- `cnv 1 525 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `clone` ×2
- `metro 250` ×2
- `loadbang` ×2
- `snapshot~` ×4
- `11 0 0 0 - - - 0` ×2
- `8 0 0 0 - - - 0` ×2
- `snake~ out` ×2
- `snake~ in`
- `set-dsp-tgl` ×2
- `snake~`

