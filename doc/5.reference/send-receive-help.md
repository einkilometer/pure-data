# send-receive-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/send-receive-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/send-receive-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/send-receive-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 155 |
| Verbindungen | 48 |
| Verschachtelungstiefe | 2 |
| Canvas-Ebenen | 6 |

## Beschreibung

see also:
- send messages without patch cords
- abbreviation
- receive messages without patch cords
- abbreviation
Since "\$0" only works inside objects , if you need to set a send name with it , you need to use something like a symbol object. It's also common to pass "\$0" from a float object to a message that works as a send. Click on the bangs below.
Note that "\$0" is also used in send/receive names in GUIs , array names and as well as variable names in value objects. In order to use the 'send' method from [float] , [int] and [list store] objects , you also need to pass the "\$0" value to the message., f 45
'\$0' - the patch ID number used to force locality in Pd - is widely used in send and receive names , especially in abstractions so each copy has local connections instead of global., f 67
- send messages without patch cords
- receive messages without patch cords
any message -
sends to the corresponding receive object , or any named object which name corresponds to the stored symbol. e.g: array , value , iemguis , directly to a named patch , etc..., f 50
NONE, f 49
symbol -
any message -
outputs the messages destined to its receive name., f 51
(if created without arguments)
1) symbol -
receive name symbol (default: empty symbol).
send symbol (if given , 2nd inlet is suppressed , default: empty symbol)., f 35
(if created without arguments)
symbol - sets the send name.
symbol - sets the receive name.
<= click
[send] sends messages to [receive] objects with the same name (set by the argument). They work across windows too., f 62
Open subpatch below to see how to deal with '\$0', f 27
Note that GUIs have built in send and receive names you can set via properties (right click and check it)., f 40
"receive x"
"send x"
send in GUIs can also send to value objects., f 22
"send z"
Interaction with other objects (check their help files):
The [value] object receives floats from [send] objects with the same name as its variable name. You can also use [send] to send messages to arrays with the same name.
The [receive] object can also get messages from [value] and the other objects below via their "send" messages. Note that [value] can also get these values from these objects (except [list store] because [value] can't deal with lists).
Message boxes also send messages if it starts with a semicolon:, f 32
The [send] and [receive] objects do interact with other objects in Pd. Open the subpatch below for details.
Note you can also use [send] and [receive] to communicate with Pd itself., f 43
For reference , check "pd-messages" in the "see also" section below , where such messages to Pd are documented (you'll also find documentation on how to communicate to a named patch window or a patch file in there)., f 55
A commonly used Pd messages is to turn DSP on and off!, f 21
The [receive] objects below respond to change in the DSP status., f 45
updated for Pd version 0.57
Without an argument , [send] is assigned to an empty symbol and sends to a [receive without] arguments as well , but it creates a right inlet to set the target via a "symbol" message. Similarly , [receive] wihtout an argument also creates an inlet to set it with a symbol., f 64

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

receive help-send1
└─▶ floatatom #8  (inlet 0: Wert)

receive help-send2
└─▶ floatatom #9  (inlet 0: Wert)

floatatom #5
└─▶ send help-send1 #1  (inlet 0: Nachricht)

floatatom #6
└─▶ send help-send1 #2  (inlet 0: Nachricht)

floatatom #7
└─▶ s help-send2  (inlet 0: Nachricht)

msg „symbol help-send1“ #12
└─▶ symbolatom  (inlet 0: Symbol)
    └─▶ s #34  (inlet 1)

msg „symbol help-send2“ #13
└─▶ symbolatom  (inlet 0: Symbol)

floatatom #14
└─▶ s #34  (inlet 0: Nachricht)

r pd-dsp-started
└─▶ bng #32  (inlet 0: beliebige Nachricht → Bang)

r help-send2
└─▶ floatatom #10  (inlet 0: Wert)

tgl
└─▶ msg „dsp \$1“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ s pd  (inlet 0: Nachricht)

r pd-dsp-stopped
└─▶ bng #40  (inlet 0: beliebige Nachricht → Bang)

msg „symbol help-send1“ #51
└─▶ r #50  (inlet 0)
    └─▶ floatatom #53  (inlet 0: Wert)

msg „symbol help-send2“ #52
└─▶ r #50  (inlet 0)
```

## Objekte

- `send` ×3
- `send help-send1` ×2
- `receive help-send1`
- `receive help-send2`
- `5 0 0 0 - - - 0` ×18
- `s` ×3
- `symbol help-send1` ×2
- `symbol help-send2` ×2
- `12 0 0 0 - - - 0`
- `send~`
- `r` ×3
- `receive` ×2
- `receive~`
- `send \$0-x`
- `receive \$0-x`
- `10 0 0 0 - - - 0` ×2
- `symbol \$0-y`
- `\; \$1-y 80`
- `receive \$0-y`
- `float \$0`
- `float 1.5` ×2
- `send \$1-x`
- `f \$0`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×9
- `value \$0-x`
- `send \$0-array`
- `sinesum 512 1`
- `5 0 0 0 - \$0-x - 0`
- `cnv 19 126 76 empty empty empty 20 12 0 12 #e0e0e0 #404040 0`
- `message`
- `pd-messages`
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 2 550 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENT: 8 12 0 13 #202020 #000000 0` ×2
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0` ×2
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 1 870 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `r pd-dsp-started`
- `s help-send2`
- `r help-send2`
- `s pd`
- `dsp \$1`
- `tgl 19 0 empty empty empty 0 -10 0 12 #dfdfdf #000000 #000000 0 1`
- `r pd-dsp-stopped`
- `\; help-send1 34 \; help-send2 67`
- `value y` ×2
- `send y` ×3
- `list store 1 2 3`
- `int 10`
- `send x` ×4
- `receive x`
- `5 0 0 0 - x z 0`
- `send array`
- `0 -1 0 1 0 -1 0 1, f 9`
- `value z`
- `hsl 162 19 0 127 0 0 empty empty empty -2 -10 0 12 #dfdfdf #000000 #000000 0 1`
- `cnv 19 98 48 empty empty empty 20 12 0 12 #e0e0e0 #404040 0`

