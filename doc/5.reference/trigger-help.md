# trigger-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/trigger-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/trigger-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/trigger-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 97 |
| Verbindungen | 48 |
| Verschachtelungstiefe | 2 |
| Canvas-Ebenen | 4 |

## Beschreibung

- sequence messages in right-to-left order
- abbreviation
create a bang sequence
same as:
mix floats and bang output, f 14
see also:
updated for Pd version 0.52
=
the default is [t b b]:, f 12
always force an output, f 12
The message types/arguments are: 'float' , 'bang' , 'symbol' , 'list' , 'anything' and 'pointer' (see [pd pointer]) - all of which can be abbreviated to its first letter like the object itself , see below:, f 78
The [trigger] object can receive a pointer and sequence it. A pointer can be the location of a Data Structure scalar somewhere or the head of a Data Structure list. To know more about Data Structures , how to handle pointers and see examples , please refer to the 4.Data.Structure section of the Pd's tutorials., f 70
<-- open first example of the 4.data.structures section
<= about pointers, f 8
The creation arguments specify the number of outlets and message type to output. Most of the time you want to match the input message type to the argument , but a mix is possible and can be convenient. For instance , it's very useful to insert a 'bang' message into a sequence , so you'll always have a bang output with the 'bang' specifier no matter what the input is., f 89
(depends on the number of arguments)
- sequence messages in right-to-left order.
anything - any message to be sequenced over the outlets.
anything -
sequenced messages from right to left , the number of outlets and message type depends on the arguments., f 52
1) list -
symbols that define outlet's message type: float' , 'bang' , 'symbol' , 'list' , 'anything' and 'pointer' , all of which can be abreviatted (default: f f)., f 52
<= click
The [trigger] object outputs its input from right to left. Because of the hot/cold inlet paradigm of Pd , output from right to left is the usual output order in Pd objects., f 88
You can use the 'anything' specifier to bypass any kind of message unaltered , be it a float , a symbol , a pointer , a bang , a list and also any generic message.
The 'float' , 'symbol' and 'pointer' specifiers truncate to the first element of an input list. Conversely , a 'list' specifier accepts floats , symbols or pointers (conceptually these are one element list). Similarly , a bang message is considered as a zero element list and is also passed via the 'list' argument.

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

floatatom #4
└─▶ trigger float bang float  (inlet 0: Wert)
    ├─▶ floatatom #25  (inlet 0: Wert)
    │   └─▶ *  (inlet 0: Wert (heiß))
    │       └─▶ floatatom #9  (inlet 0: Wert)
    ├─▶ msg „10“  (inlet 0: Bang löst Ausgabe aus)
    │   └─▶ -  (inlet 0: Wert (heiß))
    │       └─▶ *  (inlet 1: Faktor (kalt))
    │           └─▶ floatatom #9  (inlet 0: Wert)  … bereits oben
    └─▶ floatatom #24  (inlet 0: Wert)
        └─▶ -  (inlet 1: Subtrahend (kalt))
            └─▶ *  (inlet 1: Faktor (kalt))  … bereits oben

bng #10
└─▶ trigger bang bang bang  (inlet 0: Wert)
    ├─▶ print 3rd  (inlet 0: beliebige Nachricht)
    ├─▶ print 2nd  (inlet 0: beliebige Nachricht)
    └─▶ print 1st  (inlet 0: beliebige Nachricht)

msg „1 2 3“ #19
└─▶ t l f  (inlet 0: Wert)
    ├─▶ listbox #54  (inlet 0: Liste)
    └─▶ floatatom #71  (inlet 0: Wert)

msg „list a b c“ #21
└─▶ t l s  (inlet 0: Wert)
    ├─▶ listbox #55  (inlet 0: Liste)
    └─▶ symbolatom  (inlet 0: Symbol)

floatatom #28
└─▶ trigger list bang  (inlet 0: Wert)
    ├─▶ route bang, f 5  (inlet 0: Liste)
    │   ├─▶ print [t l b]  (inlet 0: beliebige Nachricht)
    │   ├─▶ bng #74  (inlet 0: beliebige Nachricht → Bang)
    │   └─▶ listbox #29  (inlet 0: Liste)
    │       └─▶ print [t l b]  (inlet 0: beliebige Nachricht)
    └─▶ bng #69  (inlet 0: beliebige Nachricht → Bang)
        └─▶ print [t l b]  (inlet 0: beliebige Nachricht)

msg „symbol a“ #30
└─▶ trigger list bang  (inlet 0: Wert)
    ├─▶ route bang, f 5  (inlet 0: Liste)  … bereits oben
    └─▶ bng #69  (inlet 0: beliebige Nachricht → Bang)  … bereits oben

msg „1 2 3“ #31
└─▶ trigger list bang  (inlet 0: Wert)
    ├─▶ route bang, f 5  (inlet 0: Liste)  … bereits oben
    └─▶ bng #69  (inlet 0: beliebige Nachricht → Bang)  … bereits oben

msg „list a b c“ #32
└─▶ trigger list bang  (inlet 0: Wert)
    ├─▶ route bang, f 5  (inlet 0: Liste)  … bereits oben
    └─▶ bng #69  (inlet 0: beliebige Nachricht → Bang)  … bereits oben

floatatom #33
└─▶ trigger anything bang  (inlet 0: Wert)
    ├─▶ print [t a b]  (inlet 0: beliebige Nachricht)
    └─▶ print [t a b]  (inlet 0: beliebige Nachricht)  … bereits oben

msg „symbol a“ #34
└─▶ trigger anything bang  (inlet 0: Wert)
    ├─▶ print [t a b]  (inlet 0: beliebige Nachricht)  … bereits oben
    └─▶ print [t a b]  (inlet 0: beliebige Nachricht)  … bereits oben

msg „1 2 3“ #35
└─▶ trigger anything bang  (inlet 0: Wert)
    ├─▶ print [t a b]  (inlet 0: beliebige Nachricht)  … bereits oben
    └─▶ print [t a b]  (inlet 0: beliebige Nachricht)  … bereits oben

msg „list a b c“ #36
└─▶ trigger anything bang  (inlet 0: Wert)
    ├─▶ print [t a b]  (inlet 0: beliebige Nachricht)  … bereits oben
    └─▶ print [t a b]  (inlet 0: beliebige Nachricht)  … bereits oben

msg „dog my cats“
└─▶ trigger anything bang  (inlet 0: Wert)
    ├─▶ print [t a b]  (inlet 0: beliebige Nachricht)  … bereits oben
    └─▶ print [t a b]  (inlet 0: beliebige Nachricht)  … bereits oben

floatatom #49
└─▶ t b f  (inlet 0: Wert)
    ├─▶ pack f f  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    │   └─▶ listbox #48  (inlet 0: Liste)
    └─▶ pack f f  (inlet 1: Wert 2 (kalt))
```

_(Darstellung gekürzt — der Patch hat mehr als 90 Kanten)_

## Objekte

- `trigger` ×2
- `t` ×3
- `5 0 0 0 - - - 0` ×7
- `trigger float bang float`
- `10`
- `-`
- `*`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×5
- `trigger bang bang bang`
- `print 1st`
- `print 2nd`
- `print 3rd`
- `t f b s l a p`
- `trigger float bang symbol list anything pointer`
- `1 2 3` ×3
- `t l f`
- `list a b c` ×3
- `t l s`
- `unpack`
- `4 0 0 0 - - - 0`
- `6 0 0 0 - - - 0`
- `symbol a` ×2
- `dog my cats`
- `trigger list bang`
- `trigger anything bang`
- `print [t a b]`
- `print [t l b]`
- `t b b`
- `t b f`
- `11 0 0 0 - - - 0`
- `7 0 0 0 - - - 0` ×4
- `pack f f`
- `bang`
- `bng 17 250 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000 #000000`
- `inlet`
- `pdcontrol`
- `dir`
- `\; pd open 01.introduction.pd \$1/../4.data.structures`
- `cnv 1 640 1 empty empty empty 8 12 0 13 #000000 #000000 0`
- `cnv 5 575 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 575 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 2 575 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 575 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 575 1 empty empty n: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 1100 1 empty empty empty 8 12 0 13 #000000 #000000 0`
- `cnv 1 1 73 empty empty empty 8 12 0 13 #000000 #000000 0`
- `route bang, f 5`

