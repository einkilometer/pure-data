# pdcontrol-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/pdcontrol-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/pdcontrol-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/pdcontrol-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 56 |
| Verbindungen | 14 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 4 |

## Beschreibung

open and shut the subpatch to test "isvisible" message, f 19
get directory this patch is in
<= get arguments
This is useful for managing a variable number of arguments. When it receives the 'args' message , [pdcontrol] outputs the loaded arguments. An optional argument specifies this patch (0) , owning patch (1) , its own owner (2) , and so on. (Ownership number is silently reduced if owners don't exist , so here anything greater than zero is ignored.), f 65
Above there's a simple abstraction to show how it works. Note how dollar signs (such as "\$0" , "\$1" or "\$2-x") get expanded unless you escape them with a backlash ("\$2-x" may appear as an unexpanded symbol , but it actually gets expanded if this abstraction is called inside another that contains arguments).
open a URL in a browser
Optional argument to specify this patch (0) , owning patch (1) , its own owner (2) , and so on , and optionally also a filename relative to the patch's directory. (Ownership number is silently reduced if owners don't exist , so here anything greater than zero is ignored.), f 55
<= click
NONE, f 6
browse <symbol> - open a URL given by the symbol., f 53
dir <float , symbol> -
isvisible - outputs float to specify if patch is visible (1) or not (0)., f 80
args <float> -
output owning patch's directory. Optional float sets level (0 , this patch , 1 , its owner , and so on). Optional symbol sets a folder relative to the directory., f 68
outputs patch's argument. Optional float sets level (0 , this patch , 1 , its owner , and so on)., f 68
list - list of args , dir symbol of visibility float.
send a message to this canvas, f 68
- get patch/window information or communicate to canvas.
sendcanvas <anything> -
1 if this patch is visible , 0 if not., f 39
get the patch's arguments -->
updated for Pd version 0.54
see also:
- get patch/window information or communicate to canvas.
send a message to this patch window. NOTE: messages to canvases may change from one version of Pd to the next - so backward compatibility can't be guaranteed (although in practice they don't often change). WARNING: don't send a "clear" message - that will crash Pd. Other editing commands might also cause grief. See also "pd-messages" file below., f 69
[pdcontrol] provides some patch/window related information. It can get the patch's owning directory , its arguments (when loaded as an abstraction) and a window's visible/invisible state. In addition , it allows you to send messages to the canvas or the parent canvas. For last , it also lets you open a URL in a web browser. Other functionalities may be added., f 90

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

msg „isvisible“
└─▶ Unterpatch #4  (inlet 0: je nach Inhalt)
    └─▶ floatatom  (inlet 0: Wert)

msg „dir“
└─▶ pdcontrol #1  (inlet 0: Befehl)
    └─▶ symbolatom  (inlet 0: Symbol)
        └─▶ print  (inlet 0: beliebige Nachricht)

msg „dir 0 ../3.audio-examples/A00.intro.pd, “
└─▶ pdcontrol #1  (inlet 0: Befehl)

msg „browse http://msp.ucsd.edu“
└─▶ pdcontrol #1  (inlet 0: Befehl)

msg „sendcanvas loadbang“
└─▶ pdcontrol #1  (inlet 0: Befehl)
```

## Objekte

- `pdcontrol` ×4
- `print` ×2
- `isvisible`
- `inlet`
- `outlet`
- `print visibility`
- `dir`
- `dir 0 ../3.audio-examples/A00.intro.pd, f 32`
- `pdcontrol-abs foo 100 \$0-x \\\$0 \$1 \$2-x`
- `args 0`
- `40 0 0 0 - - - 0`
- `browse http://msp.ucsd.edu`
- `5 0 0 0 - - - 0`
- `80 0 0 0 - - - 0`
- `cnv 1 700 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 690 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 690 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 5 690 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 2 690 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `namecanvas`
- `pd-messages`
- `sendcanvas loadbang`

