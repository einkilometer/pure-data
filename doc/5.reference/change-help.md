# change-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/change-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/change-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/change-help.pd.txt#L1>

_35 Objekte · 7 Verbindungen · Tiefe 1 · 2 Canvas-Ebene(n)_

## Beschreibung

updated for Pd version 0.27
creation argument initializes first value
set the value
if different from current value , output and set
float -
bang -
output current value., f 46
set <float> -
set the value., f 46
float - unrepeated value., f 54
input value (repeated numbers are filtered).
1) float - initial value (default 0)., f 54
- eliminate repeated numbers
<= click
- eliminate repeated numbers
<-- resending the same number doesn't output
The [change] object outputs its input only when it changes. You can "set" the current value , or bang to force output.
<-- output current value

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

floatatom #8
└─▶ msg „set \$1“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ change 6.5  (inlet 0: Wert)
        └─▶ floatatom #0  (inlet 0: Wert)
            └─▶ print change  (inlet 0: beliebige Nachricht)

bng #13
└─▶ floatatom #9  (inlet 0: Wert)
    └─▶ change 6.5  (inlet 0: Wert)

bng #19
└─▶ change 6.5  (inlet 0: Wert)
```

