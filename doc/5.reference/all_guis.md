# all_guis

Pure Data documentation (doc) / 5.reference · `External / Abstraktion`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/all_guis.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/all_guis.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/all_guis.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 30 |
| Verbindungen | 0 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 3 |

## Beschreibung

Bang Button
Toggle Button
Number Box
Canvas
VU Meter
Slider
Radio
atom boxes
list box
Originally native GUIs:
A 'Graph' is used to display all GUIS , including comments , in which case can also be considered a kind of GUI for notes and GUIdance, f 20
"iemGUIs" (objects from the "iemguis" external library , natively included in Pd version 0.34):, f 48
GUI boxes:
Clickabe message box
you can click and change values of arrays., f 24
Arrays are actually 'Data Structures' , and you can use Pd's Data Structures facilities to implement GUIs as well. For more details please refer to the 4.data.structures section of the Pd tutorials., f 32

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
(keine Quellen mit ausgehenden Kanten gefunden)
```

## Objekte

- `bng 19 250 50 0 empty empty empty -8 -12 0 12 #fcfcfc #000000 #0400fc`
- `tgl 19 1.04858e+06 empty empty empty -6 -11 0 12 #fcfcfc #000000 #0400fc 0 1`
- `vu 15 160 empty empty -4 -16 0 12 #202020 #000000 1 0`
- `cnv 60 100 60 empty empty empty 2 -12 0 12 #dcdcdc #0400fc 1.04858e+06`
- `nbx 5 18 -1e+37 1e+37 0 0 empty empty empty 1 -13 0 12 #fcfcfc #000000 #0400fc 0 256`
- `10 0 0 0 - - - 0`
- `5 0 0 0 - - - 0`
- `20 0 0 0 - - - 0`
- `vsl 19 162 0 127 0 0 empty empty empty 0 -9 0 12 #fcfcfc #000000 #000000 0 1`
- `vradio 19 1 0 8 empty empty empty 0 -10 0 12 #fcfcfc #000000 #000000 0`

