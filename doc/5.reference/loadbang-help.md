# loadbang-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/loadbang-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/loadbang-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/loadbang-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 27 |
| Verbindungen | 2 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

updated for Pd version 0.47
NONE, f 26
bang - when loading the patch.
NONE
- send a "bang" when loading the patch.
<= click
see also:
The [loadbang] object outputs a "bang" message when the containing patch is opened as a document or included in another patch as an abstraction., f 66
[loadbang] objects within abstractions send their "bang" messages before [loadbang] objects in the calling patch. Otherwise , the order in which the "bangs" are sent from two [loadbang] objects is undefined., f 66
- send a "bang" when loading the patch
You can force a [loaddbang] to fire if you send a 'loadbang' message to the patch (see 'pd-messages' in the 'see also' section below)., f 35
Note that [loadbang] also fires a bang when it is first created in a patch. A hint if you need it to resend a bang when editing a patch is just to recreate the object., f 66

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

loadbang #0
└─▶ msg „123“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ floatatom  (inlet 0: Wert)
```

## Objekte

- `loadbang` ×3
- `5 0 0 0 - - - 0`
- `123`
- `cnv 5 410 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 2 410 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 410 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 410 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 530 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `pd-messages`
- `bang`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000 #000000`

