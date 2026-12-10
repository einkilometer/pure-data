# soundfiler-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/soundfiler-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/soundfiler-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/soundfiler-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 132 |
| Verbindungen | 32 |
| Verschachtelungstiefe | 2 |
| Canvas-Ebenen | 10 |

## Beschreibung

See also:
<= click
list -
float - number of samples (when reading a file)., f 58
read <list> -
sets a filename to open and optionally one or more arrays to load channels. Optional flags: -wave , -aiff , -caf , -next , -skip <float> , -maxsize <float> , -ascii , -raw <list>.
write <list> -
NONE
sets a filename to write and one or more arrays to specify channels. Optional flags: -wave , -aiff , -caf , -ascii , -next , -big , -little , -skip <float> , -nframes <float> , -normalize , -rate <float>.
sample rate , header size , number of channels , bytes per sample & endianness ('b' or 'l')., f 51
- import/export sound or ascii files to/from arrays.
optionally resize array to fit the whole file, f 23
Basic read/write example:
<- array with local name, f 13
'\$0' - the patch ID number used to force locality in Pd - is widely used in send/receive names as well as array names. This is especially useful in abstractions so each copy has local names instead of global., f 70
Here we use "\$0" in an array name in [array define] and if you need to set the array name in a message you can load '\$0' in a float object and send it to it., f 70
# samples
write to a file
info: sample rate , header size , channels , bytes , endianness
Open subpatch to see how to deal with '\$0'
Flags for 'read' message:, f 73
Flags for 'write' message:, f 69
[soundfiler] can figure out which of the known soundfile formats the file belongs to or override all header and type information using the "-raw" flag , which causes all header and type information to be ignored. Endianness is "l" ("little") for Intel machines or "b" ("big") for older PPC Macintoshes. You can give "n" (natural) to take the byte order your machine prefers., f 70
-wave , -aiff , -caf , -next (soundfile format), f 73
read from an ascii file
-rate <float> (sample rate , default Pd's running sample rate), f 71
-skip <float> (number of points to skip in array , default 0), f 69
-skip <float> (sample frames to skip in the file as an offset), f 73
-raw <f , f , f , s> (header size , channels , bytes per sample , endianness), f 73
-wave , -aiff , -caf , -next , -ascii (soundfile format , default: 'wave'), f 69
-big , -little (sample endianness , default 'little'), f 69
Write a stereo fie
The precision of the 8-byte samples is based on the precision of the Pure Data build. If Pd is single precision (using 32-bit float internally) , the written samples will be cast from 4-byte float to 8-byte double when writing to a file with -bytes 8 argument. In this case it's better to write with 4-byte float samples for a smaller file with the same precision., f 63
if Pd is double-precision , writing 8-byte float samples will be full precision as Pd uses 64-bit float internally., f 63
Writing 8-byte (ie. 64-bit) floating point samples are supported for the .wave , .aiff/.aifc and .caf file types.
-normalize (normalize file to '1' , note that arrays whose values exceed the -1 to 1 range are automatically normalized), f 71
# samples
info: sample rate , header size , channels , bytes , endianness
read overriding the file's header, f 17
-nframes <float> (maximum points to write , default from skip point to end of array), f 83
-bytes <float> (bytes per sample: 2 , 3 , 4 , or 8 default: 2)
Choose file to read from
write a mono file and set number of samples, f 22
write a stereo file with a 2 byte resolution and in the 'next' format (so when typing into the savepannel dialog you should not set the file extension), f 47
write an ascii file ('.txt' extension is automatically added with the ascii flag), f 46
-ascii (read a file containing ascii numbers), f 73
This may only be combined with '-resize'. Spaces or newlines are valid separators. Non-numeric fields get replaced by zero. For multiple arrays , data should be interleaved (first elements of each array , then second elements , etc). The file must only contain ASCII characters., f 70
-resize (resizes arrays to the sound file's size , otherwise the extra samples are zeroed out or the array is filled until reaching its size), f 73
-maxsize <float> (Deprecated *) (maximum number of samples to resize to), f 73
* Historically , the default maximum size used to be only 4 million samples , so this was needed to increase it and allow loading larger files with -resize. This isn't needed anymore as the current default value is as high as your system can handle., f 70
- import/export sound or ascii files to/from arrays
The [soundfiler] object loads files into arrays and also saves arrays into files. The soundfiles may contain uncompressed 2- or 3-byte integer ("pcm") or 4- or 8-byte floating point samples in wave , aiff , caf and next formats. [soundfiler] can also handle ascii text files., f 72
'read' and 'write' messages both support optional flags. In the basic example on the left , we have the '-resize' flag in the read message that resizes the array to the file size. See more about flags and advanced examples in the subpatch below., f 54
Also note: Loading a soundfile into an array might be useful for more flexible playing strategies with table reading objects in the 'see also' section below. For a simpler alternative that streams a soundfile directly from your hard drive , see [readsf~]., f 54
When loading or writing a file , the left outlet outputs the file's number of samples. If you're loading a file that is bigger than the array size , the number or samples gets clipped to the array size (you probably want to use the -resize flag in this case to automatically resize the array size to the file size)., f 54
The right outlet sends information as a list , namely: Sample Rate , Header Size , Number of Channels , Bytes per Sample and Endianness: "b" (for "big") or "l" (for "little")., f 54
Important: The number of channels is limited to 64 for both reading and writing., f 54
updated for Pd version 0.56
read a file to a single array
read a file without arrays (just output data)
The 'write' message takes a filename to save to and one or more arrays (one for each channel). Note that both 'read' and 'write' messages can expand "~" to the home directory., f 75
A 'read' message takes a filename and zero or any nymber of arrays to load it into (one for each channel). The number of channels of the soundfile need not match the number of arrays given to read (extras channels are dropped and unsupplied channels are zeroed out in the extra arrays). If you don't supply any array , no samples are actually read but you still get the output with the file's number of samples and other info., f 75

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

msg „read ../sound/bell.aiff sample“
└─▶ soundfiler #0  (inlet 0: Dateiname (read))
    ├─▶ floatatom  (inlet 0: Wert)
    └─▶ listbox  (inlet 0: Liste)

msg „read -resize ../sound/bell.aiff sample“
└─▶ soundfiler #0  (inlet 0: Dateiname (read))

msg „write ~/test.wav sample“
└─▶ soundfiler #0  (inlet 0: Dateiname (read))

msg „read ../sound/voice.wav“
└─▶ soundfiler #0  (inlet 0: Dateiname (read))
```

## Objekte

- `soundfiler` ×5
- `7 0 0 0 - - - 12`
- `tabwrite~`
- `tabread4~`
- `tabplay~`
- `writesf~`
- `readsf~`
- `array`
- `16 0 0 0 - - - 0`
- `cnv 1 975 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 610 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 610 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 2 610 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 610 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 610 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 610 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0`
- `read ../sound/bell.aiff sample`
- `read -resize ../sound/bell.aiff sample`
- `array define \$0-x`
- `f \$0`
- `7 0 0 0 - - - 0`
- `read -resize ../sound/bell.aiff \$1-x`
- `loadbang`
- `openpanel` ×2
- `savepanel` ×5
- `cnv 19 248 98 empty empty empty 20 12 0 12 #e0e0e0 #404040 0`
- `write ~/test.wav sample`
- `17 0 0 0 - - - 0`
- `read -resize -raw 128 2 2 b ../sound/bell.aiff array1 array2`
- `read -ascii -resize table.txt array1 array2`
- `6 0 0 0 - - - 0`
- `bng 23 250 50 0 empty empty empty 0 -10 0 12 #dfdfdf #000000 #000000` ×5
- `read -resize \$1 array1 array2`
- `read -ascii -resize table.txt array1`
- `cnv 19 323 118 empty empty empty 20 12 0 12 #e0e0e0 #404040 0` ×2
- `outlet`
- `write -next -bytes 2 \$1 array1 array2`
- `write -nframes 3 -skip 2 -ascii \$1 array1`
- `write -skip 22050 -nframes 48000 \$1 array1`
- `write \$1 array1 array2`
- `read -resize ../sound/stereo.wav array1 array2`
- `read ../sound/voice.wav`

