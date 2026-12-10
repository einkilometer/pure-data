# set-dsp-tgl

Pure Data documentation (doc) / 5.reference · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/set-dsp-tgl.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/set-dsp-tgl.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/set-dsp-tgl.pd.txt#L1>

_16 Objekte · 9 Verbindungen · Tiefe 1 · 2 Canvas-Ebene(n)_

## Beschreibung

This is a simple helper abstraction for the Pd docs that sets the toggle according to the DSP state., f 42
The trick is to rely on these messages sent by Pd. For more details on these and other messages that Pd sends or receives , click here --->, f 39

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

r \$0-tgl
└─▶ outlet  (inlet 0: Wert)

receive pd-dsp-started
└─▶ msg „set 1“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ s \$0-set-tgl  (inlet 0: Nachricht)

receive pd-dsp-stopped
└─▶ msg „set 0“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ s \$0-set-tgl  (inlet 0: Nachricht)

bng
└─▶ Unterpatch  (inlet 0: je nach Inhalt)
```

