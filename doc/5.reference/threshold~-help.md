# threshold~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/threshold~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/threshold~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/threshold~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 54 |
| Verbindungen | 14 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

Arguments:
updated for Pd version 0.32
signal -
set <list> -
set different values for the 4 arguments., f 46
float -
nonzero sets internal state to "high" , "low" otherwise.
float - bang when receding below a rest threshold.
1) float - trigger threshold value., f 50
2) float - trigger debounce time in ms., f 50
4) float - rest debounce time in ms., f 50
3) float - rest threshold value., f 50
signal to analyze and trigger from., f 46
float - bang when reaching or exceeding a trigger threshold., f 63
- detect signal thresholds (schmitt trigger).
<= click
1 trigger threshold value, f 29
2 trigger debounce time in ms
3 rest threshold value, f 29
4 rest debounce time in ms, f 29
"set" to change the parameters
Float sets internal state: nonzero sets to "high" (above trigger threshold) and zero to "low" (below rest threshold). This forces a bang output depending on the incoming signal immediately (because the debounce period is ignored when setting the state)., f 52
[threshold~] monitors its input signal and outputs bangs when the signal reaches or exceeds a specified "trigger" value , and also when the signal recedes below a "rest" value - this is also known as a 'schmitt trigger'. You can specify debounce times in milliseconds for the [threshold~] to wait after the two event types before triggering again., f 73
- detect signal thresholds (schmitt trigger)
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

msg „set 1 100 0.1 100“
└─▶ threshold~ 1 100 0.1 100  (inlet 0: Signal)
    ├─▶ bng #6  (inlet 0: beliebige Nachricht → Bang)
    │   └─▶ print trigger  (inlet 0: beliebige Nachricht)
    └─▶ bng #27  (inlet 0: beliebige Nachricht → Bang)
        └─▶ print rest  (inlet 0: beliebige Nachricht)

msg „1“
└─▶ tgl #25  (inlet 0: 0/1)
    └─▶ threshold~ 1 100 0.1 100  (inlet 1: Schwelle)

msg „0“
└─▶ tgl #25  (inlet 0: 0/1)

msg „set 1 0 1 0“
└─▶ threshold~ 1 100 0.1 100  (inlet 0: Signal)

msg „set 10 2000 0 2000“
└─▶ threshold~ 1 100 0.1 100  (inlet 0: Signal)

tgl #24
└─▶ floatatom  (inlet 0: Wert)
    └─▶ sig~ 1  (inlet 0: Zahl)
        └─▶ threshold~ 1 100 0.1 100  (inlet 0: Signal)

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)
```

## Objekte

- `threshold~` ×2
- `5 0 0 0 - - - 0`
- `print trigger`
- `print rest`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×2
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0` ×2
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0` ×2
- `cnv 1 610 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `set 1 100 0.1 100`
- `1`
- `0`
- `sig~ 1`
- `set 1 0 1 0`
- `threshold~ 1 100 0.1 100`
- `set 10 2000 0 2000`
- `tgl 19 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000 0 1` ×2
- `\; pd dsp \$1`
- `set-dsp-tgl`

