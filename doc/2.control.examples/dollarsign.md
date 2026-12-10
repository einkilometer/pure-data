# dollarsign

Pure Data documentation (doc) / 2.control.examples · `External / Abstraktion`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/2.control.examples/dollarsign.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/2.control.examples/dollarsign.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/2.control.examples/dollarsign.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 24 |
| Verbindungen | 10 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

This is an abstraction used in example 13 , "locality".
If you're using a message as a send , as in the initialization of an abstraction , you need to get the value of "\$0" from an object like float , because it doesn't get expanded to an unique ID number in messages, f 48
The [send] objects above get named "one-a" and "one-b" , for instance depending on the argument. The window title bar tells you the creation arguments in parenthesis for this particular instance., f 75
You can use this to make an abstraction send values to a specific [receive] in the parent patch. Alternatively , you can make internal local connections as shown below with "\$1-c" , whereas the middle boxes get crosstalk between the windows. "\$0" is a counter , where every patch gets its own value (a unique ID number). Therefore , boxes at right with "\$0" also get unique names., f 75
<-- click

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

inlet #0
└─▶ s \$1-a  (inlet 0: Nachricht)

inlet #3
└─▶ s \$1-b  (inlet 0: Nachricht)

r \$1-c
└─▶ floatatom #7  (inlet 0: Wert)

floatatom #6
└─▶ s \$1-c  (inlet 0: Nachricht)

r here's-what-happens-if-you-dont
└─▶ floatatom #10  (inlet 0: Wert)

floatatom #11
└─▶ s here's-what-happens-if-you-dont  (inlet 0: Nachricht)

floatatom #12
└─▶ s \$0-d  (inlet 0: Nachricht)

r \$0-d
└─▶ floatatom #13  (inlet 0: Wert)

bng
└─▶ float \$0  (inlet 0: setzen und ausgeben (heiß))
    └─▶ msg „; \$1-d 10“  (inlet 0: Bang löst Ausgabe aus)
```

## Objekte

- `inlet` ×2
- `s \$1-a`
- `s \$1-b`
- `s \$1-c`
- `r \$1-c`
- `5 0 0 0 - - - 0` ×6
- `s here's-what-happens-if-you-dont`
- `r here's-what-happens-if-you-dont`
- `s \$0-d`
- `r \$0-d`
- `float \$0`
- `\; \$1-d 10`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000`

