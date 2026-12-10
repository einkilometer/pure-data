# synth~

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/synth~.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/synth~.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/synth~.pd.txt#L1>

_109 Objekte · 112 Verbindungen · Tiefe 1 · 3 Canvas-Ebene(n)_

## Beschreibung

MIDI pitch
MIDI Velocity
cutoff
Attack
Release
Env Mod
Glide

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet #4
└─▶ clip 0 127 #45  (inlet 0: Wert)
    └─▶ t b f b b  (inlet 0: Wert)
        ├─▶ bng  (inlet 0: beliebige Nachricht → Bang)
        ├─▶ f 0.75  (inlet 0: setzen und ausgeben (heiß))
        │   └─▶ pack 0 0 0  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
        │       └─▶ msg „\$1 \$2 , 0 \$3 \$2“  (inlet 0: Bang löst Ausgabe aus)
        │           └─▶ vline~  (inlet 0: Zielwert, Dauer, Verzögerung als Liste)
        │               ├─▶ *~ #55  (inlet 0: Signal)
        │               │   ├─▶ *~ #49  (inlet 0: Signal)
        │               │   ├─▶ *~ #1  (inlet 1: Faktor)
        │               │   └─▶ snapshot~  (inlet 0: Signal)
        │               └─▶ *~ #55  (inlet 1: Faktor)
        ├─▶ mtof  (inlet 0: MIDI-Note)
        │   ├─▶ pack 0 0  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
        │   │   └─▶ msg „\$1 \$2“  (inlet 0: Bang löst Ausgabe aus)
        │   │       └─▶ line~  (inlet 0: Zielwert)
        │   │           └─▶ *~ #56  (inlet 1: Faktor)
        │   │               ├─▶ phasor~ #8  (inlet 0: Frequenz)
        │   │               └─▶ *~ 1.0005  (inlet 0: Signal)
        │   └─▶ hip~ 5  (inlet 1: Grenzfrequenz)
        │       ├─▶ tabwrite~ \$0-display  (inlet 0: Start-Bang)
        │       └─▶ *~ #1  (inlet 0: Signal)
        │           └─▶ outlet~  (inlet 0: Audiosignal)
        ├─▶ / 256  (inlet 0: Wert (heiß))
        │   └─▶ + 1  (inlet 0: Wert (heiß))
        │       └─▶ *~ #49  (inlet 1: Faktor)
        │           └─▶ *~ #46  (inlet 0: Signal)
        │               └─▶ +~ 50  (inlet 0: Signal)
        │                   ├─▶ vcf~ 0.4 #53  (inlet 1: Frequenz)
        │                   └─▶ vcf~ 0.4 #52  (inlet 1: Frequenz)
        ├─▶ Unterpatch #87  (inlet 0: je nach Inhalt)
        │   └─▶ *~ #56  (inlet 0: Signal)
        └─▶ Unterpatch #87  (inlet 1)
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

