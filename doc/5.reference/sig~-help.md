# sig~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/sig~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/sig~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/sig~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 55 |
| Verbindungen | 21 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 3 |

## Beschreibung

<= Scroll to set value, f 12
DSP on/off
see also:
- convert numbers to signals
float - number to convert to signal.
1) list - initially converted values.
signal(s) - converted signal(s).
(number depends on number of arguments)
<= click
- convert numbers to signals
You can only convert one float per block , for a more sophisticated conversion in between blocks you can use [vline~]
<--
[sig~] object converts numbers to an audio signal. In this example , the [snapshot~] converts it back again., f 54
An argument initializes the signal value. More arguments generate multichannel signals , see below:, f 30
More than one argument initializes numeric values in a multichannel signal connection , where the number of signals depends on the number of arguments. Inlets for float input are created for all channels and a list input also spreads the values into inlets as it's common in Pd., f 49
DSP on/off
updated for Pd version 0.56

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

floatatom #4
└─▶ sig~ #3  (inlet 0: Zahl)
    └─▶ snapshot~ #0  (inlet 0: Signal)
        └─▶ floatatom #1  (inlet 0: Wert)

loadbang
└─▶ metro 200  (inlet 0: Start/Stopp (ungleich 0 startet))
    ├─▶ snapshot~ #0  (inlet 0: Signal)
    └─▶ snapshot~ #10  (inlet 0: Signal)
        └─▶ floatatom #12  (inlet 0: Wert)

floatatom #11
└─▶ sig~ 10  (inlet 0: Zahl)
    └─▶ snapshot~ #10  (inlet 0: Signal)

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)
```

## Objekte

- `snapshot~` ×4
- `6 0 0 0 - - - 0` ×4
- `sig~` ×3
- `metro 200` ×2
- `loadbang` ×2
- `sig~ 10`
- `\; pd dsp \$1` ×2
- `cnv 1 475 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 400 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 2 400 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 5 400 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 2 400 2 empty empty ARGUMENT: 8 12 0 13 #202020 #000000 0`
- `cnv 1 400 1 empty empty 'n': 8 12 0 13 #9f9f9f #000000 0`
- `set-dsp-tgl` ×2
- `vline~`
- `5 0 0 0 - - - 0` ×4
- `sig~ 1 2 3 4, f 21`
- `4 3 2 1`
- `16 0 0 0 - - - 0` ×2

