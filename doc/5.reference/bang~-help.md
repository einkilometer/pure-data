# bang~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/bang~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/bang~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/bang~-help.pd.txt#L1>

_33 Objekte · 7 Verbindungen · Tiefe 1 · 2 Canvas-Ebene(n)_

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

