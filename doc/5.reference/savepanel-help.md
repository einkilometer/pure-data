# savepanel-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/savepanel-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/savepanel-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/savepanel-help.pd.txt#L1>

_35 Objekte · 6 Verbindungen · Tiefe 1 · 2 Canvas-Ebene(n)_

## Beschreibung

see also:
- query you for the name of a file to create
bang -
symbol -
- query you for the name of a file to create.
open dialog window to choose a file name to save to.
NONE, f 45
symbol - file name., f 54
set starting directory and open dialog window., f 50
<= click
Starts dialog in specified directory, f 19
updated for Pd version 0.55-0
Start in home directory
Open "save as" dialog in current patch's directory
When [savepanel] gets a "bang" a "Save As" file browser appears on the screen. You then to specify a filename , and a symbol with the full patch is sent to the outlet., f 73
You can use this object for setting a filename to objects like [soundfiler] , [writesf~] and others.

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „symbol /tmp“
└─▶ savepanel #2  (inlet 0: Bang)
    └─▶ symbolatom  (inlet 0: Symbol)
        └─▶ print  (inlet 0: beliebige Nachricht)

msg „symbol ../“
└─▶ savepanel #2  (inlet 0: Bang)

bng
└─▶ savepanel #2  (inlet 0: Bang)

msg „symbol ~“
└─▶ savepanel #2  (inlet 0: Bang)
```

