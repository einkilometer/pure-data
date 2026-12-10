# textfile-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/textfile-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/textfile-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/textfile-help.pd.txt#L1>

_64 Objekte · 15 Verbindungen · Tiefe 1 · 2 Canvas-Ebene(n)_

## Beschreibung

read a file
write one
see also:
go to beginning
write a file , terminating lines only with carriage return (omitting semicolons.) You can read files this way too , in which case carriage returns are mapped to semicolons., f 42
empty the object
add a message
You can also use this object simply for storing heterogeneous sequences of lists., f 27
clear and then add one message
add an unterminated message
To record textual messages and save them to a file , first send "clear" to empty the qlist and "add" to add messages (terminated with semicolons.) The message , "add2" adds a list of atoms without finishing with a semicolon in case you want to make variable-length messages., f 27
debugging printout
updated for Pd version 0.33
- read and write text files
(newer and better replacement for textfile)
rewind - go to beginning (and stop)., f 59
print - print contents to Pd window., f 58
bang - when reaching the end of sequence.
- read and write text files
anything - lines stored in the textfile object.
bang - output a whole line and go to the next, f 57
clear - empty the textfile., f 58
add <anything> - add a message to textfile., f 67
add2 <anything> - add a message but don't terminate it., f 68
set <anything> - clear and add a message to textfile., f 67
read <symbol , cr> - read a file (with optional 'cr' argument)., f 70
write <symbol , cr> - write to a file (with optional 'cr' argument)., f 71
NONE
<= click
output lines in sequence., f 27
output a bang when you hit the end of the sequence.
<--
you can click on the object to edit its contents (like [text define]), f 36
output a whole line and go to the next
The [textfile] object reads and writes text files to and from memory. You can read a file and output sequential lines as lists , or collect lines and write them out. You can use this object to generate "models" for Gem , for instance., f 27

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „rewind“
└─▶ textfile #5  (inlet 0: Dateiname)
    ├─▶ print line  (inlet 0: beliebige Nachricht)
    └─▶ bng #36  (inlet 0: beliebige Nachricht → Bang)
        └─▶ print done  (inlet 0: beliebige Nachricht)

msg „write /tmp/textfile2.txt cr“
└─▶ textfile #5  (inlet 0: Dateiname)

msg „clear“
└─▶ textfile #5  (inlet 0: Dateiname)

msg „set 2 4 6 8“
└─▶ textfile #5  (inlet 0: Dateiname)

msg „add cis boom bah“
└─▶ textfile #5  (inlet 0: Dateiname)

msg „add2 bang“
└─▶ textfile #5  (inlet 0: Dateiname)

msg „print“
└─▶ textfile #5  (inlet 0: Dateiname)

bng #39
└─▶ textfile #5  (inlet 0: Dateiname)

msg „read /tmp/textfile.txt cr“
└─▶ textfile #5  (inlet 0: Dateiname)

msg „write textfile.txt“
└─▶ textfile #5  (inlet 0: Dateiname)

loadbang
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

