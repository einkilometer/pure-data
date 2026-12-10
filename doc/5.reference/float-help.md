# float-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/float-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/float-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/float-help.pd.txt#L1>

_78 Objekte · 22 Verbindungen · Tiefe 1 · 3 Canvas-Ebene(n)_

## Beschreibung

output the value
set and output the value
symbols that look like floats are converted., f 23
Since "\$0" only works inside objects , if you need to set a send name with it , you need to use something like a symbol or a float object. Note that "\$0" is also used in send/receive names in GUIs as well as variable names in value objects., f 68
<- right click for properties, f 10
'\$0' - the patch ID number used to force locality in Pd - is widely used in send and receive names , especially in abstractions so each copy has local connections instead of global., f 67
- store a (floating point) number
- abbreviation
send <symbol> -
float - the stored value., f 49
float - store the value (no output)., f 49
send the stored value to a [receive] or [value] object that has the same name as the symbol (no output)., f 55
float - store and output the value., f 63
bang - output the stored value., f 62
- store a (floating point) number.
symbol -
symbols that look like a float are converted , stored and output., f 55
1) float - initially stored value (default 0)., f 49
or
<= click
see also:
<-- right click for properties, f 10
open subpatch to see how to deal with '\$0' ------>, f 25
<----- send to a named GUI , [receive] or [value] object ----->, f 34
set value (no output)
argument initializes the value
The [float] object stores a number , initialized by its creation argument , which may be reset using its right inlet and output by sending it the "bang" message. Sending a number to the left inlet sets a new value and outputs it., f 76
<-- leading non-digit characters are dropped (but note: that includes '-' and '.') - you can use this , for example , to extract numbers from filenames., f 54
<-- symbol box - you can type numbers here to make symbols
updated for Pd version 0.57

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

floatatom #2
└─▶ float 6.5  (inlet 0: setzen und ausgeben (heiß))
    └─▶ floatatom #1  (inlet 0: Wert)
        └─▶ print float  (inlet 0: beliebige Nachricht)

floatatom #3
└─▶ float 6.5  (inlet 1: nur setzen (kalt))

r float-help
└─▶ floatatom #4  (inlet 0: Wert)

msg „send float-help“
└─▶ float 6.5  (inlet 0: setzen und ausgeben (heiß))

bng
└─▶ v float-help  (inlet 0: Wert)
    └─▶ floatatom #12  (inlet 0: Wert)

bng „fgfg“
└─▶ float 6.5  (inlet 0: setzen und ausgeben (heiß))

msg „symbol xyz123“
└─▶ symbolatom  (inlet 0: Symbol)
    └─▶ float 6.5  (inlet 0: setzen und ausgeben (heiß))

msg „-42.23“
└─▶ makefilename %f  (inlet 0: Zahl)
    └─▶ symbolatom  (inlet 0: Symbol)
```

