# latency

Pure Data documentation (doc) / 7.stuff/tools · `External / Abstraktion`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/tools/latency.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/tools/latency.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/tools/latency.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 115 |
| Verbindungen | 119 |
| Verschachtelungstiefe | 2 |
| Canvas-Ebenen | 3 |

## Beschreibung

latency measurement
adjust gain here:
latency in milliseconds
THE ANSWER IS:
RMS amplitude in
RMS amplitude out
so that RMS amplitude in is between 60 and 70
(typically between -20 and 20)
updated for Pd version 0.43
discontinuity: this flashes if there are audio errors, f 27
To use this patch , connect your audio output back to the audio input (any input and output channel from 1 to 8 , but the input channel should agree with the "inchannel" control at top). Then adjust gain so that "RMS amplitude in" is about 65 (anywhere from 60 to 70 will do.) The latency is measured once per second. If there are interruptions in the audio the button above should flash (whether or not the audio system reports the error).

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

- `4 0 0 0 - - adc-gain 0`
- `adc~ 1 2 3 4 5 6 7 8`
- `== 1`
- `*~ 0` ×8
- `== 2`
- `== 3`
- `== 4`
- `== 5`
- `== 6`
- `== 7`
- `== 8`
- `loadbang`
- `r inchannel` ×2
- `set \$1`
- `s inchannel-set`
- `t b b`
- `f`
- `+ 1`
- `until`
- `t f f`
- `tabwrite pulse`
- `bng 17 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×2
- `\; pulse const 0`
- `0` ×2
- `sel 100`
- `+ 10`
- `* 0.06283`
- `metro 1000`
- `r metro-on`
- `tgl 15 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000 0 1`
- `vline~`
- `tabread4~ pulse`
- `hip~ 20`
- `*~ 1e+10` ×4
- `clip~ 0 1` ×4
- `lop~ 3` ×2
- `clear`
- `0 \, 12000 10`
- `osc~ 220`
- `*~ 0.03`
- `+~` ×2
- `dac~ 1 2 3 4 5 6 7 8`
- `bp~ 220 0.7`
- `env~ 65536` ×2
- `4 0 0 0 - - - 0`
- `5 0 0 0 - - - 0`
- `rzero~ -1` ×2
- `*~ 0.15`
- `rzero~ 1` ×2
- `expr -0.5 * (1-cos($f1)) * sin($f1)`
- `bp~ 2000 0.7`
- `*~ 20` ×2
- `*~ 0.1`
- `+ 100`
- `dbtorms`
- `*~ 1`
- `7 0 0 0 - - - 0`
- `bonk~`
- `-~ 0.1` ×2
- `-~ 1`
- `*~ -1`
- `phasor~`
- `del 800`
- `snapshot~`
- `6 0 0 0 - - - 0`
- `* 1000`
- `s adc-db`
- `s dac-db`
- `s latency`
- `r adc-gain`
- `\; inchannel 1 \; metro-on 1 \; pd dsp 1`
- `s discontinuity`
- `*~`
- `4 1 8 0 inchannel inchannel-set inchannel 0`
- `6 0 0 0 - latency - 0`
- `4 0 0 0 - adc-db - 0`
- `4 0 0 0 - dac-db - 0`
- `bng 25 250 50 0 empty discontinuity empty 17 7 0 10 #dfdfdf #000000 #000000`

