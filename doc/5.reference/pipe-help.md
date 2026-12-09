# pipe-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/pipe-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/pipe-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/pipe-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 83 |
| Verbindungen | 34 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

see also:
numbers to store and output later
delayed output
set delay time
updated for Pd version 0.33
- message "delay line"
a single float creation argument initializes delay time (0 by default), f 37
bang outputs the last received message after the delay time, f 30
delay time
set delay time
The [pipe] object stores a sequence of messages and outputs them after a specified delay time in milliseconds. The output is scheduled when storing the incoming message. Thus changing the delay time doesn't affect the messages that are already scheduled., f 58
You can specify the data type with a first argument (which is a float by default). A symbol argument "s" , "f" , or "p" specifies a "symbol" , "float" (number) , or pointer type (untested). The delay time comes then as the last argument.
You can specify compound messages (lists) by adding more than one argument. Again , the delay time comes as the last argument and is also changed by the last inlet., f 42
A list input is possible in this example as Pd can distribute its elements to the inlets., f 42
- message "delay line".
bang - sends the last received data after the delay time.
flush - sends the scheduled messages immediately.
clear - forget all scheduled messages.
float - set the delay time in ms., f 49
'number of inlets depends on creation arguments)
1) list -
2) float - sets delay time in ms (default 0).
- (number of inlets depends on creation arguments)
float - float input to delay (if type is a float)., f 54
symbol - symbol input to delay (if type is a symbol)., f 55
pointer - pointer input to delay (if type is a pointer).
(optional) symbols sets 'n' number of inlets , outlets and type: f default , s and p - floats set float type and initial value (default 0)., f 49
float - float delayed output (if type is a float)., f 54
symbol - symbol delayed output (if type is a symbol)., f 55
pointer - pointer delayed output (if type is a pointer).
<= click
output all scheduled messages immediately
forget all scheduled messages
A float value can be used to set a float type and also initialize its value. In the example below you can test the initialized values with the bang message. Also note that a list gets spread over inlets as usual in Pd., f 43

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „flush“
└─▶ pipe 2000  (inlet 0: Wert (heiß))
    └─▶ floatatom #47  (inlet 0: Wert)
        └─▶ print pipe  (inlet 0: beliebige Nachricht)

msg „clear“
└─▶ pipe 2000  (inlet 0: Wert (heiß))
    └─▶ floatatom #47  (inlet 0: Wert)  … bereits oben

bng #16
└─▶ pipe 2000  (inlet 0: Wert (heiß))
    └─▶ floatatom #47  (inlet 0: Wert)  … bereits oben

msg „symbol ahoy“
└─▶ pipe s 1000, f 20  (inlet 0: Wert (heiß))
    └─▶ symbolatom #17  (inlet 0: Symbol)
        └─▶ print  (inlet 0: beliebige Nachricht)

msg „symbol cheers“
└─▶ pipe s 1000, f 20  (inlet 0: Wert (heiß))
    └─▶ symbolatom #17  (inlet 0: Symbol)  … bereits oben

floatatom #28
└─▶ pipe f f s 1000, f 19  (inlet 3)
    ├─▶ floatatom #42  (inlet 0: Wert)
    ├─▶ floatatom #43  (inlet 0: Wert)
    └─▶ symbolatom #27  (inlet 0: Symbol)

floatatom #30
└─▶ pipe s 1000, f 20  (inlet 1: Verzögerung in ms)
    └─▶ symbolatom #17  (inlet 0: Symbol)  … bereits oben

msg „50 70 hey“
└─▶ pipe f f s 1000, f 19  (inlet 0: Wert (heiß))
    ├─▶ floatatom #42  (inlet 0: Wert)  … bereits oben
    ├─▶ floatatom #43  (inlet 0: Wert)  … bereits oben
    └─▶ symbolatom #27  (inlet 0: Symbol)  … bereits oben

floatatom #39
└─▶ pipe 2000  (inlet 1: Verzögerung in ms)
    └─▶ floatatom #47  (inlet 0: Wert)  … bereits oben

floatatom #40
└─▶ pipe 2000  (inlet 0: Wert (heiß))
    └─▶ floatatom #47  (inlet 0: Wert)  … bereits oben

floatatom #41
└─▶ t f f b, f 12  (inlet 0: Wert)
    ├─▶ pipe f f s 1000, f 19  (inlet 0: Wert (heiß))
    │   ├─▶ floatatom #42  (inlet 0: Wert)  … bereits oben
    │   ├─▶ floatatom #43  (inlet 0: Wert)  … bereits oben
    │   └─▶ symbolatom #27  (inlet 0: Symbol)  … bereits oben
    ├─▶ + 1 #26  (inlet 0: Wert (heiß))
    │   └─▶ pipe f f s 1000, f 19  (inlet 1: Verzögerung in ms)
    │       ├─▶ floatatom #42  (inlet 0: Wert)  … bereits oben
    │       ├─▶ floatatom #43  (inlet 0: Wert)  … bereits oben
    │       └─▶ symbolatom #27  (inlet 0: Symbol)  … bereits oben
    └─▶ msg „symbol stop“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ pipe f f s 1000, f 19  (inlet 2)
            ├─▶ floatatom #42  (inlet 0: Wert)  … bereits oben
            ├─▶ floatatom #43  (inlet 0: Wert)  … bereits oben
            └─▶ symbolatom #27  (inlet 0: Symbol)  … bereits oben

floatatom #48
└─▶ t f f f  (inlet 0: Wert)
    ├─▶ pipe 5 6 7 1000  (inlet 0: Wert (heiß))
    │   ├─▶ floatatom #44  (inlet 0: Wert)
    │   ├─▶ floatatom #45  (inlet 0: Wert)
    │   └─▶ floatatom #46  (inlet 0: Wert)
    ├─▶ + 1 #1  (inlet 0: Wert (heiß))
    │   └─▶ pipe 5 6 7 1000  (inlet 1: Verzögerung in ms)
    │       ├─▶ floatatom #44  (inlet 0: Wert)  … bereits oben
    │       ├─▶ floatatom #45  (inlet 0: Wert)  … bereits oben
    │       └─▶ floatatom #46  (inlet 0: Wert)  … bereits oben
    └─▶ + 2  (inlet 0: Wert (heiß))
        └─▶ pipe 5 6 7 1000  (inlet 2)
            ├─▶ floatatom #44  (inlet 0: Wert)  … bereits oben
            ├─▶ floatatom #45  (inlet 0: Wert)  … bereits oben
            └─▶ floatatom #46  (inlet 0: Wert)  … bereits oben

bng #55
└─▶ pipe 5 6 7 1000  (inlet 0: Wert (heiß))
    ├─▶ floatatom #44  (inlet 0: Wert)  … bereits oben
    ├─▶ floatatom #45  (inlet 0: Wert)  … bereits oben
```

_(Darstellung gekürzt — der Patch hat mehr als 90 Kanten)_

## Objekte

- `t f f f`
- `+ 1` ×2
- `+ 2`
- `pipe 2000`
- `flush`
- `clear`
- `delay`
- `timer`
- `pipe` ×2
- `print pipe`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×2
- `13 0 0 0 - - - 0`
- `symbol ahoy`
- `symbol cheers`
- `print`
- `pipe 5 6 7 1000`
- `t f f b, f 12`
- `symbol stop`
- `10 0 0 0 - - - 0`
- `5 0 0 0 - - - 0` ×12
- `pipe s 1000, f 20`
- `pipe f f s 1000, f 19`
- `50 70 hey`
- `cnv 1 780 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty rightmost: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 550 1 empty empty n: 8 12 0 13 #7c7c7c #000000 0` ×2
- `2 3 4`

