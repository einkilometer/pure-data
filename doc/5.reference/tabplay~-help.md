# tabplay~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabplay~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabplay~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabplay~-help.pd.txt#L1>

_112 Objekte · 36 Verbindungen · Tiefe 2 · 9 Canvas-Ebene(n)_

## Beschreibung

"set" message permits you to switch between arrays
"bang" or 0 plays whole sample
play starting at 48000th sample
play starting at beginning for 48000 samples
play from 48000 through 45099 (1000 samples)
updated for Pd version 0.43
stop playing (outputs zeros when stopped)
see also:
load table
You can also load '\$0' in a float object and send it to a message that works like a send to send messages to an array., f 40
click to set name
You can use "\$0" in an array name and if you need to set the array name you can load it in a symbol object , since "\$0" doesn't work in messages., f 70
<- array with local name, f 13
'\$0' - the patch ID number used to force locality in Pd - is widely used in send/receive names as well as array names. This is especially useful in abstractions so each copy has local names instead of global., f 70
open subpatch to see how to deal with '\$0', f 21
bang -
float -
list -
1st element sets starting sample and 2nd element sets duration in samples.
stop -
stop playing (outputs zeros when stopped)., f 53
- play back from tables (non-transposing).
sets starting sample and starts playing.
plays the whole table(s) - same as '0'.
set <list> -
signal(s) - one or more channel with audio from tables.
bang - bang when finished playing the tables., f 54
1) list - sets tables with audio to play.
sets tables with audio to play., f 53
<= click
<-- click to open examples.
See also and the "array" examples from the section 2 of Pd's tutorial:, f 39
<-- bang when finished playing the table
load tables
[tabplay~] generates multichannel signals if you give it more than one argument. Each channel then corresponds to an argument/table. The "set" message can also replace more than one table name. Note that the arrays do not need to be of the same length and , in which case the bang output is only sent when reaching the end of the largest table., f 86
mutichannel signal support ----------->, f 20
- play back from tables (non-transposing)
argument initializes array name
The [tabplay~] object plays a sample , or part of one , with no transposition or interpolation. It is cheaper than [tabread4~] and there are none of [tabread4~]'s interpolation artifacts. This also means it is less flexible and can only play samples that have the same sample rate that Pd is running., f 62

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „0 48000“
└─▶ tabplay~ sample-table  (inlet 0: Tabellenname)
    ├─▶ output~  (inlet 0: Signal)
    └─▶ bng #16  (inlet 0: beliebige Nachricht → Bang)

msg „48000“
└─▶ tabplay~ sample-table  (inlet 0: Tabellenname)

msg „48000 1000“
└─▶ tabplay~ sample-table  (inlet 0: Tabellenname)

msg „stop“
└─▶ tabplay~ sample-table  (inlet 0: Tabellenname)

msg „set sample“
└─▶ tabplay~ sample-table  (inlet 0: Tabellenname)

loadbang
└─▶ msg „read ../sound/bell.aiff sample-table“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ soundfiler #3  (inlet 0: Dateiname (read))

bng #32
└─▶ tabplay~ sample-table  (inlet 0: Tabellenname)
```

