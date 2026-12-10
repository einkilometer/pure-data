# bang~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/bang~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/bang~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/bang~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 33 |
| Verbindungen | 7 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

inlet is inactive, f 8
updated for Pd version 0.33
see also:
NONE
bang - at every DSP block cycle when DSP is on., f 49
NONE (there's one actually , but it's inactive)
- output a bang after each DSP block.
<= click
After each DSP block cycle , [bang~] outputs a bang (at the same logical time as the DSP cycle.) This is primarily useful for sampling the outputs of analysis algorithms., f 63
[bang~] only outputs when DSP is on., f 20
<-- click to test, f 9
- output a bang after each DSP block
By default , the block size is 64 samples at a 48 Khz sample rate (about 1.33 ms.) You can change the sample rate in audio settings and the block size with the [block~] or [switch~] object , but the minimum block size [bang~] can handle is 64 and it can't output bangs at a faster rate than the largest block size of its parent patches (so you cannot reduce the block size in a subwindow and expect it to work)., f 54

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

bang~ #0
└─▶ print  (inlet 0: beliebige Nachricht)

loadbang
└─▶ msg „0“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)

msg „1“
├─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)
└─▶ b  (inlet 0: beliebige Nachricht → Bang)
    └─▶ delay 10  (inlet 0: Bang)
        └─▶ msg „0“  (inlet 0: Bang löst Ausgabe aus)
```

## Objekte

- `bang~` ×3
- `print`
- `loadbang`
- `\; pd dsp \$1`
- `0`
- `1`
- `cnv 1 520 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `block~`
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `metro`
- `bang`
- `b`
- `delay 10`

