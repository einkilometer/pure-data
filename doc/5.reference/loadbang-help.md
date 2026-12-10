# loadbang-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/loadbang-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/loadbang-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/loadbang-help.pd.txt#L1>

_27 Objekte · 2 Verbindungen · Tiefe 1 · 2 Canvas-Ebene(n)_

## Beschreibung

updated for Pd version 0.47
NONE, f 26
bang - when loading the patch.
NONE
- send a "bang" when loading the patch.
<= click
see also:
The [loadbang] object outputs a "bang" message when the containing patch is opened as a document or included in another patch as an abstraction., f 66
[loadbang] objects within abstractions send their "bang" messages before [loadbang] objects in the calling patch. Otherwise , the order in which the "bangs" are sent from two [loadbang] objects is undefined., f 66
- send a "bang" when loading the patch
You can force a [loaddbang] to fire if you send a 'loadbang' message to the patch (see 'pd-messages' in the 'see also' section below)., f 35
Note that [loadbang] also fires a bang when it is first created in a patch. A hint if you need it to resend a bang when editing a patch is just to recreate the object., f 66

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

loadbang #0
└─▶ msg „123“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ floatatom  (inlet 0: Wert)
```

