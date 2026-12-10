# bang-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/bang-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/bang-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/bang-help.pd.txt#L1>

_31 Objekte · 4 Verbindungen · Tiefe 1 · 2 Canvas-Ebene(n)_

## Beschreibung

The [bang] object outputs a "bang" message for whatever message it receives., f 46
updated for Pd version 0.27
- abbreviation
<= click
NONE, f 44
anything - any message outputs a bang., f 48
bang - a bang message for any input message.
- converto to a "bang" message.
see also:
This is quite similar to a bang message or bang GUI. The difference is that you can't click on it., f 40
It's about the same as using [trigger bang] as well , but it's a tiny bit more efficient than all previous options (not that it makes a big difference in real life)., f 40
- convert to a "bang" message

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „walk the cat“
└─▶ bang #3  (inlet 0: beliebige Nachricht → Bang)
    ├─▶ print  (inlet 0: beliebige Nachricht)
    └─▶ bng #4  (inlet 0: beliebige Nachricht → Bang)

msg „45“
└─▶ bang #3  (inlet 0: beliebige Nachricht → Bang)
```

