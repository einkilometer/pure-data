# trace-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/trace-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/trace-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/trace-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 39 |
| Verbindungen | 12 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

- message tracing for debugging control flow in patches
Note: this slows message passing down , so don't turn it on unless you want to use it., f 32
updated for Pd version 0.52
<= set number of messages to trace, f 17
First enable tracing with a message to Pd:, f 21
- message tracing for debugging control flow in patches.
anything - any message to be traced from this point on., f 62
NONE, f 15
float - arms the object for the given number of messages.
anything - bypasses the input message further down the chain., f 62
<= click
Second , send a number greater than zero to the right inlet of trace to arm it. This number sets the number of following messages that will be traced (that is , it's a counter.) Once it receives that many messages , the object is unarmed again., f 91
When 'set-tracing' is on and the object is armed , [trace] prints in the Pd window the message it receives and also outputs the messages all the other objects further down in the chain send. You can control-click on the printout to select in the patch the object that caused the message. Once this is done , trace also prints a backtrace of messages leading up to the one that has set it off., f 98
Now the next message (or messages) [trace] gets on its left inlet is forwarded to its output with tracing turned on., f 42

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

tgl
└─▶ msg „; pd set-tracing \$1“  (inlet 0: Bang löst Ausgabe aus)

msg „1“ #12
└─▶ floatatom #14  (inlet 0: Wert)
    └─▶ trace #0  (inlet 1)
        └─▶ + 3  (inlet 0: Wert (heiß))
            └─▶ floatatom #7  (inlet 0: Wert)
                └─▶ bng #11  (inlet 0: beliebige Nachricht → Bang)

msg „2“
└─▶ floatatom #14  (inlet 0: Wert)

msg „5 , 8“
└─▶ floatatom #15  (inlet 0: Wert)
    └─▶ trace #0  (inlet 0: beliebige Nachricht)

bng #26
└─▶ msg „1“ #2  (inlet 0: Bang löst Ausgabe aus)
    └─▶ + 2  (inlet 0: Wert (heiß))
        └─▶ floatatom #15  (inlet 0: Wert)
```

## Objekte

- `trace` ×3
- `1` ×2
- `+ 2`
- `+ 3`
- `\; pd set-tracing \$1`
- `tgl 19 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000 0 1`
- `5 0 0 0 - - - 0`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×2
- `2`
- `3 0 0 0 - - - 0` ×2
- `cnv 1 725 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0`
- `5 \, 8`

