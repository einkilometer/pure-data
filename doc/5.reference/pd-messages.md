# pd-messages

Pure Data documentation (doc) / 5.reference · `External / Abstraktion`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/pd-messages.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/pd-messages.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/pd-messages.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 378 |
| Verbindungen | 178 |
| Verschachtelungstiefe | 4 |
| Canvas-Ebenen | 33 |

## Beschreibung

turn DSP engine on/off
The 'compatibility' message takes a version number and sets the behavior of some objects back to that particular version. This can be useful in some cases if you want to guarantee that your patch will work in the same way as in the version you created it. This is because sometimes a new version of Pd may promote a change in the behavior of the object (usually to fix a bug) that can also break or change the result of a patch., f 62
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
Pd is mostly used to generate and process things in realtime , nonetheless , the "fast-forward" message allows you to 'render' an amount of audio faster than realtime (and as fast as your CPU can handle) - this is also called 'batch processing'. In this example we use it to record 6 seconds of amplitude modulated white noise into an array., f 76
This is very useful if you want to process a pre recorded audio in a Pd patch or to generate an audio file with a generative (or automated) patch. You can also use [soundfiler] to export to a sound file or directly use [writesf~] instead. The 'fast-forward' message takes a time in milliseconds to fast forward to. Check the example below., f 76
<-- start recording
<-- time amount to render (5 seconds), f 19
tells pd to 'fast-forward' and render the given amount of time in ms, f 37
sends a bang --> after the given time amount, f 16
UNSAVED PATCHES WILL BE LOST!!!, f 16
Here are some more messages Pd receives that may be useful., f 30
WARNING: the "quit" message quits and closes Pd!!!, f 20
The 'perf 1' message turns "performance" mode on , and 'perf 0' turns it off. In performance mode , a "close this window?" message appears when you try to close an unmodified patch. Also , a "really quit?" message appears when you try to quit Pd and no changes have been made to the patch., f 58
The "menunew" message generates a new empty Pd file (but doesn't save it to disk unless you save the file.) It takes two symbols , the first is the Pd filename and the second is the directory where it will be saved. This is also another form of dynamic patching (see next section on parent patch)., f 51
And here are some more messages:, f 12
Note that even in this mode the "quit" message to Pd will still mercilessly quit the Pd application., f 29
The 'exit' message is equally dangerous , but it 'politely' asks the scheduler to quit , closing properly all canvases. The 'verifyquit' message quits Pd but verifies if there are unsaved changes , so it's safer!
ALSO DANGEROUS -->
(SAFER)
<-- get current directory
<-- get current directory
The "open" message opens a Pd file and takes two symbols , the first is the Pd filename and the second is the directory where it lives. You can use this to open desired patches from within a patch - a.k.a "dynamic patching" (see next section on parent patch)., f 54
<-- Only try this if you know what you're doing!, f 24
'vis' (without args) will stop the GUI. This may seem like Pd stopped , but the process is still running. You can restart the GUI by sending a 'vis <path>' message , with <path> being Pd's base directory (where 'tcl/pd-gui.tcl' is located)., f 62
see also:
The 'obj' message creates objects boxes. It needs to be followed by a pair of x/y coordinates and then the object name followed by creation arguments (if necessary)., f 60
IEMGuis can be created as objects (such as [bng] for bang as the example below). An argument list is not documented yet , you can check the source code but it also makes sense to connect a receive object to it and set its parameters with the documented methods (it's surely more readable).
The arguments for the float/number/list boxes are the same. Just note that the limit values are invalid for the symbol box., f 39
click =>
click these:
The 'msg' message creates message boxes. After a pair of x/y coordinates you can specify the message's content.
The 'floatatom' , 'symbolatom' and 'listbox' message create , respectively , number , symbol and list boxes. After a pair of x/y coordinates you can specify arguments (see below).
The 'text' message creates a comment. After a pair of x/y coordinates you can specify the comment's content., f 60
Arguments are ; - width (default 0 if created like this) ; - lower limit (default 0) ; - higher limit (default 0) ; - label position (0 <default>: left , 1: right , 2: top , 3: bottom) ; - label symbol (default empty symbol) ; - receive symbol (default empty) ; - send symbol (default empty) ; - font size (default: 0 <auto>), f 42
show/hide
add data structure scalar 'ds' (see [pd ds]) and 3 fields., f 30
clean it up
click to open =>
read/write from/to text (see [pd ds2])
For more on Data Structures , check section 4.data.structures in Pd's tutorial examples., f 61
Note you can also use "\$0" to give local names to subpatches. In this case we need to use [send] (as "\$0" doesn't work in messages)., f 61
The 'read' and 'write' messages can be used to import and export contents of a window , which is something used for Data Structures. A 'scalar' message adds a Data Structure scalar to the window. The 'clear' message clears the contentes of a window whatever they are (objects , Data Structures , arrays , anything)., f 61
<-- open first example of the 4.data.structures section
clear , create objects and show window:
connect object's 0 (bang) first outlet to object's 1 (float) first inlet., f 38
connect object's 0 (bang) first outlet to object's 1 (float) first inlet., f 38
same syntax.
You can connect a pair of objects by using two pairs of numbers. The first pair identifies the object number and the outlet number. The second pair identifies the object number and inlet number to connect to. The 'disconnect' message has the same syntax., f 67
The object's number is defined by its order of creation (indexed from 0). Every element in the patch counts (number boxes , message boxes , arrays and even comments). Inlets and outlets are also indexes from 0 , by the way., f 67
Being aware of an object number can be hard and tricky. The best way to control this is start a patch or subpatch from scratch. This way , you can more easily know the number of the object by the order they were created., f 67
opens a dialog for you to choose where to save., f 24
In this example we are sending messages to the main window of a different patch that we first create.
Now add something
<-- choose a directory
this will save and create the patch in the chosen directory. It'll also rewrite if it's already saved/created., f 40
Note that Pd won't ask you to save changes if they were made via dynamic patching. To make sure it asks you , you can use the 'dirty 1' message. Conversely , 'dirty 0' makes Pd ignore changes you made and doesn't ask you to save when you close the patch., f 47
Closes the patch but asks you to save if changes were made (see considerations below)., f 48
So first let's send a message to Pd to open a new patch/canvas in a directory of your choosing. Note that the file isn't saved or created yet in your hard drive., f 34
Other messages (saving a patch):, f 17
You can connect and disconnect boxes. See subpatch below:, f 30
For reference , please check the help file of -->, f 26
&
Many of the menu entries in Pd (for instance , when you create an object or message box) end up causing Pd to send a message to a named canvas. We can abuse this and also use such messages to control a canvas from a patch. See example below for how to create 'boxes'., f 62
fire [loadbang] <-- objects, f 15
A 'loadbang' message will make [loadbang] objects output a bang. This is useful because when you create abstractions that contain a [loadbang] object (like [rev3~]) , they don't get fired - so you have to force fire a 'loadbang' after they get created. One way to do this is to send the loadbang message to the abstraction file name.
Note that creating a [loadbang] object itself via dynamic patching doesn't make it fire up either. So you probably want to send a 'loadbang' message afterwards.
You can create abstractions just like you would create any other object in Pd. All you need to do is have the name of the abstraction as the object name followed by arguments if needed or desired. In this example we load [rev3~] , an abstraction from the 'extra' library.
The 'loadbang' message will fire [loadbang] objects that are placed in the canvas and also in subwindows of that canvas , but not other loadbang objects elsewhere. Hence , sending a loadbang message to this window will fire a loadbang in [rev3~] and in [pd loadbang-example] (as well as in this window of course)., f 57
show/hide
show/hide
A 'vis 1' message shows the window while 'vis 0' hides it (so it doesn't get closed). In order to send messages to a subpatch name , you need to precede its name with 'pd-'.
show/hide
The thing is that an abstraction is a pd file that's loaded in another patch , so nothing differs in respect to other pd files that are opened but not loaded as abstractions. Let's , for instance , open an arbitrary .pd file from Pd's control tutorial (05.counter.pd) and communicate with it.
<-- first open file, f 11
In the cases of abstractions and patch files you also need to precede the file name with 'pd-' , but you also have to end it with the '.pd' extension (actually the extension is part of the window name , so nothing is really different). Let's check this in practice with the [rev1~] abstraction., f 61
clear , read , write , scalar (Data Structures) and "\$0":, f 34
Let's start with the simple "vis" message:, f 21
You can communicate with a Pd window by sending messages to the name of the pd file (which communicates to the main window of a patch or abstraction). You can also communicate with a subpatch's window. This will be shown shortly but note first that you can also name any window (main or subpatch) with [namecanvas] or , alternatively , use [pdcontrol] to send the same messages here documented., f 65
Use the "goprect" message to set respectively the horizontal margin , the vertical margin , the width and height of a GOP ("Graph-On-Parent) rectangle. The width and height are optional so you can just set the margin if you want to., f 49
resizing-GOP-subpatches:
Handling abstractions and loadbangs:, f 22
The set-tracing message is useful for debugging with the [trace] object. Check its help file., f 47
We can use both the [send] object or message boxes to send messages to Pd. Here are some messages that makes sense for you to send to Pd from within a patch. Conversely , you can also send Pd these messages via Pd's command line., f 62
The message "dsp 1" turns DSP on and "dsp 0" turns it off., f 32
when DSP is turned on
when DSP is turned off
You can get a bang message sent by Pd when DSP starts or stops if you receive from 'pd-dsp-started' and 'pd-dsp-stopped'., f 65
<-- DSP on/off
see also:
These messages are used in the helper abstraction below to set the toggle according to the DSP state. This abstraction is used in Pd's documentation. Open it to check it out.
Note that the you get a bang from 'pd-dsp-started' not only when audio is turned on , but whenever the DSP chain gets updated , as with new audio connections , changes in settings such as a new sample rate or when the patch is saved. Check the help file of [samplerate~] that uses this feature to output the sample rate whenever it changes., f 63
The "fast-forward" message to Pd allows batch processing. Open --> the subpatch for an example., f 33
Here are some other useful --> messages you can send to Pd., f 30
Open the following subpatch for documentation on how to send messages to a patch window:, f 45
Objects that change their behavior according to the set compatibility have that information in their help files.
Pd sends you bangs when DSP is turned on or off , see -->, f 28
selection
background
foreground
Set RGB values in the sliders
The foreground color affects all boxes but iemguis and arrays , which have their own foreground colors. The background affects the window canvas , but iemguis also have their own background colors., f 43
GOP
The selection color affects the outline and text of boxes. The GOP rectangle represents the viewing area of a GOP subwindow (like the ones below , open them to check it out)., f 43
set colors -->
(default)
Note that letters can be either lower or upper case., f 17
You can also set colors via startup with the "-send" flag , for instance: -send "pd colors #cccccc #800080 #ff00ff #ff0000", f 36
('GOP' is left unchanged).
With the "colors" message you can set colors for foreground , background , selection and (optionally) GOP rectangle (if not set , it remains the same). This is still experimental and might change in the future. It's not yet incorporated in Pd's preferences as it certainly should be and not fully implemented/integrated in the Pd GUI system. You must use RGB values in hexadecimal starting with "#". The default values for these are "#000000" (black) , "#ffffff" (white) , "#0000ff" (blue) and "#ff0000" (red). The letters in the hexadecimal symbols can be either lower or upper case., f 88
Message to set Pd's colors , see -->
updated for Pd version 0.56

## Ablauf

> **Wie das zu lesen ist:** jede Zeile ist eine Verbindung im Patch —
> links das sendende Objekt, rechts das empfangende. `(inlet N: …)` nennt den
> Eingang, an dem die Verbindung landet, und was er bedeutet. Die Einrückung
> zeigt, was das angesprochene Objekt daraufhin weiterreicht; ein Objekt kann
> mehrere Ausgänge haben, deshalb entstehen Bäume.
>
> Pd setzt bei mehreren Eingängen zuerst den **rechten** und löst mit dem
> **linken** die Ausgabe aus („heiß“/„kalt“) — diese Reihenfolge ist Teil der
> Funktion eines Patches, nicht bloß eine Zeichenreihenfolge.

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl #12
└─▶ msg „; pd set-tracing \$1“  (inlet 0: Bang löst Ausgabe aus)

msg „compatibility 0.49“
└─▶ send pd #25  (inlet 0: Nachricht)

tgl #30
└─▶ msg „dsp \$1“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ send pd #27  (inlet 0: Nachricht)
```

## Objekte

- `dsp \$1`
- `\; pd dsp 0`
- `\; pd dsp 1`
- `\; pd compatibility 0.52`
- `wrap~`
- `trace`
- `\; pd set-tracing \$1`
- `tgl 19 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000 0 1` ×8
- `stop`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×5
- `trigger float float bang, f 25`
- `fast-forward \$1`
- `send pd` ×4
- `delay`
- `5 0 8000 0 - - - 0`
- `tabwrite~ fast-forward`
- `noise~`
- `*~`
- `\; pd dsp \$1` ×2
- `set-dsp-tgl` ×2
- `5000`
- `osc~ 0.25`
- `pdcontrol` ×6
- `dir` ×4
- `\; pd verifyquit`
- `cnv 15 300 80 empty empty empty 20 12 0 14 #f88c7c #404040 0`
- `\; pd perf \$1`
- `tgl 22 0 empty empty empty 0 -10 0 12 #dfdfdf #000000 #000000 0 1`
- `\; pd open clone-abs-a.pd \$1`
- `\; pd menunew new-patch.pd \$1`
- `\; pd exit`
- `cnv 15 198 45 empty empty empty 20 12 0 14 #f88c7c #404040 0`
- `\; pd vis`
- `\; pd quit`
- `samplerate~` ×2
- `send`
- `namecanvas` ×2
- `message`
- `cnv 15 242 27 empty empty Messages\ you\ can\ send\ to\ Pd: 11 14 0 14 #e0e0e0 #404040 0`
- `cnv 15 420 27 empty empty Messages\ you\ can\ send\ to\ Patch\ windows\ (canvases) 15 14 0 14 #e0e0e0 #404040 0`
- `cnv 15 420 27 empty empty (aka\ Dynamic\ patching): 117 12 0 14 #e0e0e0 #404040 0`
- `send pd-creating-boxes`
- `obj 470 35 float 5`
- `msg 470 80 a message box`
- `floatatom 470 120 \, symbolatom 470 140 \, listbox 470 160, f 19`
- `text 470 190 a comment`
- `obj 470 225 bng`
- `\; pd-creating-boxes floatatom 100 570 7 -40 40 3 label r-sym s-sym 16, f 26`
- `clear`
- `vis \$1` ×5
- `plot bazoo 700 3 10 20 20`
- `drawpolygon q 4 0 0 20 z z -5 10 20`
- `struct template-toplevel float x float y float z float q array bazoo template-element`
- `drawpolygon 10 2 5 0 0 -5 -5 0 0 5 5 0`
- `struct template-element float x float y float w`
- `filledcurve 990 0 1 0 0 50 0 50 50 0 50`
- `drawcurve 0 1 15 15 20 15 20 20 15 20 15 15`
- `drawcurve 0 1 30 15 35 15 35 20 30 20 30 15`
- `filledcurve 999 0 1 10 25 25 45 40 25 25 35 10 25`
- `struct ds float x float y symbol sym`
- `drawsymbol sym 55 25 0`
- `scalar ds 225 225 -hi_there!!`
- `read ds-text.txt`
- `write ds-text-2.txt`
- `loadbang` ×13
- `s pd-\$0-DS-example`
- `inlet` ×2
- `\; pd open 01.introduction.pd \$1/../4.data.structures`
- `send pd-connect-boxes`
- `clear \, obj 70 40 bng \, obj 70 80 float 5 \, floatatom 70 120 \, vis 1, f 40`
- `connect 0 0 1 0`
- `connect 1 0 2 0`
- `clear \, vis 0` ×2
- `disconnect 0 0 1 0 \, disconnect 1 0 2 0`
- `menusave`
- `menusaveas`
- `menuclose`
- `text 100 100 very nice`
- `dirty \$1`
- `bng 19 250 50 0 empty empty empty 0 -10 0 12 #dfdfdf #000000 #000000` ×2

_… 51 weitere Objekt-Typen (siehe .pd.txt)_

