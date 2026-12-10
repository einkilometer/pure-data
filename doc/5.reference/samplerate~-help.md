# samplerate~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/samplerate~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/samplerate~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/samplerate~-help.pd.txt#L1>

_38 Objekte · 8 Verbindungen · Tiefe 1 · 3 Canvas-Ebene(n)_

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

