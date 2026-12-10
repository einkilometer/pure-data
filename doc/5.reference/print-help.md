# print-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/print-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/print-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/print-help.pd.txt#L1>

_45 Objekte · 10 Verbindungen · Tiefe 1 · 2 Canvas-Ebene(n)_

## Beschreibung

- print messages to terminal window
see also:
updated for Pd version 0.52
With the special "-n" flag the default "print:" prefix is suppressed:, f 38
You can also do command/control + click on the terminal window and the corresponding [print] object will be selected in your patch., f 68
NONE, f 54
anything - any message to print into the terminal window.
- print messages to terminal window
1) anything -
'-n': suppresses the default 'print:' prefix.
message to distinct one [print] from another (default 'print:')., f 44
<= click
[print] prints out the messages it receives on the "terminal window" that Pd is run from. If no argument is given , the message has a "print:" prefix. Any message as an argument is used as the prefix instead (so you can differentiate between different printouts)., f 68
becomes a bang
becomes a symbol
selector ignored, f 8
Note that [print] also handles pointer , but just prints "(pointer)" to generically refer to any pointer (for an example , check the help file of the [pointer] object)., f 69
same as a float
In Pd , a list with no elements is the same as a 'bang' , whereas a list with a single symbol is the same as a symbol message and lists with single numbers are the same as float. This is clear in [print]. The "list" and "float" selector is implicit when such messages start with a float , so [print] ignores them., f 69

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „walk the dog“
└─▶ print #16  (inlet 0: beliebige Nachricht)

floatatom #3
└─▶ print -n  (inlet 0: beliebige Nachricht)

bng
└─▶ print #16  (inlet 0: beliebige Nachricht)

msg „list“
└─▶ print user prefix  (inlet 0: beliebige Nachricht)

msg „list x“
└─▶ print user prefix  (inlet 0: beliebige Nachricht)

msg „list a b c“
└─▶ print #16  (inlet 0: beliebige Nachricht)

msg „float 5“
└─▶ print user prefix  (inlet 0: beliebige Nachricht)

msg „list 3 5“
└─▶ print user prefix  (inlet 0: beliebige Nachricht)

floatatom #27
└─▶ print #16  (inlet 0: beliebige Nachricht)

msg „list 4“
└─▶ print user prefix  (inlet 0: beliebige Nachricht)
```

