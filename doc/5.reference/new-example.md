# new-example

Pure Data documentation (doc) / 5.reference · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/new-example.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/new-example.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/new-example.pd.txt#L1>

_376 Objekte · 166 Verbindungen · Tiefe 4 · 33 Canvas-Ebene(n)_

## Beschreibung

turn DSP engine on/off
set compatibility to Pd 0.52
set to Pd 0.49
For example , check the help file of:, f 18
milliseconds:
--- 10 sec ---
<-- DSP on/off (make sure it is on)
<-- set other lengths
<--
<-- white noise generator
stops the --> recording, f 13
records to the array -->
<-- amplitude modulation
Pd is mostly used to generate and process things in realtime
This is very useful if you want to process a pre recorded
<-- start recording
<-- time amount to render (5 seconds), f 19
tells pd to 'fast-forward' and render the given amount
sends a bang --> after the given time amount, f 16
UNSAVED PATCHES WILL BE LOST!!!, f 16
Here are some more messages Pd receives that may be useful.
WARNING: the "quit" message quits and closes Pd!!!,
The 'perf 1' message turns "performance" mode on ,
The "menunew" message generates a new empty Pd file
And here are some more messages:, f 12
Note that even in this mode the "quit" message to Pd
The 'exit' message is equally dangerous , but it 'politely'
ALSO DANGEROUS -->
(SAFER)
<-- get current directory
<-- get current directory
The "open" message opens a Pd file and takes two symbols
<-- Only try this if you know what you're doing!,
'vis' (without args) will stop the GUI. This may seem
see also:
The 'obj' message creates objects boxes. It needs to
IEMGuis can be created as objects (such as [bng] for
The arguments for the float/number/list boxes are the
click =>
click these:
The 'msg' message creates message boxes. After a pair
The 'floatatom' , 'symbolatom' and 'listbox' message
The 'text' message creates a comment. After a pair of
Arguments are ; - width (default 0 if created like
show/hide
add data structure scalar 'ds' (see [pd ds]) and 3
clean it up
click to open =>
read/write from/to text (see [pd ds2])
For more on Data Structures , check section 4.data.structures
Note you can also use "\$0" to give local names to subpatches.
The 'read' and 'write' messages can be used to import
<-- open first example of the 4.data.structures section
clear , create objects and show window:
connect object's 0 (bang) first outlet to object's
connect object's 0 (bang) first outlet to object's
same syntax.
You can connect a pair of objects by using two pairs
The object's number is defined by its order of creation
Being aware of an object number can be hard and tricky.
opens a dialog for you to choose where to save., f
In this example we are sending messages to the main
Now add something
<-- choose a directory
this will save and create the patch in the chosen directory.
Note that Pd won't ask you to save changes if they
Closes the patch but asks you to save if changes were
So first let's send a message to Pd to open a new patch/canvas
Other messages (saving a patch):, f 17
You can connect and disconnect boxes. See subpatch
For reference , please check the help file of -->,
&
Many of the menu entries in Pd (for instance , when
fire [loadbang] <-- objects, f 15
A 'loadbang' message will make [loadbang] objects output
Note that creating a [loadbang] object itself via dynamic
You can create abstractions just like you would create
The 'loadbang' message will fire [loadbang] objects
show/hide
show/hide
A 'vis 1' message shows the window while 'vis 0' hides
show/hide
The thing is that an abstraction is a pd file that's
<-- first open file, f 11
In the cases of abstractions and patch files you also
clear , read , write , scalar (Data Structures) and
Let's start with the simple "vis" message:, f 21
You can communicate with a Pd window by sending messages
Use the "goprect" message to set respectively the horizontal
resizing-GOP-subpatches:
Handling abstractions and loadbangs:, f 22
The set-tracing message is useful for debugging with
The message "dsp 1" turns DSP on and "dsp 0" turns it
when DSP is turned on
when DSP is turned off
You can get a bang message sent by Pd when DSP starts
<-- DSP on/off
see also:
These messages are used in the helper abstraction below
Note that the you get a bang from 'pd-dsp-started' not
The "fast-forward" message to Pd allows batch processing.
Here are some other useful --> messages you can send
Open the following subpatch for documentation on how
Objects that change their behavior according to the
Pd sends you bangs when DSP is turned on or off ,
selection
background
foreground
Set RGB values in the sliders
The foreground color affects all boxes but iemguis
GOP
The selection color affects the outline and text of
set colors -->
(default)
Note that letters can be either lower or upper case.
You can also set colors via startup with the "-send"
('GOP' is left unchanged).
With the "colors" message you can set colors for foreground
Message to set Pd's colors , see -->
updated for Pd version 0.56

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl #11
└─▶ msg „; pd set-tracing \$1“  (inlet 0: Bang löst Ausgabe aus)

msg „compatibility 0.49“
└─▶ send pd #24  (inlet 0: Nachricht)

tgl #28
└─▶ msg „dsp \$1“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ send pd #25  (inlet 0: Nachricht)
```

