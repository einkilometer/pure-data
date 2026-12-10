# trigger-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/trigger-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/trigger-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/trigger-help.pd.txt#L1>

_97 Objekte · 48 Verbindungen · Tiefe 2 · 4 Canvas-Ebene(n)_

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
    └─▶ floatatom #24  (inlet 0: Wert)
        └─▶ -  (inlet 1: Subtrahend (kalt))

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
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

