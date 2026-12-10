# symbol-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/symbol-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/symbol-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/symbol-help.pd.txt#L1>

_52 Objekte · 12 Verbindungen · Tiefe 1 · 2 Canvas-Ebene(n)_

## Beschreibung

creation argument initializes the value, f 21
output the value
set and output the value
set the value
any other message is 'converted'
Note you can also use backslashes to escape spaces and other special characters (comma , semicolons , dollar signs and backslash)., f 50
- store a symbol (i.e. , string)
see also:
updated for Pd version 0.52
symbol -
anything -
- store a symbol (i.e. , string).
bang - output the stored symbol., f 49
symbol - the stored symbol., f 49
symbol - stores the symbol (no output)., f 49
converts to symbol , stores it and outputs it.
stores the symbol received and outputs it.
1) symbol - initially stored symbol (default: empty symbol).
<= click
The [symbol] object stores a symbol , Pd's data type for handling fixed strings (often filenames , array names , send/receive names or the names of other objects in pd).
NOTE: unlike [float] , [int] , [value] , [list store] and [pointer] , there's no "send" message to forward to another object -- that would conflict with the function of converting arbitrary messages to symbols., f 86
ALSO NOTE: You can't convert floats to symbol with [symbol] , but if you need it you can use [makefilename] , which is a powerful symbol formatter., f 86

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „symbol bar“
└─▶ symbol foo  (inlet 0: Symbol)
    └─▶ symbolatom #5  (inlet 0: Symbol)
        └─▶ print #15  (inlet 0: beliebige Nachricht)

symbolatom #7
└─▶ symbol foo  (inlet 1)

msg „zorglub“
└─▶ symbol foo  (inlet 0: Symbol)

symbolatom #11
└─▶ symbol cis boom bah  (inlet 1)
    └─▶ symbolatom #10  (inlet 0: Symbol)
        └─▶ print #16  (inlet 0: beliebige Nachricht)

msg „symbol hey\\,\\ stop“
└─▶ symbol cis boom bah  (inlet 0: Symbol)

bng #14
└─▶ symbol cis boom bah  (inlet 0: Symbol)

msg „hi there“
└─▶ symbol cis boom bah  (inlet 0: Symbol)

bng #32
└─▶ symbol foo  (inlet 0: Symbol)
```

