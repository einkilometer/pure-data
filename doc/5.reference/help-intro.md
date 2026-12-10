# help-intro

Pure Data documentation (doc) / 5.reference · `External / Abstraktion`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/help-intro.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/help-intro.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/help-intro.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 524 |
| Verbindungen | 0 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 2 |

## Beschreibung

- measure real time
- strip "note off" messages
- audio output
- audio input
- convert numbers to audio signals
- soundfile playback from disk
- play back from a table (non-transposing)
- write one block continuously to a table
- read one block continuously from a table
- envelope follower
- sample and hold unit
- print out one or more "blocks"
- raw real-valued one-pole filter
- raw real-valued one-zero filter
- signal versions
- schedule delayed "note off" message for a note-on
- C-style expressions
- phase ramp generator
- create a single scalar (experimental)
- attach a name to a pd window
- cosine wavetable
- send a bang message after a time delay
- send a bang message periodically (a la metronome)
- define a data structure template
- get field values (floats/symbols) from a scalar
- set field values (floats/symbols) of a scalar
- add a scalar to a Data Structure list
- pseudo random integers
- convert from a list to a text
- search for a line in a text
- text based sequencer/message-sender
- read/write binary files
- find a file in Pd's search-path
- list files in directories
- create a directory
- delete files and directories
- copy files
- move files
- shared file handles
- split multichannel signals into mono signals
- send messages over a network connection
- receive messages over a network connection
- part a numeric stream
- eliminate repeated numbers
- pass or block messages
- bang loop mechanism
- message tracing for debugging
- collection of numbers
- convert FUDI messages to Pd messages
- convert Pd messages to FUDI message
- convert lists to OSC packets
- parse OSC packets into Pd messages
- deluxe [line~]
- deluxe [snapshot~]
- MIDI pitch to Frequency in hertz
- dB to linear "RMS"
- linear "RMS" to dB
- dB to power unit (square of "RMS")
- power unit (square of "RMS") to dB
- frequency in hertz to MIDI pitch
- timed ramp generator
- measure logical time
- measure CPU time/usage
- message "delay line"
- compare numbers or symbols
- bound a number between two limits
- MIDI-style polyphonic voice allocator
- query for files or directories
- query you for the name of a file to create
- audio ramp generator
- detect signal thresholds (schmitt trigger)
- convert a signal to a number on demand
- output a bang after each DSP block
- get sample rate
- one-to-many nonlocal signal(s) connection
- summing signal bus and non-local connection
- record audio signals to a soundfile
- forward and inverse complex FFT
- forward and inverse real FFT
- bound a signal between two limits
- MIDI pitch to Frequency in hertz for signals
- frequency in hertz to MIDI pitch for signals
- dB to linear "RMS" for signals
- linear "RMS" to dB for signals
- dB to power unit (square of "RMS") for signals
- power unit (square of "RMS") to dB for signals
- uniformly distributed white noise
- cosine wave oscillator
- 4-point interpolating wavetable oscillator
- write a signal in an array
- non-interpolating table lookup for signals
- 4-point-interpolating table lookup for signals
- voltage-controlled band/low-pass filter
- one-pole high pass filter
- one-pole low pass filter
- slew-limiting / low pass filter
- 2-pole band-pass filter
- raw biquad 2nd order filter
- read a signal from a delay line (no interpolation)
- read from a delay line with 4-point interpolation
- set search path and/or libraries for the patch
- send a "bang" when loading the patch
- mechanism for saving the state of an abstraction
- get patch/window information
- make multiple copies of an abstraction
- create a subpatch
- add an inlet to a subpatch/abstraction
- add an outlet to a pd subpatch/abstraction
- draw array in a scalar
- store the location of a scalar in a list
- get pointer to a Data Structure's array element
- get the size of a Data Structure's array
- change the size of a Data Structure's array
- attack detection and spectral envelope measurement
- signal analyzer (pitch/amplitude and more)
- search for a best match to an incoming list
- hilbert transform
- complex amplitude modulator (frequency shifter)
- phase generator for looping samplers
- shift block elements left or right
- run a Pd sub-proccess (for multiprocessing)
- standard output for sub-process
- Moog analog lowpass resonant filter simulation
- FFT frequency estimate (use [sigmund~] now)
- pitch/peaks estimate (use [sigmund~] now)
- get/set the current working directory
- get path relative to the patch
- C-style expressions / filter expressions
- convert to a bang message
- sequence messages in right-to-left order
- route messages according to first element
- swap two numbers
- print out messages
- store and recall a number
- store and recall an integer
- shared numeric value
- store and recall a symbol
- send messages without patch cords
- receive messages without patch cords
- split lists into atoms
- append the second list to the first
- format a symbol name with a variable field
_________________________ GENERAL DATA MANAGEMENT ___________________________, f 77
- prepend the second list to the first
- build up or break down a list
- split a list in two
- trim the "list" selector off
- output number of items in list
- convert symbols to numeric characters
_________________________ LIST MANAGEMENT ___________________________________, f 77
_________________________ ARRAYS/TABLES _____________________________________, f 77
_________________________ TEXT MANAGEMENT ___________________________________, f 77
_________________________ FILE MANAGEMENT ___________________________________, f 77
_________________________ TIME ______________________________________________, f 77
_________________________ LOGIC _____________________________________________, f 77
_________________________ MATH ______________________________________________, f 77
_________________________ ACOUSTIC CONVERSIONS ______________________________, f 77
_________________________ MIDI/OSC __________________________________________, f 77
_________________________ MISC ______________________________________________, f 77
_________________________ GENERAL AUDIO TOOLS _______________________________, f 77
_________________________ SIGNAL MATH _______________________________________, f 77
_________________________ SIGNAL ACOUSTIC CONVERSIONS _______________________, f 77
_________________________ AUDIO GENERATORS AND TABLES _______________________, f 77
_________________________ AUDIO FILTERS _____________________________________, f 77
_________________________ AUDIO DELAY _______________________________________, f 77
_________________________ PATCH/SUBPATCH ____________________________________, f 77
_________________________ DATA STRUCTURES ___________________________________, f 77
_________________________ "EXTRA" (patches and externs in pd/extra) _________, f 77
_________________________ OBSOLETE / DEPRECATED _____________________________, f 77
- combine atoms into a list
- non-interpolating table lookup
- 4-point-interpolating table lookup
- write numbers to a table
- convert numeric characters to symbols
- create a subwindow with an array (rather deprecated , check [array define] instead), f 43
- import/export soundfiles to/from arrays
- create , store , and/or edit an array
- get or change array size
- sum all or a range of array's elements
- get array contents as a list
- set array contents from a list
- get array quantile
- array as weighted probabilities
- find highest value in array
- find lowest value in array
- text-based sequencer (rather deprecated , check [text sequence] instead), f 42
- read/write text files (rather deprecated , check the ones below instead), f 43
- create , store , and/or edit a text
- get a line from a text
- replace or add a line to a text
- insert a line to a text
- delete a line or clear text
- get number of lines in a text
- convert a text into list
- writes a signal in a delay line
- real one-zero "reverse" filter
- MIDI input
- MIDI output
- grab keyboard input
- unary (one-input) signal operators
- draw polygon shapes in a scalar
- draw shapes with bezier curve in a scalar
- draw number/symbol/text fields
- reverberators
- binary (two-input) signal operators
[switch~]
- complex-valued variants
- unary (one-input) operators
- trigonometric functions
- other binary operators
- binary (two-input) operators
- filename operations
- get information on existing files
- use [struct] now
- use [mod] instead
- simple stereo output GUI abstraction
(used in the documentation), f 36
- set block size , overlap and up/downsampling, f 49
(and switch subpatches if invoked as [switch~])
But first , we here present a help file with messages you can send to Pd or canvas windows., f 64
This file contains a list of built-in objects in Pd. Right-click on any object to get its "help window"., f 64
<-- click for messages you can send to Pd or canvases
----------------------------------- GUIs -----------------------------------, f 76
click and open for all Graphical User Interface (GUI) objects in Pd, f 48
<--
- these used to be cheap 8 bits versions of square root functions but now are the same as srqt~] and [rsqrt~] (so just use them instead), f 51
- combine signals into a multichannel output
- sum a multichannel signal into a mono signal
- pick specific channels fom a multichannel signal
- split mutichannel signal at channel index
- get meta information about signals
- other binary signal operators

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

- `delay`
- `metro`
- `line`
- `timer`
- `cputime`
- `realtime`
- `pipe`
- `random`
- `max`
- `min`
- `clip`
- `notein`
- `ctlin`
- `pgmin`
- `bendin`
- `touchin`
- `polytouchin`
- `midiin`
- `sysexin`
- `noteout`
- `ctlout`
- `pgmout`
- `bendout`
- `touchout`
- `polytouchout`
- `midiout`
- `makenote`
- `stripnote`
- `tabread`
- `tabread4`
- `tabwrite`
- `soundfiler`
- `loadbang`
- `qlist`
- `poly`
- `clip~`
- `wrap~`
- `framp~`
- `dac~`
- `adc~`
- `sig~`
- `line~`
- `vline~`
- `snapshot~`
- `vsnapshot~`
- `bang~`
- `samplerate~`
- `send~`
- `receive~`
- `throw~`
- `catch~`
- `block~`
- `readsf~`
- `writesf~`
- `phasor~`
- `cos~`
- `osc~`
- `tabwrite~`
- `tabplay~`
- `tabread~`
- `tabread4~`
- `tabosc4~`
- `tabsend~`
- `tabreceive~`
- `vcf~`
- `noise~`
- `env~`
- `hip~`
- `lop~`
- `bp~`
- `biquad~`
- `samphold~`
- `print~`
- `rpole~`
- `rzero~`
- `rzero_rev~`
- `cpole~`
- `czero~`
- `delwrite~`
- `delread~`

_… 210 weitere Objekt-Typen (siehe .pd.txt)_

