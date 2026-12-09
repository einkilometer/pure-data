# route-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/route-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/route-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/route-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 159 |
| Verbindungen | 95 |
| Verschachtelungstiefe | 3 |
| Canvas-Ebenen | 5 |

## Beschreibung

numeric arguments:
symbolic arguments:
updated for Pd version 0.43
- trim first element and route messages according to it
not a special selector
Note that [list trim] also trims the symbol selector., f 32
[route] also deals with pointers , see:, f 12
[route] outputs bangs when matching messages that have no further elements. This case is quite similar to [select], f 30
Numbers in Pd are always given a 'float' selector. Similarly , lists that start with floats are given the 'list' selector. These are implicit selectors and they stick to the message even if you can't see it. This means that if you use [route] with 'float' and 'list' in these cases , you can route according to the message type , but the selectors are kept implicitly., f 50
On the other hand , a "list a b c" message gets its list selector trimmed when passed through [route list] - as in the usual behaviour of the object. The exception and inconsistency is with 'symbol' messages , where the symbol selector is kept when it shouldn't. This is a known bug that's been here forever and just won't be fixed anymore., f 56
Note that if you want to route according to the first element of a list message , you need to first trim its selector with [list trim]., f 56
special handling of 0/1-element lists, f 19
The [route] object can also route a pointer or a list of pointers. A pointer can be the location of a Data Structure scalar somewhere or the head of a Data Structure list. To know more about Data Structures , how to handle pointers and see examples , please refer to the 4.Data.Structure section of the Pd's tutorials., f 70
You should use the "pointer" argument to route pointers , and in this case [route] does indeed expect a pointer data type and nothing else. The 'pointer' selector is not removed in this case., f 65
In the case of a list of pointers , the "list" argument should be given , and this is another case where the 'list' selector is not trimmed!, f 65
<-- open first example of the 4.data.structures section
symbol selector
The bang message can also be used as a symbol argument for [route] and it matches to a bang input. Below we route messages according to its type. Note that we have a [list] object to give the 'list' selector back in the case of list messages that start with a symbol. Also beware of special handling of 0/1-element lists ('list' becomes a bang , and one element lists become float or symbol). Note also that you can still use other symbols to route other messages (as with 'pure' below)., f 66
see also:
In the case of messages that start with a symbol , the first element is also known as the 'selector' of the message. Hence , [route] trims the selector of the message when it matches one of its symbol arguments., f 62
If no argument is given , [route] loads a float argument of 0 and creates a second inlet so you can change the argument value (to another float). In the same way , a single symbol argument adds an inlet that expects a symbol message to change the argument., f 59
(depends on the number of arguments)
when input doesn't match the arguments , it is passed here., f 59
- trim first element and route messages according to it.
anything - any message to route according to the first element., f 63
anything - routed message with the first element trimmed., f 63
anything -
float -
symbol -
replaces single symbol argument (if given)., f 47
replaces single float argument (if given)., f 47
1) list - of floats or symbols to route to (default 0).
(only created if a single argument is given)
<= click
The [route] object checks a message's first element against its arguments , which may be numbers or symbols (but not a mixture of the two). If a match is found , the rest of the message appears on the corresponding outlet. If there's no match , the message is repeated to the last "rejection" outlet. The number of outlets is the number of arguments plus one., f 74
There are exceptions though when we're dealing with special selectors that Pd deals with , namely: list , float , symbol and bang. One byproduct of [route] is that it can also be used to route messages according to these types. Open the subpatch below for details, f 62

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „234 345 456“
└─▶ route 23 54 1, f 34  (inlet 0: Liste)
    ├─▶ listbox #37  (inlet 0: Liste)
    │   └─▶ print x1  (inlet 0: beliebige Nachricht)
    ├─▶ floatatom #38  (inlet 0: Wert)
    │   └─▶ print x2  (inlet 0: beliebige Nachricht)
    ├─▶ list #39  (inlet 0: beliebige Nachricht)
    │   └─▶ listbox #40  (inlet 0: Liste)
    ├─▶ print x3  (inlet 0: beliebige Nachricht)
    ├─▶ print rejected #23  (inlet 0: beliebige Nachricht)
    └─▶ list #41  (inlet 0: beliebige Nachricht)
        └─▶ listbox #42  (inlet 0: Liste)

msg „23 34 45“
└─▶ route 23 54 1, f 34  (inlet 0: Liste)
    ├─▶ listbox #37  (inlet 0: Liste)  … bereits oben
    ├─▶ floatatom #38  (inlet 0: Wert)  … bereits oben
    ├─▶ list #39  (inlet 0: beliebige Nachricht)  … bereits oben
    ├─▶ print x3  (inlet 0: beliebige Nachricht)  … bereits oben
    ├─▶ print rejected #23  (inlet 0: beliebige Nachricht)  … bereits oben
    └─▶ list #41  (inlet 0: beliebige Nachricht)  … bereits oben

msg „54 43“
└─▶ route 23 54 1, f 34  (inlet 0: Liste)
    ├─▶ listbox #37  (inlet 0: Liste)  … bereits oben
    ├─▶ floatatom #38  (inlet 0: Wert)  … bereits oben
    ├─▶ list #39  (inlet 0: beliebige Nachricht)  … bereits oben
    ├─▶ print x3  (inlet 0: beliebige Nachricht)  … bereits oben
    ├─▶ print rejected #23  (inlet 0: beliebige Nachricht)  … bereits oben
    └─▶ list #41  (inlet 0: beliebige Nachricht)  … bereits oben

msg „1 foo bar“
└─▶ route 23 54 1, f 34  (inlet 0: Liste)
    ├─▶ listbox #37  (inlet 0: Liste)  … bereits oben
    ├─▶ floatatom #38  (inlet 0: Wert)  … bereits oben
    ├─▶ list #39  (inlet 0: beliebige Nachricht)  … bereits oben
    ├─▶ print x3  (inlet 0: beliebige Nachricht)  … bereits oben
    ├─▶ print rejected #23  (inlet 0: beliebige Nachricht)  … bereits oben
    └─▶ list #41  (inlet 0: beliebige Nachricht)  … bereits oben

msg „impeach ringo starr“
└─▶ route big apple, f 27  (inlet 0: Liste)
    ├─▶ print y1  (inlet 0: beliebige Nachricht)
    ├─▶ list #43  (inlet 0: beliebige Nachricht)
    │   └─▶ listbox #44  (inlet 0: Liste)
    ├─▶ print y2  (inlet 0: beliebige Nachricht)
    ├─▶ list #45  (inlet 0: beliebige Nachricht)
    │   └─▶ listbox #46  (inlet 0: Liste)
    ├─▶ print rejected #24  (inlet 0: beliebige Nachricht)
    └─▶ list #47  (inlet 0: beliebige Nachricht)
        └─▶ listbox #48  (inlet 0: Liste)

msg „apple pie“
└─▶ route big apple, f 27  (inlet 0: Liste)
    ├─▶ print y1  (inlet 0: beliebige Nachricht)  … bereits oben
    ├─▶ list #43  (inlet 0: beliebige Nachricht)  … bereits oben
    ├─▶ print y2  (inlet 0: beliebige Nachricht)  … bereits oben
    ├─▶ list #45  (inlet 0: beliebige Nachricht)  … bereits oben
    ├─▶ print rejected #24  (inlet 0: beliebige Nachricht)  … bereits oben
    └─▶ list #47  (inlet 0: beliebige Nachricht)  … bereits oben

msg „1 2 3“ #11
└─▶ route big apple, f 27  (inlet 0: Liste)
    ├─▶ print y1  (inlet 0: beliebige Nachricht)  … bereits oben
    ├─▶ list #43  (inlet 0: beliebige Nachricht)  … bereits oben
    ├─▶ print y2  (inlet 0: beliebige Nachricht)  … bereits oben
    ├─▶ list #45  (inlet 0: beliebige Nachricht)  … bereits oben
    ├─▶ print rejected #24  (inlet 0: beliebige Nachricht)  … bereits oben
    └─▶ list #47  (inlet 0: beliebige Nachricht)  … bereits oben

msg „big apple pie“
└─▶ route big apple, f 27  (inlet 0: Liste)
    ├─▶ print y1  (inlet 0: beliebige Nachricht)  … bereits oben
    ├─▶ list #43  (inlet 0: beliebige Nachricht)  … bereits oben
    ├─▶ print y2  (inlet 0: beliebige Nachricht)  … bereits oben
    ├─▶ list #45  (inlet 0: beliebige Nachricht)  … bereits oben
    ├─▶ print rejected #24  (inlet 0: beliebige Nachricht)  … bereits oben
    └─▶ list #47  (inlet 0: beliebige Nachricht)  … bereits oben

msg „walk the dog“
└─▶ route 23 54 1, f 34  (inlet 0: Liste)
    ├─▶ listbox #37  (inlet 0: Liste)  … bereits oben
    ├─▶ floatatom #38  (inlet 0: Wert)  … bereits oben
    ├─▶ list #39  (inlet 0: beliebige Nachricht)  … bereits oben
```

_(Darstellung gekürzt — der Patch hat mehr als 90 Kanten)_

## Objekte

- `print x1`
- `print x2`
- `print x3`
- `route 23 54 1, f 34`
- `234 345 456`
- `23 34 45`
- `54 43`
- `1 foo bar`
- `impeach ringo starr`
- `route big apple, f 27`
- `apple pie`
- `1 2 3` ×3
- `big apple pie`
- `walk the dog`
- `print y1`
- `print y2`
- `route` ×2
- `5 0 0 0 - - - 0` ×5
- `4 5 6`
- `print rejected` ×2
- `route hi, f 10`
- `hi there`
- `see ya`
- `6 0 0 0 - - - 0`
- `symbol see`
- `print s1`
- `print s2`
- `5`
- `symbol pie` ×2
- `list a b c`
- `route list symbol`
- `print route-list`
- `print route-float`
- `route float list`
- `symbol zorglub`
- `print untrimmed`
- `print trimmed`
- `list` ×8
- `list x y z`
- `pie`
- `route list float symbol bang pure, f 56`
- `pure data`
- `route a b`
- `list trim` ×2
- `list b 52`
- `list a 3`
- `3 0 0 0 - - - 0` ×2
- `route pie`
- `route 12`
- `12`
- `20 0 0 0 - - - 0` ×3
- `1 2 3 4 5 6 7`
- `8 0 0 0 - - - 0` ×5
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×2
- `symbol` ×2
- `print [route 12]`
- `print [route pie]`
- `list apple`
- `list 1`
- `print list, f 5`
- `print float, f 5`
- `print symbol, f 6`
- `print bang, f 5`
- `print non-special, f 12`
- `bng 17 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000`
- `inlet`
- `pdcontrol`
- `dir`
- `\; pd open 01.introduction.pd \$1/../4.data.structures`
- `select`
- `14 0 0 0 - - - 0`
- `10 0 0 0 - - - 0` ×3
- `print f1`
- `print f2`
- `7 0 0 0 - - - 0` ×3
- `symbol hi`
- `cnv 1 1020 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`

_… 8 weitere Objekt-Typen (siehe Rohtext/txt)_

