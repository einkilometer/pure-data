# spigot-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/spigot-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/spigot-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/spigot-help.pd.txt#L1>

_28 Objekte · 5 Verbindungen · Tiefe 1 · 2 Canvas-Ebene(n)_

## Beschreibung

- pass or block messages
control: nonzero to pass messages , zero to stop them, f 28
updated for Pd version 0.38
optional arg sets the initial state (0 by default), f 29
<= click
- pass or block messages
float - nonzero to pass messages , zero to stop them.
anything - any message to pass or not., f 55
1) float - initialize right inlet., f 52
anything - any input message if spigot is opened.
[spigot] passes messages from its left inlet to its outlet , as long as a nonzero number is sent to its right inlet. When its right inlet gets zero , incoming messages are "blocked" i.e. , ignored.

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „0.5 1000“
└─▶ spigot #9  (inlet 0: Nachricht)
    └─▶ print  (inlet 0: beliebige Nachricht)

msg „walk the cat“
└─▶ spigot #9  (inlet 0: Nachricht)

tgl
└─▶ spigot #9  (inlet 1: 0 = blockiert, ungleich 0 = durch (kalt))

bng
└─▶ spigot #9  (inlet 0: Nachricht)
```

