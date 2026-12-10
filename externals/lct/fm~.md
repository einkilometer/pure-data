# fm~

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/fm~.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/fm~.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/fm~.pd.txt#L1>

_86 Objekte · 83 Verbindungen · Tiefe 1 · 2 Canvas-Ebene(n)_

## Beschreibung

MIDI pitch
MIDI Velocity
Attack
Release
Env Mod
Mod index
C:M Ratio
Glide

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet #4
└─▶ int  (inlet 0: setzen und ausgeben (heiß))
    └─▶ clip 0 127 #47  (inlet 0: Wert)
        └─▶ pack 0 0  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
            └─▶ msg „\$1 \$2“  (inlet 0: Bang löst Ausgabe aus)
                └─▶ line 0 1  (inlet 0: Zielwert)
                    └─▶ t b f  (inlet 0: Wert)
                        ├─▶ bng  (inlet 0: beliebige Nachricht → Bang)
                        ├─▶ f 0.75  (inlet 0: setzen und ausgeben (heiß))
                        │   └─▶ pack 0 0 0  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
                        └─▶ mtof  (inlet 0: MIDI-Note)
                            ├─▶ floatatom „Freq“ [0–5000]  (inlet 0: Wert)
                            └─▶ *  (inlet 0: Wert (heiß))

inlet #6
└─▶ clip 0 127 #48  (inlet 0: Wert)
    └─▶ / 127  (inlet 0: Wert (heiß))
        ├─▶ expr if($f1 == 0 , 0.5 , $f1)  (inlet 0: variabler Eingang 1)
        │   └─▶ f 0.75  (inlet 1: nur setzen, ohne Ausgabe (kalt))
        └─▶ floatatom #39  (inlet 0: Wert)

inlet #9
└─▶ clip 0 500  (inlet 0: Wert)
    └─▶ floatatom [0–500]  (inlet 0: Wert)
        └─▶ *~ #56  (inlet 1: Faktor)
            └─▶ *~ #55  (inlet 1: Faktor)
                └─▶ +~ 1  (inlet 0: Signal)
                    └─▶ *~ 440  (inlet 0: Signal)
                        └─▶ osc~ 440 #51  (inlet 0: Frequenz)
                            ├─▶ tabwrite~ \$0-display  (inlet 0: Start-Bang)
                            └─▶ *~ #1  (inlet 0: Signal)

loadbang #10
└─▶ t b b #13  (inlet 0: Wert)
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

