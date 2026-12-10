# savepanel-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/savepanel-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/savepanel-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/savepanel-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 35 |
| Verbindungen | 6 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

see also:
- query you for the name of a file to create
bang -
symbol -
- query you for the name of a file to create.
open dialog window to choose a file name to save to.
NONE, f 45
symbol - file name., f 54
set starting directory and open dialog window., f 50
<= click
Starts dialog in specified directory, f 19
updated for Pd version 0.55-0
Start in home directory
Open "save as" dialog in current patch's directory
When [savepanel] gets a "bang" a "Save As" file browser appears on the screen. You then to specify a filename , and a symbol with the full patch is sent to the outlet., f 73
You can use this object for setting a filename to objects like [soundfiler] , [writesf~] and others.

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

msg „symbol /tmp“
└─▶ savepanel #2  (inlet 0: Bang)
    └─▶ symbolatom  (inlet 0: Symbol)
        └─▶ print  (inlet 0: beliebige Nachricht)

msg „symbol ../“
└─▶ savepanel #2  (inlet 0: Bang)

bng
└─▶ savepanel #2  (inlet 0: Bang)

msg „symbol ~“
└─▶ savepanel #2  (inlet 0: Bang)
```

## Objekte

- `print`
- `savepanel` ×3
- `openpanel`
- `symbol /tmp`
- `symbol ../`
- `75 0 0 0 - - - 0`
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENT: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 625 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000`
- `symbol ~`
- `writesf~`
- `soundfiler`

