# vsnapshot~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/vsnapshot~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/vsnapshot~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/vsnapshot~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 28 |
| Verbindungen | 4 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

updated for Pd version 0.47
see also:
(best to just use this instead)
- mal-designed snapshot~ extension , best not to use this, f 35
bang -
NONE, f 9
convert a signal to a float., f 46
float - the converted signal at every bang., f 54
- deluxe snapshot~
<= click
[vsnapshot~] is an attempt at making a version of [snapshot~] that trades off delay for time jitter control. The behavior is the same as [snapshot~] (it takes a bang and converts a signal to a float). The idea is that you can convert from an audio signal and get a specific value within an audio block depending on the exact time it receives a bang. Unfortunately it isn't fully correct and will be replaced by a more correct one in the future. Since this change will probably be incompatible with this object , it is probably best to avoid using it until it is working correctly., f 78
DSP on/off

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

noise~
└─▶ vsnapshot~ #11  (inlet 0: Signal)
    └─▶ floatatom  (inlet 0: Wert)

bng
└─▶ vsnapshot~ #11  (inlet 0: Signal)

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)
```

## Objekte

- `vsnapshot~` ×3
- `snapshot~`
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 610 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `9 0 0 0 - - - 12`
- `noise~`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000`
- `\; pd dsp \$1`
- `set-dsp-tgl`

