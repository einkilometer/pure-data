# polysample~

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/polysample~.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/polysample~.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/polysample~.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 115 |
| Verbindungen | 144 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 7 |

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
            │   │       └─▶ floatatom #15  (inlet 0: Wert)  … bereits oben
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
                │       │   └─▶ floatatom „Millis“  (inlet 0: Wert)  … bereits oben
                │       └─▶ pack f f f f f f f f f f f  (inlet 3)
                │           └─▶ clone sample-wrapper 8  (inlet 0: je nach Inhalt)
                └─▶ floatatom #62  (inlet 0: Wert)
                    └─▶ expr if ($f1 == 1 , 1 , 2)  (inlet 0: variabler Eingang 1)
                        └─▶ pack f f f f f f f f f f f  (inlet 9)
                            └─▶ clone sample-wrapper 8  (inlet 0: je nach Inhalt)  … bereits oben

loadbang #9
└─▶ t b b  (inlet 0: Wert)
    ├─▶ Unterpatch #28  (inlet 0: je nach Inhalt)
    │   └─▶ pack s f  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    │       └─▶ msg „read -resize \$1 \$2-sampleDataL \$2-sam“  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
    └─▶ f \$0  (inlet 0: setzen und ausgeben (heiß))
        ├─▶ pack s f  (inlet 1: Wert 2 (kalt))
        │   └─▶ msg „read -resize \$1 \$2-sampleDataL \$2-sam“  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
        └─▶ pack f f f f f f f f f f f  (inlet 4)
            └─▶ clone sample-wrapper 8  (inlet 0: je nach Inhalt)  … bereits oben

inlet name
└─▶ pack s f  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    └─▶ msg „read -resize \$1 \$2-sampleDataL \$2-sam“  (inlet 0: Bang löst Ausgabe aus)  … bereits oben

inlet start%
└─▶ floatatom „0-1“ [0–1]  (inlet 0: Wert)
    └─▶ *  (inlet 0: Wert (heiß))  … bereits oben

inlet end%
└─▶ floatatom [0–1]  (inlet 0: Wert)
    └─▶ t b f #21  (inlet 0: Wert)
        ├─▶ floatatom „samples“ [0–1]  (inlet 0: Wert)
        │   └─▶ * 1  (inlet 0: Wert (heiß))  … bereits oben
        └─▶ * 1  (inlet 1: Faktor (kalt))
            └─▶ floatatom #17  (inlet 0: Wert)  … bereits oben

inlet speed
└─▶ Unterpatch #54  (inlet 0: je nach Inhalt)
    ├─▶ pack f f f f f f f f f f f  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    │   └─▶ clone sample-wrapper 8  (inlet 0: je nach Inhalt)  … bereits oben
    ├─▶ floatatom #51  (inlet 0: Wert)
    ├─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    │   └─▶ unpack 0 0 0 0 0 0 0 0  (inlet 0: Liste)
    │       ├─▶ clip 0 108  (inlet 0: Wert)
    │       │   └─▶ sel 0  (inlet 0: Wert)
    │       │       └─▶ pack 0 100  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    │       │           └─▶ poly 8 1  (inlet 0: Note)
    │       │               ├─▶ floatatom #35  (inlet 0: Wert)
    │       │               ├─▶ floatatom #36  (inlet 0: Wert)
    │       │               └─▶ floatatom #37  (inlet 0: Wert)
    │       ├─▶ clip 0 108  (inlet 0: Wert)  … bereits oben
    │       ├─▶ clip 0 108  (inlet 0: Wert)  … bereits oben
    │       ├─▶ clip 0 108  (inlet 0: Wert)  … bereits oben
    │       ├─▶ clip 0 108  (inlet 0: Wert)  … bereits oben
    │       ├─▶ clip 0 108  (inlet 0: Wert)  … bereits oben
    │       ├─▶ clip 0 108  (inlet 0: Wert)  … bereits oben
    │       └─▶ clip 0 108  (inlet 0: Wert)  … bereits oben
    ├─▶ pack f f f f f f f f f f f  (inlet 5)
    │   └─▶ clone sample-wrapper 8  (inlet 0: je nach Inhalt)  … bereits oben
    └─▶ pack f f f f f f f f f f f  (inlet 1: Wert 2 (kalt))
        └─▶ clone sample-wrapper 8  (inlet 0: je nach Inhalt)  … bereits oben

inlet velocity
└─▶ clip 0 127  (inlet 0: Wert)
```

_(Darstellung gekürzt — der Patch hat mehr als 90 Kanten)_

**Beteiligte Klassen**

- `*` — Multiplikation · Inlets: 0: Wert (heiß) · 1: Faktor (kalt)
- `+` — Addition · Inlets: 0: Wert (heiß) · 1: Summand (kalt)
- `-` — Subtraktion · Inlets: 0: Wert (heiß) · 1: Subtrahend (kalt)
- `/` — Division · Inlets: 0: Wert (heiß) · 1: Divisor (kalt)
- `array` — Datenarray (Tabelle im Graph) · Inlets: —
- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `clip` — begrenzt Werte auf [min, max] · Inlets: 0: Wert · 1: untere Grenze · 2: obere Grenze
- `clone` — mehrere Instanzen eines Unterpatches · Inlets: 0: je nach Inhalt
- `expr` — berechnet einen Ausdruck · Inlets: 0: variabler Eingang 1 · 1: variabler Eingang 2
- `f` — speichert einen Wert · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen, ohne Ausgabe (kalt)
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `inlet` — Eingang eines Unterpatches · Inlets: —
- `loadbang` — sendet beim Laden des Patches einen Bang · Inlets: —
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `outlet` — Ausgang eines Unterpatches · Inlets: 0: Wert
- `outlet~` — Signal-Ausgang eines Unterpatches · Inlets: 0: Audiosignal
- `pack` — bündelt Werte zu einer Liste · Inlets: 0: Wert 1 (heiß, löst Ausgabe aus) · 1: Wert 2 (kalt) · 2: Wert 3 (kalt)
- `poly` — verteilt Noten auf Stimmen (MIDI-Polyfonie) · Inlets: 0: Note · 1: Velocity
- `random` — Zufallszahl 0..N-1 · Inlets: 0: Bang (heiß) · 1: Bereich N (kalt)
- `restore` — Unterpatch/Graph (Box, deren Inhalt separat liegt) · Inlets: 0: je nach Inhalt
- `route` — verteilt Listen nach erstem Element auf Outlets · Inlets: 0: Liste
- `sel` — vergleicht die Eingabe, feuert den passenden Outlet · Inlets: 0: Wert
- `soundfiler` — lädt/speichert Audio-Dateien in ein Array · Inlets: 0: Dateiname (read) · 1: Array-Name · 2: max. Länge · 3: …
- `spigot` — Tor: lässt Nachrichten durch oder blockiert · Inlets: 0: Nachricht · 1: 0 = blockiert, ungleich 0 = durch (kalt)
- `stripnote` — unterdrückt Note-Off (Velocity 0) · Inlets: 0: Note · 1: Velocity
- `t` — verteilt die Eingabe auf mehrere Outlets · Inlets: 0: Wert
- `unpack` — vereinzelt eine Liste auf mehrere Outlets · Inlets: 0: Liste

## Objekte

- `soundfiler`
- `8 0 0 2 \ Samples - - 0`
- `8 0 0 2 \ Millis - - 0`
- `5 0 0 2 samplerate - - 0`
- `/ 44.1`
- `f \$0`
- `array define \$0-sampleData`
- `pack s f`
- `samples/hello.wav`
- `loadbang` ×2
- `* 0.001`
- `inlet name`
- `inlet start%`
- `*`
- `5 0 1 1 0-1 - - 0`
- `8 0 0 0 - - - 0` ×2
- `5 0 1 1 samples - - 0`
- `inlet end%`
- `inlet speed`
- `t b f` ×2
- `outlet~` ×2
- `inlet velocity`
- `clip 0 127`
- `* 1`
- `5 0 1 0 - - - 0`
- `inlet pitch`
- `symbol \$1`
- `outlet` ×11
- `list trim`
- `pack s`
- `inlet` ×4
- `t b b`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000`
- `+ 2`
- `random 6`
- `/ 10`
- `5 0 0 0 - - - 0` ×8
- `clear`
- `stop`
- `- 1`
- `stripnote`
- `spigot 0`
- `poly 8 1`
- `sel 0`
- `unpack 0 0 0 0 0 0 0 0`
- `pack 0 100`
- `60`
- `clone sample-wrapper 8`
- `clip 0 108`
- `until` ×3
- `8` ×3
- `f` ×7
- `+ 1` ×3
- `0` ×6
- `t b b f` ×3
- `t f b b` ×3
- `route list float bang`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc`
- `read -resize \$1 \$2-sampleDataL \$2-sampleDataR`
- `unpack f f f`
- `expr if ($f1 == 1 \, 1 \, 2)`
- `pack f f f f f f f f f f f`

