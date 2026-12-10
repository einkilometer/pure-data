# sample~

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/sample~.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/sample~.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/sample~.pd.txt#L1>

_119 Objekte · 126 Verbindungen · Tiefe 2 · 6 Canvas-Ebene(n)_

## Beschreibung

Bang at end

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „samples/hello.wav“
└─▶ pack s f  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    └─▶ msg „read -resize \$1 \$2-sampleDataL \$2-sam“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ soundfiler  (inlet 0: Dateiname (read))
            ├─▶ floatatom „Samples“  (inlet 0: Wert)
            │   ├─▶ t b f #41  (inlet 0: Wert)
            │   │   ├─▶ floatatom „0-1“ [0–1] #22  (inlet 0: Wert)
            │   │   │   └─▶ * #21  (inlet 0: Wert (heiß))
            │   │   │       └─▶ floatatom #23  (inlet 0: Wert)
            │   │   └─▶ * #21  (inlet 1: Faktor (kalt))
            │   ├─▶ * #36  (inlet 1: Faktor (kalt))
            │   │   └─▶ floatatom #38  (inlet 0: Wert)
            │   │       └─▶ s \$0-scrub  (inlet 0: Nachricht)
            │   └─▶ floatatom „samples“ [0–1]  (inlet 0: Wert)
            │       └─▶ * 1  (inlet 0: Wert (heiß))
            │           └─▶ floatatom #27  (inlet 0: Wert)
            │               └─▶ s \$0-end  (inlet 0: Nachricht)
            ├─▶ / 44.1  (inlet 0: Wert (heiß))
            │   └─▶ floatatom „Millis“  (inlet 0: Wert)
            │       └─▶ floatatom #13  (inlet 0: Wert)
            │           └─▶ / 1  (inlet 0: Wert (heiß))
            │               ├─▶ pack 0 f f  (inlet 2: Wert 3 (kalt))
            │               └─▶ delay 0  (inlet 1: Verzögerung in ms (kalt))
            └─▶ unpack f f f  (inlet 0: Liste)
                ├─▶ floatatom „samplerate“  (inlet 0: Wert)
                │   └─▶ * 0.001  (inlet 0: Wert (heiß))
                │       ├─▶ / 44.1  (inlet 1: Divisor (kalt))
                │       └─▶ expr (max($f1 , $f2) - min($f1 , $f2)) / $f3  (inlet 2)
                │           └─▶ floatatom #13  (inlet 0: Wert)
                └─▶ floatatom #91  (inlet 0: Wert)
                    └─▶ expr if ($f1 == 1 , 1 , 0)  (inlet 0: variabler Eingang 1)
                        └─▶ *~ 0  (inlet 1: Faktor)
                            └─▶ outlet~ #83  (inlet 0: Audiosignal)

loadbang #9
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

