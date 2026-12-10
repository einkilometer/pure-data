# until-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/until-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/until-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/until-help.pd.txt#L1>

_33 Objekte · 9 Verbindungen · Tiefe 1 · 2 Canvas-Ebene(n)_

## Beschreibung

start
start limited to 3 iterations
<= click
NONE, f 52
bang - bangs in a loop., f 49
bang - start loop until a bang reaches the right inlet.
bang - stops the loop.
- bang loop mechanism.
float - set number of iterations in the loop and start it.
WARNING: if you bang an [until] which doesn't have a stopping mechanism , Pd goes into an infinite loop and freezes!
updated for Pd version 0.41
- bang loop mechanism
When receiving a bang at the left inlet , [until] starts a loop in which it outputs "bang" until its right inlet gets a bang which stops it., f 54
If you send [until] a number instead of a bang , it iterates that number of times (if a bang to the right inlet doesn't stop it first). 0 or negative numbers are ignored., f 53

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „3“
└─▶ until #1  (inlet 0: Anzahl)
    └─▶ f  (inlet 0: setzen und ausgeben (heiß))
        ├─▶ + 1  (inlet 0: Wert (heiß))
        │   └─▶ mod 10  (inlet 0: Wert (heiß))
        │       ├─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
        │       └─▶ sel 0  (inlet 0: Wert)
        │           └─▶ until #1  (inlet 1: Start-Bang)
        └─▶ print until  (inlet 0: beliebige Nachricht)

bng
└─▶ until #1  (inlet 0: Anzahl)
```

