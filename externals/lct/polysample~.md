# polysample~

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/polysample~.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/polysample~.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/polysample~.pd.txt#L1>

_115 Objekte · 144 Verbindungen · Tiefe 1 · 7 Canvas-Ebene(n)_

## Beschreibung

_(keine Kommentare im Patch)_

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „samples/hello.wav“
└─▶ pack s f  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    └─▶ msg „read -resize \$1 \$2-sampleDataL \$2-sam“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ soundfiler  (inlet 0: Dateiname (read))
            ├─▶ floatatom „Samples“  (inlet 0: Wert)
            │   ├─▶ t b f #20  (inlet 0: Wert)
            │   │   ├─▶ floatatom „0-1“ [0–1]  (inlet 0: Wert)
            │   │   │   └─▶ *  (inlet 0: Wert (heiß))
            │   │   │       └─▶ floatatom #15  (inlet 0: Wert)
            │   │   └─▶ *  (inlet 1: Faktor (kalt))
            │   └─▶ floatatom „samples“ [0–1]  (inlet 0: Wert)
            │       └─▶ * 1  (inlet 0: Wert (heiß))
            │           └─▶ floatatom #17  (inlet 0: Wert)
            │               └─▶ Unterpatch #53  (inlet 0: je nach Inhalt)
            ├─▶ / 44.1  (inlet 0: Wert (heiß))
            │   └─▶ floatatom „Millis“  (inlet 0: Wert)
            └─▶ unpack f f f  (inlet 0: Liste)
                ├─▶ floatatom „samplerate“  (inlet 0: Wert)
                │   └─▶ * 0.001  (inlet 0: Wert (heiß))
                │       ├─▶ / 44.1  (inlet 1: Divisor (kalt))
                │       └─▶ pack f f f f f f f f f f f  (inlet 3)
                │           └─▶ clone sample-wrapper 8  (inlet 0: je nach Inhalt)
                └─▶ floatatom #62  (inlet 0: Wert)
                    └─▶ expr if ($f1 == 1 , 1 , 2)  (inlet 0: variabler Eingang 1)
                        └─▶ pack f f f f f f f f f f f  (inlet 9)

loadbang #9
└─▶ t b b  (inlet 0: Wert)
    ├─▶ Unterpatch #28  (inlet 0: je nach Inhalt)
    │   └─▶ pack s f  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    └─▶ f \$0  (inlet 0: setzen und ausgeben (heiß))
        ├─▶ pack s f  (inlet 1: Wert 2 (kalt))
        └─▶ pack f f f f f f f f f f f  (inlet 4)

inlet name
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

