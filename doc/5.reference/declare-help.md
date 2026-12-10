# declare-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/declare-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/declare-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/declare-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 54 |
| Verbindungen | 7 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 3 |

## Beschreibung

-lib
-stdlib
-path
-stdpath
BUG: The name "-stdpath" is confusing , as it has a quite different effect from "-stdpath" on the pd command line., f 66
updated for Pd version 0.52
It is a current best practice to just use [declare] instead of permanently adding paths to the user search paths or libs to startup. With [declare] you can better manage and avoid conflicts with externals from different libraries that have the same name by using it to call the right library you want., f 74
(For any of these you may use a full pathname such as "/tmp/dir" or , in Windows , "C:/garbage" instead of a relative path)., f 64
this window opens the html manual link via the [pdcontrol] object., f 25
earlier (buggy)
new (correct)
Compiled external libraries come either as a single binary pack (the "classic" library format) or as a set of separate binaries and/or abstractions. A single binary pack is what we refer to as a 'library' and needs to be pre loaded - whereas external libraries that have separate binaries/abstractions can be loaded by simply adding its directory to the search path. Adding a directory to the path is also needed if you want to load things like audio and text files that are in it., f 78
NONE
-path <symbol> - add to search path , relative to the patch or user paths., f 73
-stdpath <symbol> - add to search path , relative to Pd (the 'extra' folder)., f 76
-lib <symbol> - load a library , relative to the patch or user paths., f 72
-stdlib <symbol> - load a library , relative to Pd (the 'extra' folder)., f 75
- set search path and/or libraries for the patch., f 68
<= click
For instance , if you put abstractions and/or other supporting files in a subdirectory "more" , you can put an object [declare -path more] to make sure Pd sees them when the patch is loaded. Or , if you have files installed in the directory extra/stillmore (in the Pd installation) you can get it using [declare -stdpath stillmore]., f 78
WARNING: as of version 0.47 , "-path" and "-stdpath" inside abstractions take effect only within those abstractions. If Pd's compatibility version is set to 0.46 or earlier the old (buggy) behavior takes effect., f 42
<-- click to open Pd's manual , chapter 4
- set search path and/or libraries for the patch
example loading 2 paths
load library relative to the patch , user paths or 'extra', f 68
add search path relative to the patch , user paths or 'extra', f 68
add search path relative to 'standard' path (the 'extra' folder), f 68
load library relative to 'standard' path (the 'extra' folder), f 68
The [declare] object adds one or more directories as a search path and/or pre-loads one or more libraries in preparation for loading a patch from a file. The usage is "declare [-flag value] [-flag value] ..." where the flag can be:, f 78
no error is given if the paths don't exist
The "-path" and "-lib" flags will fall back to the other search paths if the relative path to the patch does not exist. To avoid checking further , use an explicit relative path by prepending "./" or "../" to the path or lib name. If you don't do it , the other search paths will be (in order of priority): the user added search paths (set in "Preferences => Path") and , lastly , the standard path (a.k.a the 'extra' folder) , which is also searched with '-stdpath'/'-stdlib' (but only this folder is searched in this case)., f 77
Paths declared with '-path' will have top search priority when loading the patch. Next priority is the relative path , then user added search paths and finally the standard path (a.k.a the 'extra' folder)., f 74
Since the 'extra' folder is part of the search path but last in priority , you can use [declare -stdpath ./] to ensure it has search priority. Note that the order you specify '-path' flags also specify the search priority., f 74
Note however that while [declare] only adds search paths for the owning patch , when you load a library (via startup or [declare]) all externals get preloaded and prevail even in other patches with priority. This may cause some issues and you may need to adopt slash declarations to find an external with the same name in a given path (as in [library/objectname].) These are edge cases anyway and for more details on how external loading works in Pd , please refer to the chapter 4 of Pd's manual., f 74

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

bng
└─▶ Unterpatch #10  (inlet 0: je nach Inhalt)

msg „0.46“
└─▶ msg „; pd compatibility \$1“  (inlet 0: Bang löst Ausgabe aus)

msg „0.47“
└─▶ msg „; pd compatibility \$1“  (inlet 0: Bang löst Ausgabe aus)
```

## Objekte

- `declare` ×2
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000`
- `inlet`
- `pdcontrol` ×2
- `dir`
- `browse \$1/../1.manual/resources/chapter4.htm`
- `\; pd compatibility \$1`
- `0.46`
- `0.47`
- `cnv 1 1125 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 600 5 empty empty INLETS/OUTLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 5 600 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 2 600 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 1 600 1 empty empty flags: 8 12 0 13 #7c7c7c #000000 0`
- `declare -path path1 -path path2`

