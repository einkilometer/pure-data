# openpanel-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/openpanel-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/openpanel-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/openpanel-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 48 |
| Verbindungen | 12 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

see also:
directory
multiple files
- query for files or directories
A mode argument allow you to select a directory or multiple files. See below
file (default)
Start in a specified directory given as a symbol, f 31
bang -
open dialog window to choose file(s) or directory.
symbol -
- query for files or directories.
set starting directory and open dialog window., f 50
1) float - mode: 0 (file , default) , 1 (directory) , 2 (multiple files)., f 71
symbol - directory or file names., f 54
<= click
updated for Pd version 0.55-0
Starts in current patch's directory by default.
The "~" symbol expands to the home directory, f 22
You can use this object to feed file names to objects like [readsf~] , [soundfiler] , [array] , [text] and others.
When [openpanel] gets a "bang" , a file browser appears on the screen. By default , if you select a file , its name appears on the outlet.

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
└─▶ openpanel #0  (inlet 0: Bang)
    └─▶ symbolatom  (inlet 0: Symbol)
        └─▶ print openpanel  (inlet 0: beliebige Nachricht)

msg „symbol C:/“
└─▶ openpanel #0  (inlet 0: Bang)

bng #20
└─▶ openpanel #0  (inlet 0: Bang)

bng #21
└─▶ openpanel 1  (inlet 0: Bang)
    └─▶ print dir  (inlet 0: beliebige Nachricht)

bng #22
└─▶ openpanel 2  (inlet 0: Bang)
    └─▶ print multiple  (inlet 0: beliebige Nachricht)

bng #23
└─▶ openpanel 0  (inlet 0: Bang)
    └─▶ print file  (inlet 0: beliebige Nachricht)

msg „symbol ~“
└─▶ openpanel #0  (inlet 0: Bang)
```

## Objekte

- `openpanel` ×3
- `savepanel`
- `symbol /tmp`
- `symbol C:/`
- `openpanel 1`
- `openpanel 2`
- `openpanel 0`
- `60 0 0 0 - - - 0`
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENT: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 525 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×4
- `print file`
- `print dir`
- `print multiple`
- `print openpanel`
- `symbol ~`
- `soundfiler`
- `readsf~`

