# select-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/select-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/select-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/select-help.pd.txt#L1>

_75 Objekte · 33 Verbindungen · Tiefe 1 · 2 Canvas-Ebene(n)_

## Beschreibung

see also:
- compare numbers or symbols
updated for Pd version 0.33
- abbreviation
You can also give several arguments. You get an outlet for each test value and finally an outlet for values which match none of them. In this case you don't get inlets to change the test values., f 40
- compare numbers or symbols
bang -
when the input matches an argument that corresponds to the outlet., f 51
(depends on the number of arguments)
float/symbol -
when input doesn't match the arguments , it is passed here., f 52
1) list - of floats or symbols to match to (default 0).
float - float input to compare to arguments.
symbol - symbol input to compare to arguments.
float -
symbol -
replaces single symbol argument (if given)., f 47
replaces single float argument (if given)., f 47
(only created if a single argument is given)
<= click
<= change argument
In its simplest form shown below , [select] checks its input against the constant "6". If they match , the first outlet gives "bang" and otherwise the input is copied to the second outlet. If [select] is used with a single argument , a second inlet allows you to change the test value., f 73
[select] can also be used to sort symbols , but it cannot mix floats and symbols:, f 42

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „6“ #1
└─▶ floatatom #3  (inlet 0: Wert)
    └─▶ select 6, f 13  (inlet 1)
        ├─▶ bng #27  (inlet 0: beliebige Nachricht → Bang)
        └─▶ floatatom #26  (inlet 0: Wert)
            └─▶ print unselected  (inlet 0: beliebige Nachricht)

msg „234“ #2
└─▶ floatatom #3  (inlet 0: Wert)

msg „1“
└─▶ floatatom #0  (inlet 0: Wert)
    └─▶ select 23 54 1, f 16  (inlet 0: Wert oder Symbol)
        ├─▶ bng #46  (inlet 0: beliebige Nachricht → Bang)
        ├─▶ bng #47  (inlet 0: beliebige Nachricht → Bang)
        ├─▶ bng #48  (inlet 0: beliebige Nachricht → Bang)
        └─▶ floatatom #28  (inlet 0: Wert)

msg „54“
└─▶ floatatom #0  (inlet 0: Wert)

msg „23“
└─▶ floatatom #0  (inlet 0: Wert)

msg „234“ #7
└─▶ floatatom #0  (inlet 0: Wert)

msg „6“ #8
└─▶ floatatom #11  (inlet 0: Wert)
    └─▶ select 6, f 13  (inlet 0: Wert oder Symbol)

msg „234“ #10
└─▶ floatatom #11  (inlet 0: Wert)

msg „symbol cort“ #14
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

