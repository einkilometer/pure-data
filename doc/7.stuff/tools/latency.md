# latency

Pure Data documentation (doc) / 7.stuff/tools · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/tools/latency.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/tools/latency.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/tools/latency.pd.txt#L1>

_115 Objekte · 119 Verbindungen · Tiefe 2 · 3 Canvas-Ebene(n)_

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

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text
(keine Quellen mit ausgehenden Kanten gefunden)
```

