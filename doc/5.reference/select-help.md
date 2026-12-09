# select-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/select-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/select-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/select-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 75 |
| Verbindungen | 33 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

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
    └─▶ select 6, f 13  (inlet 1)  … bereits oben

msg „1“
└─▶ floatatom #0  (inlet 0: Wert)
    └─▶ select 23 54 1, f 16  (inlet 0: Wert oder Symbol)
        ├─▶ bng #46  (inlet 0: beliebige Nachricht → Bang)
        ├─▶ bng #47  (inlet 0: beliebige Nachricht → Bang)
        ├─▶ bng #48  (inlet 0: beliebige Nachricht → Bang)
        └─▶ floatatom #28  (inlet 0: Wert)

msg „54“
└─▶ floatatom #0  (inlet 0: Wert)
    └─▶ select 23 54 1, f 16  (inlet 0: Wert oder Symbol)  … bereits oben

msg „23“
└─▶ floatatom #0  (inlet 0: Wert)
    └─▶ select 23 54 1, f 16  (inlet 0: Wert oder Symbol)  … bereits oben

msg „234“ #7
└─▶ floatatom #0  (inlet 0: Wert)
    └─▶ select 23 54 1, f 16  (inlet 0: Wert oder Symbol)  … bereits oben

msg „6“ #8
└─▶ floatatom #11  (inlet 0: Wert)
    └─▶ select 6, f 13  (inlet 0: Wert oder Symbol)
        ├─▶ bng #27  (inlet 0: beliebige Nachricht → Bang)  … bereits oben
        └─▶ floatatom #26  (inlet 0: Wert)  … bereits oben

msg „234“ #10
└─▶ floatatom #11  (inlet 0: Wert)
    └─▶ select 6, f 13  (inlet 0: Wert oder Symbol)  … bereits oben

msg „symbol cort“ #14
└─▶ symbolatom #29  (inlet 0: Symbol)
    └─▶ select cort, f 14  (inlet 0: Wert oder Symbol)
        ├─▶ bng #51  (inlet 0: beliebige Nachricht → Bang)
        └─▶ symbolatom #30  (inlet 0: Symbol)

msg „symbol zack“ #15
└─▶ symbolatom #29  (inlet 0: Symbol)
    └─▶ select cort, f 14  (inlet 0: Wert oder Symbol)  … bereits oben

msg „symbol cort“ #16
└─▶ symbolatom #33  (inlet 0: Symbol)
    └─▶ select cort, f 14  (inlet 1)
        ├─▶ bng #51  (inlet 0: beliebige Nachricht → Bang)  … bereits oben
        └─▶ symbolatom #30  (inlet 0: Symbol)  … bereits oben

msg „symbol zack“ #17
└─▶ symbolatom #33  (inlet 0: Symbol)
    └─▶ select cort, f 14  (inlet 1)  … bereits oben

msg „symbol cort“ #34
└─▶ symbolatom #37  (inlet 0: Symbol)
    └─▶ select cort zack, f 22  (inlet 0: Wert oder Symbol)
        ├─▶ bng #49  (inlet 0: beliebige Nachricht → Bang)
        ├─▶ bng #50  (inlet 0: beliebige Nachricht → Bang)
        └─▶ symbolatom #31  (inlet 0: Symbol)

msg „symbol zack“ #35
└─▶ symbolatom #37  (inlet 0: Symbol)
    └─▶ select cort zack, f 22  (inlet 0: Wert oder Symbol)  … bereits oben

msg „symbol bill“
└─▶ symbolatom #37  (inlet 0: Symbol)
    └─▶ select cort zack, f 22  (inlet 0: Wert oder Symbol)  … bereits oben
```

## Objekte

- `5 0 0 0 - - - 0` ×5
- `6` ×2
- `234` ×3
- `1`
- `54`
- `23`
- `select 6, f 13`
- `select 23 54 1, f 16`
- `sel`
- `symbol cort` ×3
- `symbol zack` ×3
- `select cort, f 14`
- `select cort zack, f 22`
- `route`
- `select` ×2
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×7
- `10 0 0 0 - - - 0` ×5
- `symbol bill`
- `cnv 1 550 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 550 1 empty empty n: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 550 1 empty empty rightmost: 8 12 0 13 #7c7c7c #000000 0`
- `print unselected`

