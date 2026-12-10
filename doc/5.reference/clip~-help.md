# clip~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/clip~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/clip~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/clip~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 76 |
| Verbindungen | 29 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 4 |

## Beschreibung

inlets to reset clip range
creation arguments initialize clip range
see also:
float - set lower limit., f 49
float - set upper limit., f 49
1) float - initial lower limit (default 0)., f 49
2) float - initial upper limit (default 0)., f 49
- restrict signal(s) between two limits.
signal(s) - signal value(s) to clip., f 50
signal(s) - the clipped signal(s)., f 49
<= click
- restrict a signal between two limits
lower
upper
The [clip~] object passes its signal input to its output , clipping it to lie between two limits., f 50
DSP on/off
[clip~] works with multichannel signals , where the operation is performed in all existing channels., f 41
DSP on/off
Note you can also implement [clip~] by combining [min~] and [max~]. This way you can provide signals not only to provide minimum and maximum clip values but they can also be multichannel signals., f 37
mutichannel signal support ----------->, f 20
updated for Pd version 0.54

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

floatatom [-1–1] #4
└─▶ clip~ -0.5 0.5  (inlet 1: untere Grenze)
    └─▶ tabwrite~ clip  (inlet 0: Start-Bang)

loadbang
└─▶ metro 500  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ tabwrite~ clip  (inlet 0: Start-Bang)

floatatom [-1–1] #17
└─▶ clip~ -0.5 0.5  (inlet 2: obere Grenze)

osc~ 500
└─▶ clip~ -0.5 0.5  (inlet 0: Signal)

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)
```

## Objekte

- `clip~ -0.5 0.5` ×2
- `metro 500`
- `clip~` ×2
- `5 -1 1 0 - - - 0` ×2
- `clip`
- `min~` ×2
- `expr~`
- `\; pd dsp \$1` ×2
- `loadbang` ×2
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 550 1 empty empty 3rd: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 505 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `tabwrite~ clip`
- `cnv 19 198 98 empty empty empty 20 12 0 12 #ffffff #404040 0`
- `osc~ 500`
- `set-dsp-tgl` ×2
- `snake~ in, f 10` ×4
- `6 0 0 0 - - - 0` ×2
- `snapshot~`
- `vsl 19 162 -1 1 0 0 empty empty empty 0 -9 0 12 #dfdfdf #000000 #000000 0 1` ×2
- `osc~ 0.5` ×2
- `osc~ 0.25` ×3
- `metro 25`
- `max~`
- `sig~ 0`
- `sig~ 0.5`
- `osc~ 0.75`
- `unpack f f`
- `wrap~`
- `cnv 19 198 98 empty empty empty 20 12 0 12 #e0e0e0 #404040 0`

