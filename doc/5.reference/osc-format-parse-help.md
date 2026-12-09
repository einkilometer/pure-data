# osc-format-parse-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/osc-format-parse-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/osc-format-parse-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/osc-format-parse-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 109 |
| Verbindungen | 41 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 4 |

## Beschreibung

creation arguments are OSC address, f 18
see also:
no format
a 'blob'
- convert lists to OSC packets
- parse OSC packets into Pd messages
list - list to format into a OSC packet.
set <list> - set one or more addresses.
1) list - list of one or more addresses
list - OSC packet to convert to Pd list messages.
format <symbol> -
characters set format types: 'b' (blob) , 'i' (integer) , 'f' (float) or 's' (string)., f 43
-f <symbol>: sets format as in the 'format' message
list - converted OSC packet from lists.
- convert lsts to OSC packets.
- parse OSC packets into Pd list messages.
NONE
-n: interpret floats in addresses as floats.
list - OSC packets with address and message.
float - split point for address and message.
<= click
send as UDP , binary
OSC is a complicated networking protocol (FUDI , as used in [netsend] and [netreceive] is simpler and better but less widely used). The [oscparse] and [oscformat] objects make no attempt to deal with timetags or aggregates of packets , nor with streaming OSC. Also , no attempt is made to clearly distinguish between blobs and lists of numbers - it is assumed that you know what types the message should contain. You can alternatively use the OSC externals , such as from the "mrpeach" or "else" library , which offer more features and conveniences than these., f 85
split point
receive OSC via UDP , binary at port 5000, f 20
[oscparse] outputs addresses as symbols even if they look like floats. Nonetheless , you probably want them to be interpreted as floats , but you need to use the '-n' flag for that. This way you can also use [route] to route the message according to the float address., f 51
get addresses as numbers --->, f 15
nested routing, f 7
float , int , blob
ints and symbol
[oscformat] takes lists and makes OSC (Open Sound Control) packets (byte by byte) suitable for sending over the network via [netsend] (in UDP binary mode). The OSC address (the strings between the slashes) are given by arguments or by "set" messages., f 122
a blob by default, f 9
a 'set' message changes address, f 15
[oscparse] takes lists of numbers as bytes in an OSC message and outputs a list containing the address and numbers and symbols as present in the OSC message. A right outlet outputs the the split point between address and message , but one can also use [route] to route addresses.
OSC messages:
OSC messages only contain 'float' and 'symbol' (string) data types , except if you specify the format as shown below., f 33
If a format is given (via the '-f' flag or 'format' message) [oscformat] can interpret incoming data as integers (i) , floats (f) , strings (s) or 'blob' (b). If the elements aren't exhausted at the end of the format string , the default (float and symbol) conversions are made for the rest. Blobs are lists of bytes that start with an atom count followed by that number of elements (if an element is a symbol , its first byte is sent). If the count is negative , the entire remaining message is included in the blob (but the OSC parser will report the actual number of elements)., f 86
updated for Pd version 0.57
Note: [oscparse] can receive numbers of type 'int' , 'float' , or 'double' but can't distinguish between them. Its blob reporting can be ambiguous as well. If [oscparse] receives a bundled message it simply parses all the messages in the bundle in the order they appear , and ignores the bundle's time tag., f 86

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „1 2 3“
└─▶ oscformat pig mule  (inlet 0: Nachricht)
    └─▶ netsend -u -b  (inlet 0: Nachricht)

msg „disconnect“
└─▶ netsend -u -b  (inlet 0: Nachricht)

msg „format“
└─▶ oscformat -f b dog cat  (inlet 0: Nachricht)
    ├─▶ oscparse #2  (inlet 0: OSC-Bytes)
    │   └─▶ listbox #16  (inlet 0: Liste)
    │       └─▶ list trim  (inlet 0: beliebige Nachricht)
    │           └─▶ route dog  (inlet 0: Liste)
    │               └─▶ route cat  (inlet 0: Liste)
    │                   └─▶ listbox #38  (inlet 0: Liste)
    └─▶ print OSC-packet-1  (inlet 0: beliebige Nachricht)

netreceive -u -b 5000
├─▶ oscparse #1  (inlet 0: OSC-Bytes)
│   ├─▶ list split, f 29  (inlet 0: beliebige Nachricht)
│   │   ├─▶ listbox #15  (inlet 0: Liste)
│   │   └─▶ listbox #32  (inlet 0: Liste)
│   └─▶ floatatom  (inlet 0: Wert)
│       └─▶ list split, f 29  (inlet 1)
│           ├─▶ listbox #15  (inlet 0: Liste)  … bereits oben
│           └─▶ listbox #32  (inlet 0: Liste)  … bereits oben
└─▶ print OSC-packet-2  (inlet 0: beliebige Nachricht)

loadbang
└─▶ msg „connect localhost 5000“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ netsend -u -b  (inlet 0: Nachricht)

msg „format b“
└─▶ oscformat -f b dog cat  (inlet 0: Nachricht)
    ├─▶ oscparse #2  (inlet 0: OSC-Bytes)  … bereits oben
    └─▶ print OSC-packet-1  (inlet 0: beliebige Nachricht)  … bereits oben

msg „format fib“
└─▶ oscformat -f b dog cat  (inlet 0: Nachricht)
    ├─▶ oscparse #2  (inlet 0: OSC-Bytes)  … bereits oben
    └─▶ print OSC-packet-1  (inlet 0: beliebige Nachricht)  … bereits oben

msg „5.5 6 7 squirrel“
└─▶ oscformat -f b dog cat  (inlet 0: Nachricht)
    ├─▶ oscparse #2  (inlet 0: OSC-Bytes)  … bereits oben
    └─▶ print OSC-packet-1  (inlet 0: beliebige Nachricht)  … bereits oben

msg „format iiisii“
└─▶ oscformat -f b dog cat  (inlet 0: Nachricht)
    ├─▶ oscparse #2  (inlet 0: OSC-Bytes)  … bereits oben
    └─▶ print OSC-packet-1  (inlet 0: beliebige Nachricht)  … bereits oben

msg „list weasel 6 7 rat“
└─▶ oscformat pig mule  (inlet 0: Nachricht)
    └─▶ netsend -u -b  (inlet 0: Nachricht)  … bereits oben

msg „set mouse ferret“
└─▶ oscformat pig mule  (inlet 0: Nachricht)
    └─▶ netsend -u -b  (inlet 0: Nachricht)  … bereits oben

msg „set wombat horse“
└─▶ oscformat pig mule  (inlet 0: Nachricht)
    └─▶ netsend -u -b  (inlet 0: Nachricht)  … bereits oben

msg „-1.1 1 2 donkey 4 5“
└─▶ oscformat -f b dog cat  (inlet 0: Nachricht)
    ├─▶ oscparse #2  (inlet 0: OSC-Bytes)  … bereits oben
    └─▶ print OSC-packet-1  (inlet 0: beliebige Nachricht)  … bereits oben
```

## Objekte

- `1 2 3` ×2
- `oscparse` ×4
- `disconnect` ×2
- `netsend -u -b` ×2
- `connect localhost 5000`
- `list`
- `netsend`
- `format`
- `oscformat` ×2
- `13 0 0 0 - - - 0`
- `28 0 0 0 - - - 0`
- `fudiformat`
- `cnv 5 500 5 empty empty INLET: 8 18 0 13 #202020 #000000 0` ×2
- `cnv 2 500 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 500 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0` ×2
- `cnv 5 500 5 empty empty empty 8 18 0 13 #202020 #000000 0` ×2
- `cnv 1 500 1 empty empty flag: 8 12 0 13 #7c7c7c #000000 0` ×2
- `cnv 1 500 1 empty empty args: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 500 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 500 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 2 500 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 1 880 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `netreceive -u -b 5000`
- `loadbang` ×2
- `format b`
- `format fib`
- `4 0 0 0 - - - 0`
- `list split, f 29`
- `15 0 0 0 - - - 0`
- `netreceive -u -b 5005`
- `connect localhost 5005`
- `oscformat 1`
- `oscparse -n`
- `route 1 2`
- `12 0 0 0 - - - 0` ×2
- `set 2`
- `set 1`
- `4 5 horse 6`
- `3 0 0 0 - - - 0`
- `list trim`
- `18 0 0 0 - - - 0`
- `route cat`
- `5.5 6 7 squirrel`
- `format iiisii`
- `list weasel 6 7 rat`
- `print OSC-packet-1`
- `print OSC-packet-2`
- `oscformat -f b dog cat`
- `route dog`
- `set mouse ferret`
- `set wombat horse`
- `oscformat pig mule`
- `-1.1 1 2 donkey 4 5`

