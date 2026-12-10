# savestate-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/savestate-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/savestate-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/savestate-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 54 |
| Verbindungen | 10 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

The abstraction may itself be modified at will without disturbing the saved states of its copies in any calling patches , as long as the usage of the saved and restored lists is kept compatible., f 49
NONE, f 15
list -
list -
bang -
when the parent patch is saved.
one or more lists when the parent patch is opened.
one or more lists when the parent patch gets saved.
- mechanism for saving the state of an abstraction., f 61
<= click
- mechanism for saving the state of an abstraction
Parameters for different copies of the abstraction are saved and restored independently., f 25
Open the abstractions below (right- or CTRL- click and select "open" in popup menu) to see how the [savestate] object is used from within., f 52
amp
freq
amp
freq
The saved messages are output when the object is recreated , but before connections to the parent patch are made. Check the example below on how to [loadbang] to send messages to objects elsewhere in the owning patch. The example also shows how to store more than one list in a [savestate] object., f 51
amp
freq
amp
freq
The [savestate] object is used inside abstractions to save their state as they are used in a calling (parent) patch. When the parent patch (such as this one , which calls the example abstractions) is saved , the included [savestate] object inside the abstractions sends a 'bang' message out its right outlet , with which the abstraction may respond by presenting one or more 'list' messages back to the [savestate] object., f 52
These lists are saved as part of the calling patch. If the calling patch is reopened later , the lists are sent out the left outlet of the [savestate] object. The abstraction can then use them to restore its state., f 52
The last example below shows how to use multiple [savestate] objects in an abstraction. Check the help file of [clone] for an example on how to use [savestate] with [clone]., f 49
see also:
updated for Pd version 0.56-0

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

savestate-ex1 #6
└─▶ output~  (inlet 0: Signal)

savestate-ex1 #7
└─▶ output~  (inlet 1: Verstärkung)

savestate-ex2 #11
├─▶ listbox #13  (inlet 0: Liste)
└─▶ listbox #14  (inlet 0: Liste)

savestate-ex2 #12
├─▶ listbox #15  (inlet 0: Liste)
└─▶ listbox #16  (inlet 0: Liste)

savestate-ex3 #30
├─▶ listbox #22  (inlet 0: Liste)
└─▶ listbox #23  (inlet 0: Liste)

savestate-ex3 #31
├─▶ listbox #24  (inlet 0: Liste)
└─▶ listbox #25  (inlet 0: Liste)
```

## Objekte

- `savestate` ×2
- `cnv 5 580 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 580 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 2 580 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 580 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 580 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 580 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 805 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `savestate-ex1` ×2
- `output~`
- `savestate-ex2` ×2
- `12 0 0 0 - - - 0` ×8
- `savestate-ex3` ×2
- `clone`

