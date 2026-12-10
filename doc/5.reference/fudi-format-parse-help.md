# fudi-format-parse-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/fudi-format-parse-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/fudi-format-parse-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/fudi-format-parse-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 80 |
| Verbindungen | 27 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 4 |

## Beschreibung

see also:
updated for Pd version 0.48.0
- convert messages to FUDI packets
- parse FUDI packets into Pd messages
anything - any message to convert to a FUDI packet.
list - converted FUDI packet., f 42
'-u': switches to "UDP" mode, f 31
- parse FUDI packets into Pd messages
list - FUDI packet to convert to Pd messages.
anything - Pd messages., f 42
NONE
- convert messages into FUDI packets
<= click
The [fudiparse] object takes incoming lists of numbers , interpreting them as the bytes in a FUDI message (as received when sending Pd-messages via [netreceive -b]). The object can still parse the message if it doesn't contain the packet separator (as received when using [fudiformat -u])., f 55
FUDI messages with numbers and symbols., f 20
stop listening
UDP packets , binary output
listen on port 5000
send as UDP , binary
This example shows how to send FUDI messages via UDP with [netsend] and listen to them with [netreceive]. Nonetheless , note that [netsend]/[netreceive] have built-in FUDI capabilities without the '-b' flag. Hence , you should probably use [fudiformat]/[fudiparse] for more specific use cases where you want to manipulate the bytes of the message or use it with other low level network externals like "iemnet" and [comport]., f 107
<--------
Note that [fudiformat] and [fudiparse] also relate to [list fromsymbol] and [list tosymbol] , but it's more powerful as it deals with any kind of message , not only symbols., f 115
FUDI stands for "Fast Universal Digital Interface" and is a networking protocol used by Pd. The [fudiformat] object converts messages to the FUDI protocol so you can send them over the network. The converted message is a list of bytes ending with a packet separator (59 10). The '-u' flag switches to "UDP" mode and omits the packet separator making it suitable for sending FUDI messages over UDP (but you can also use the default format over UDP). See the description of the [fudiparse] object below., f 115
this window opens the html reference link via the [pdcontrol] object., f 25
For more details on "FUDI":
<-- Open HTML reference
<-- convert without the packet separator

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

msg „1 2 3 foo 5“
└─▶ fudiformat #6  (inlet 0: Nachricht)
    └─▶ listbox #9  (inlet 0: Liste)
        └─▶ fudiparse #16  (inlet 0: Text)
            └─▶ listbox #8  (inlet 0: Liste)

msg „list foo 1 2 3 5“
└─▶ fudiformat -u  (inlet 0: Nachricht)
    └─▶ listbox #9  (inlet 0: Liste)

bng
└─▶ Unterpatch #27  (inlet 0: je nach Inhalt)
```

## Objekte

- `oscformat`
- `fudiformat` ×3
- `1 2 3 foo 5`
- `fudiformat -u` ×2
- `14 0 0 0 - - - 0`
- `63 0 0 0 - - - 0`
- `fudiparse` ×4
- `cnv 5 500 5 empty empty INLET: 8 18 0 13 #202020 #000000 0` ×2
- `cnv 2 500 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0` ×2
- `cnv 5 500 5 empty empty empty 8 18 0 13 #202020 #000000 0` ×2
- `cnv 2 500 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0` ×2
- `cnv 1 500 1 empty empty flag: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 1 860 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `netsend`
- `list foo 1 2 3 5`
- `disconnect`
- `connect localhost 5000`
- `listen 5000`
- `listen 0`
- `list`
- `23 0 0 0 - - - 0`
- `71 0 0 0 - - - 0`
- `print FUDI-message`
- `print parse-output`
- `loadbang` ×2
- `5 0 0 0 - - - 0`
- `netsend -u -b`
- `netreceive -u -b`
- `foo \$1 5 weasel 6 7`
- `t l l`
- `list tosymbol`
- `list fromsymbol`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000`
- `inlet`
- `pdcontrol` ×2
- `dir`
- `browse \$1/../8.topics/fudi.htm`

