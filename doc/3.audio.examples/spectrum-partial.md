# spectrum-partial

Pure Data documentation (doc) / 3.audio.examples · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/spectrum-partial.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/spectrum-partial.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/spectrum-partial.pd.txt#L1>

_30 Objekte · 19 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

\$1 is the partial number.
pitch to frequency
then get the frequency of this specific partial
... and then convert back to pitch.
... at which time we get the pitch back...
... and transpose , effectively shifting the spectral envelope left and right.
The vertical scale is dB from 1 to 50 , but we want true zero when the table value is 0 or less.
the calling patch bangs "poll-table" every 30 msec.
This abstraction is used by the spectrum drawing example D08.table.spectrum.pd, f 40
Finally , add to a summing bus via [throw~]. All the [throw~] objects in the instantiations of this abstraction will add into the one [catch~ sum-bus] at the output.
Amplitude control via [pack] , [line~] , and [*~].
Finally get the strength from the table. Note that we use the control object , [tabread4] , not [tabread4~].

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

r poll-table
└─▶ f  (inlet 0: setzen und ausgeben (heiß))
    └─▶ -  (inlet 0: Wert (heiß))
        └─▶ tabread4 spectrum-tab  (inlet 0: Index)
            └─▶ moses 1  (inlet 0: Wert)
                ├─▶ msg „0“  (inlet 0: Bang löst Ausgabe aus)
                │   └─▶ pack f 30  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
                │       └─▶ line~  (inlet 0: Zielwert)
                │           └─▶ *~  (inlet 1: Faktor)
                └─▶ + 50  (inlet 0: Wert (heiß))
                    └─▶ dbtorms  (inlet 0: dB)
                        └─▶ pack f 30  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))

r pitch
└─▶ mtof  (inlet 0: MIDI-Note)
    └─▶ * \$1  (inlet 0: Wert (heiß))
        ├─▶ ftom  (inlet 0: Frequenz)
        │   └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
        └─▶ osc~  (inlet 0: Frequenz)
            └─▶ *~  (inlet 0: Signal)
                └─▶ outlet~  (inlet 0: Audiosignal)

r whammybar
└─▶ -  (inlet 1: Subtrahend (kalt))
```

