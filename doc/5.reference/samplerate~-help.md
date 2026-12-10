# samplerate~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/samplerate~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/samplerate~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/samplerate~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 38 |
| Verbindungen | 8 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 3 |

## Beschreibung

updated for Pd version 0.47
This window is downsampled by a factor of 2 , so the samplerate must be half of the parent patch., f 44
<-- click
see also:
- get sample rate
bang -
- get sample rate
output current sample rate., f 46
float - sample rate value in Hz., f 54
NONE, f 9
<= click
DSP on/off
Here we listen to "pd-dsp-started" to receive a bang (automatically sent when DSP is started in Pd) to get the sample rate when DSP starts. This also works whenever the sample rate may change when the audio is running. This is useful when designing filters whose coefficients usually have to be updated when the sample rate changes. For more on this and other messages sent to and from Pd , see [pd-messages]., f 67
When sent a "bang" message , [samplerate~] outputs the current audio sample rate. If called within a subwindow that is up/down-sampled , the sample rate of signals within that subwindow are reported (see [pd resampling] subpatch below)., f 67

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

receive pd-dsp-started
└─▶ bng  (inlet 0: beliebige Nachricht → Bang)
    └─▶ samplerate~ #2  (inlet 0)
        └─▶ floatatom  (inlet 0: Wert)
            └─▶ print  (inlet 0: beliebige Nachricht)

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)
```

## Objekte

- `samplerate~` ×4
- `7 0 0 0 - - - 0`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×2
- `receive pd-dsp-started`
- `block~ 64 1 0.5`
- `6 0 0 0 - - - 0`
- `print downsampled`
- `block~`
- `pd-messages`
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 490 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `print`
- `\; pd dsp \$1`
- `set-dsp-tgl`

