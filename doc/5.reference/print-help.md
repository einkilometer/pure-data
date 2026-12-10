# print-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/print-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/print-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/print-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 45 |
| Verbindungen | 10 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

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

## Objekte

- `walk the dog`
- `print` ×3
- `print -n`
- `5 0 0 0 - - - 0` ×2
- `print~`
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty flags: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 1 550 1 empty empty args: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 520 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000`
- `print user prefix`
- `list`
- `list x`
- `list a b c`
- `float 5`
- `list 3 5`
- `list 4`
- `message`

