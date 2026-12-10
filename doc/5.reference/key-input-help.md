# key-input-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/key-input-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/key-input-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/key-input-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 43 |
| Verbindungen | 4 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

updated for Pd version 0.32.
- grab keyboard input
NONE, f 5
NONE, f 5
float - key number when pressed (key) and released (keyup)
NONE, f 5
NONE, f 5
symbol - key name.
float - <1> when key is pressed and <0> when released.
Grab keyboard input:
- key ASCII number when pressed
- key ASCII number when released
- key symbol name and press/release information
<= click
[keyname] gives the symbolic name of the key on the right outlet , with a 1 or 0 in the left outlet if it's up or down , and works with non-printing keys like "shift" or "F1"., f 65
[key] and [keyup] report the (system dependent) numbers of "printing" keys of the keyboard. The [key] object outputs when the keyboard key is pressed while [keyup] outputs it when you release the key. Check your system's preferences for 'autorepeat' as it affects the output of these objects., f 65
Caveat -- this only works if Pd actually gets the key events which can depend on the stacking order of windows and/or the mouse pointer location , depending on the system. Also note that typical computer keyboards will only allow you to press a few keys simultaneously., f 65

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

key #3
└─▶ floatatom #4  (inlet 0: Wert)

keyname #5
├─▶ floatatom #10  (inlet 0: Wert)
└─▶ symbolatom  (inlet 0: Symbol)

keyup #8
└─▶ floatatom #9  (inlet 0: Wert)
```

## Objekte

- `key` ×3
- `keyup` ×3
- `keyname` ×3
- `4 0 0 0 - - - 0` ×3
- `10 0 0 0 - - - 0`
- `cnv 1 510 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0` ×2
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0` ×2
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0` ×2
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0` ×2
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0`

