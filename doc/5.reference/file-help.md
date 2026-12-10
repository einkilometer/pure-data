# file-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/file-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/file-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/file-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 1098 |
| Verbindungen | 328 |
| Verschachtelungstiefe | 3 |
| Canvas-Ebenen | 53 |

## Beschreibung

details:
click for
read (up to) 1024 bytes
seek to the 3rd byte
seek to the next byte
read the next byte
seek to the 3rd byte
explicit Read-mode
open file for writing (Append mode)
open file for writing (Create (or trunCate) mode), f 27
write some bytes
list of bytes read, f 7
if opening the file or writing to it fails , the file is closed and a bang is sent to the 2nd outlet., f 44
when seeking , the position from the start of the file (or -1 on error) is output here., f 44
seek to the 3rd byte from the "start", f 21
seek to the previous byte ("relative" is an alias for "current"), f 22
seek to the end-of-file
seek to the last byte
seek beyond the end of file
seek to the 10th byte
restrict permissions of the to-be-created file, f 24
seek to the 10th byte from the current position, f 27
- operate on file handles.
open <symbol> - open a file., f 37
float - read number of bytes.
seek <list> - seek file., f 35
close - close file., f 29
symbol - change the associated file-handle.
verbose <float> - set verbosity on or off.
list - data bytes.
bang -
if file can't be opened , end of the file is reached or a read error occurred., f 51
seek <float> - seek output., f 66
creationmode <octal> - restrict permissions of the to-be-created file., f 70
-q: set quiet verbosity., f 63
-v: set loud verbosity., f 63
-m: file creation mode (user/group/other permissions) in octal., f 63
- operate on file handles.
close file, f 5
<-- open file in Write mode
close file, f 5
close
The data you read from or write to a file are lists of bytes , which appear in Pd as lists of numbers from 0 to 255 (using out-of-range numbers or symbols leads to undefined behavior.) The 2nd inlet of the [file handle] object is documented in the [pd file define] subpatch., f 121
- short form for [file handle].
If the file cannot be opened , a bang is sent to the 2nd outlet. When the end of the file is reached or a read error occurred , the file is closed and a bang is sent too., f 85
pos
less verbose (quiet)
more verbose (loud)
file creation mode (user/group/other permissions) in octal.
error reporting on the Pd-console
via flags:
via a message:
restricted permissions of created files:
via a message:
the creation mode only affects files that are created after the mode has been set.
the actual permissions of the created file also takes the umask into account. this might be ignored by the underlying filesystem.
via creation flags:
reading files:
writing files:
no match (files with an empty filename...)
executable files in the Windows-directory
all files/directories starting with a dot (except for the special directories '.' and '..'), f 50
all Pd-files in /tmp/
the '.' directory (not very useful)
all files/directories with a dot in your homedir
all directories in the parent directory
you can use [file glob] to recursively walk a directory tree
get all .pd files from the directory (+subdirs)
get all files from the directory (+subdirs)
if no files are found or an error is encountered , a bang is sent to the 2nd outlet, f 49
- files/dirs starting with a "." only match if the matching pattern explicitly contains the leading dot.
vs
vs
- the special files/dirs "." and ".." only match if requested explicitly , never with a wildcard pattern.
vs
- the behavior of patterns that contain wildcards in a path component other than the last one is *undefined* (and platform dependent). DO NOT USE THIS.
- patterns ending with anything else will match files AND directories
vs
vs
vs
- patterns ending with '/' will ONLY match directories
- the pattern may contain the wildcards '*' (for any number of characters) and '?' (for a single character) in the last path component. no other wildcards are supported.
[file glob] attempts to unify the behavior of wildcard matching on different platforms. as such , it does not support all features of a given pattern matching implementation (or only accidentally)., f 107
the following rules should help you to write patches that use platform independent globbing., f 107
cross-platform notes on globbing:
more:
all files/directories in this directory (that don't start with a dot), f 39
- find pathnames matching a pattern
- find pathnames matching a pattern
-q: set quiet verbosity., f 49
-v: set loud verbosity., f 49
verbose <float> - set verbosity on or off.
symbol - pattern to be found.
list -
found files/directories as a path symbol and type (file <0> or directory <1>)., f 49
bang - if nothing is found or an error occurs.
less verbose (quiet)
more verbose (loud)
error reporting on the Pd-console
via flags:
via a message:
Matching files and directories are sent as lists of <path> (including the search directory) and a <type> identifier that indicates if the path is a file (0) or a directory (1).
- read/write binary files
- find a file in Pd's search-path
- list files in directories
a file that ships with Pd
probably does not exist in Pd's search path
- locate a file
-q: set quiet verbosity., f 49
-v: set loud verbosity., f 49
- locate a file
symbol - file to locate using Pd's search-paths., f 51
verbose <float> - set verbosity on or off., f 60
list - symbol path of located file and directory flag.
symbol - the input symbol if file isn't located.
list <symbol , float> - file name and patch depth level to search., f 65
[file which] tries to locate a file using Pd's search-paths. This includes the same relative path (the folder where the patch lives , and other Pd search paths like the ones set via preferences and/or the [declare] object. If the file is found , the object returns a list in the left outlet with the resolved path and a flag to inform if it is a file (0) or a directory (1) , though this currently only works for filesT If nothing is found , the entry is sent to the right outlet., f 79
directory flag: 0 if file , 1 if directory (currently this only works for files), f 41
note: - currently only the first match is returned
less verbose (quiet)
more verbose (loud)
error reporting on the Pd-console
via flags:
via a message:
The [file which] object takes a symbol with the file name to search , but you can Also provide a list with file name and depth level. The depth level is useful for setting which relative path to search for if the object is used in an abstraction. The default value is '0' , which means relative to this patch. '1' is the parent patch , '2' is the grandparent , and so on., f 79
- create a directory
parent directories are created as needed.
it is not an error , if the requested directory already exists (and is a directory).
create a new directory
create a deep directory
(re)create an existing directory
on error , a bang is sent to the 2nd outlet
on success , the name of the created directory is sent to the 1st outlet, f 36
- create directories
This ensures that a given directory exists by creating it.
- create directories
symbol - directory to be created., f 56
creationmode <octal> - restrict permissions of the created directory., f 70
symbol - created directory on success., f 56
bang - when there's an error creating the directory.
-q: set quiet verbosity., f 63
-v: set loud verbosity., f 63
-m: file creation mode (user/group/other permissions) in octal., f 63
verbose <float> - set verbosity on or off., f 65
less verbose (quiet)
more verbose (loud)
error reporting on the Pd-console
via flags:
via a message:
via a message:
via creation flags:
restricted permissions of created directories:
directory creation mode (user/group/other permissions) in octal.
the actual permissions of the created directory also takes the umask into account. this might be ignored by the underlying filesystem.
the creation mode only affects directories that are created after the mode has been set.
- delete files and directories
NOTE: deleting destroys data. there is no confirmation dialog or anything of that kind., f 74
file or directory to be deleted
recursive deletion
remove the nada/ directory with all its content.
on error , a bang is sent to the 2nd outlet
on success , the deleted path is sent to the 1st outlet
on error , a bang is sent to the 2nd outlet
if nada is a file (rather than a directory) , it will be deleted just so.
------------------
if you are sure that you want to remove an entire directory tree with all the files and subdirectories , you can also remove it *recursively* using the "recursive" message.
verbose <float> - set verbosity on or off.
bang - if an error occurs.
symbol - file or directory to be deleted.
symbol - the deleted path on success.
- remove files and directories.
-q: set quiet verbosity., f 49
-v: set loud verbosity., f 49
- remove files and directories.
less verbose (quiet)
more verbose (loud)
error reporting on the Pd-console
via flags:
via a message:
on success , the deleted path is sent to the 1st outlet, f 28
copies the file 'source' to the new file 'destination'
error reporting
turn error-printout on/off
or via flags:
more verbose
less verbose (quiet)
'destination' can be a file or a directory.
'source' must be a file.
the destination directory must exist and be writable.
-q: set quiet verbosity., f 49
-v: set loud verbosity., f 49
verbose <float> - set verbosity on or off.
bang - if an error occurs.
list - source and destination.
list -
source and destination on success., f 39
- copy a file around.
- copy a file around.
[file copy] duplicates the content of a file to a destination., f 64
source and destination on success
- copy files
- move files
- filename operations
- low-level file operations
select a file
select a directory
some directory
sends a bang to the 2nd outlet , if the path could not be read, f 32
probably not there
on error , a bang is sent to the 2nd outlet
gets the size of a file (in bytes) , as reported by the filesystem. for directories , this will return '0'.
files
directories
fixes
<= click
-q: set quiet verbosity., f 49
-v: set loud verbosity., f 49
verbose <float> - set verbosity on or off.
bang - if an error occurs.
- get size of a file
- check if path is an existing directory
- check if path is an existing regular file
symbol -file or directory name.
float -
true <1> of false <0>., f 39
- get size of a file
- check if path is an existing directory
- check if path is an existing regular file
less verbose (quiet)
more verbose (loud)
error reporting on the Pd-console
via flags:
via a message:
select a file, f 6
select a directory
some directory
probably not there
on error , a bang is sent to the 2nd outlet, f 22
numeric permissions (the more common form is the octal representation), f 37
boolean values whether the path is a file/directory/symlink
numeric user-id & group-id of the file
last modification resp. access time, f 19
file size (for regular files/symlinks , 0 for directories , -1 otherwise), f 38
symbolic description of the path type (after resolving any symlinks), f 68
fixes
directories
files
[file stat] queries the filesystem about the given path , and outputs the collected data as a number of routable messages., f 46
(the symlink flag is additional: e.g. , if the path is a symlink to a directory , both isdirectory and issymlink will be true)
whether the file is readable/writable/executable/owned by the user (might be '-1' if undeterminable), f 54
- get metainformation about a file/directory
- get metainformation about a file/directory
-q: set quiet verbosity., f 49
-v: set loud verbosity., f 49
verbose <float> - set verbosity on or off.
anything -
several messages for metainformation., f 39
bang - if an error occurs.
symbol - file or directory name.
r
w
x
F
D
L
less verbose (quiet)
more verbose (loud)
error reporting on the Pd-console
via flags:
via a message:
error reporting
turn error-printout on/off
or via flags:
more verbose
less verbose (quiet)
'destination' can be a file or a directory.
'source' must be a file.
the destination directory must exist and be writable.
[file move] moves (renames) files
renames the file 'source' to the new file 'destination'
NOTE: moving a file removes the original file.
-q: set quiet verbosity., f 49
-v: set loud verbosity., f 49
verbose <float> - set verbosity on or off.
bang - if an error occurs.
list - source and destination.
list -
source and destination on success., f 39
- move a file to a new destination.
- move a file to a new destination.
source and destination on success
see also:
- get information on existing files
if the input ends with a / , a '/' will be sent to the 2nd outlet. otherwise , the 2nd outlet will fire a bang.
or type your own:
'join' a list of path components to a full path , using '/' as the path separator., f 42
duplicate path separator will be removed.
duplicate path separator will be removed.
- 'split' path into components
symbol - file or directory name to split.
list - list of split components.
symbol/bang - '/' if inputs ends with '/' or bang otherwise.
- 'join' a list of components using '/' as the separator.
list - list of components to join.
symbol - joined path or file.
NONE
NONE
Inactive Outlet!
- filename operations
trailing slash ->
components ->
<-- 'split' path into components, f 16
select a:
<--
A list of path components (symbols) is sent to the 1st outlet. if the input started with a / , the first path component will be a symbol '/'. otherwise no slashes will appear in the path components.
These objects perform common string operations on filenames. no checks are performed verifying the validity/existence of any path-component., f 47
NOTE: [file split] will always output (lists of) symbols , even if the component looks like a number. on one hand this makes it harder to [route] , but on the other hand this will keep zero-padded numbers intact (think "2020/01/01/0042.wav")., f 91
Conversely , the [file join] object accepts both symbols and numbers., f 91
or type your own:
select a
- separates directory an file components.
symbol - file name.
list - the separated directory and file components.
symbol - file component if no directory component is found.
symbol - file name.
list - the separated directory and file components.
- separates directory+file and extension.
symbol - path if no extension is found.
NONE
NONE
- more filename operations.
These objects perform common string operations on filenames. no checks are performed verifying the validity/existence of any path-component., f 49
If no directory component can be found , the path is sent to the 2nd outlet., f 45
A trailing slash is removed., f 45
The filename is the non-empty string after the last path-separator, f 45
If no extension is found , the path is sent to the 2nd outlet., f 45
An extension is a non-empty string after the last '.' in the filename-component of the path., f 45
[file splitname] separates the directory component from the file component of the path , and outputs a list with both on the 1st outlet., f 47
[file splitext] separates the directory+file component from the extension of the given path , and outputs a list with both on the 1st outlet., f 45
NOTE: the [file split*] objects will always output (lists of) symbols , even if the component looks like a number. On one hand this makes it harder to [route] , but on the other hand this will keep zero-padded numbers intact (think "2020/01/01/0042.wav")., f 92
- shared file handles
declare a file-handle with a given name.
read some bytes
here we open/close the file that is associated with '\$0.foo'
here we read the file that is opened elsewhere.
you can change the associated file-handle
Sometimes it is easier to access the same file-handle from different parts of the patch (e.g. when reading and parsing a file) , rather than going backwards and forwards with a single 'file handle' object., f 77
- share file handles.
- share file handles.
NONE
NONE
1) symbol - declared file-handle name.
In this case , you can use the [file define] object to provide a file handle that can then be accessed by multiple [file handle] objects., f 77
symbol -
Open specific references in each subpatch detailing each function on parent patch., f 41
- low-level file operations
sets the function of [file] , possible values: handle , define , mkdir , which , glob , stat , isfile , isdirectory , size , copy , move , delete , split , join , splitext and splitname. The default value is 'define'., f 54
get the directory this patch is in
absolute paths stay absolute
a filename relative to this patch
combining a filename and the ownership level
effective ownership level
a numeric ownership level specifies this patch (0) , owning patch (1) , its own owner (2) , and so on. (Ownership level is reduced if owners don't exist , so here anything greater than zero is ignored.)
tip: use [file normalize] on the output of [file patchpath] to drop relative directory components (../), f 43
For reading files , you might want to use [file which] instead (which uses Pd's search path to find existing files)., f 68
-q: set quiet verbosity., f 49
-v: set loud verbosity., f 49
verbose <float> - set verbosity on or off.
symbol - filename to resolve relative to patch directory
bang - get the directory this patch is in
float - the effective ownership level
symbol - the patch directory
float - ownership level
list - filename + ownership level
- resolve paths relative to the patch.
- resolve paths relative to the patch
[file patchpath] gets the directory this patch (or its owner) is on. This is especially useful for creating filenames for saving., f 68
- get path relative to the patch
- get/set the current working directory
get the Current Working Directory
change to the parent directory
change to the HOME-directory
change to some other (most likely nonexistent) directory, f 29
select a new working directory
[file cwd] allows you to query and set the Current Working Directory., f 69
The Current Working Directory is typically the directory where you started Pd from (and is distinct from the directory your patch or abstraction lives in , or where Pd is installed to), f 69
-q: set quiet verbosity., f 49
-v: set loud verbosity., f 49
verbose <float> - set verbosity on or off.
bang - if an error occurs.
bang - get the current working directory
symbol - new working directory
symbol - the current working directory
- the Current Working Directory
- the Current Working Directory
error
In case of an error , the 2nd outlet sends out a bang. An error occurs for example , if you try to change the CWD to a path that is not a directory., f 37
less verbose (quiet)
more verbose (loud)
error reporting on the Pd-console
via flags:
via a message:
relative directories
absolute directories
(the HOME-directory is expanded to an absolute path), f 32
[openpanel] always returns an absolute path
this is an absolute path on Windows , but on un*x-like systems (like Linux or macOS) it is relative..., f 36
-q: set quiet verbosity., f 49
-v: set loud verbosity., f 49
(unused)
float - whether the input path is absolute or not
symbol - filename to test if is absolute
- check whether a path is absolute
- check whether a path is absolute
system-dependent...
[file isabsolute] reports whether a given path is absolute or relative. this only takes the value of the path into account. NO checks are performed verifying the validity/existence of any path-component., f 76
remove ./ and duplicate /
already normalized paths are passed through unchanged
entering a directory and then going "up" again , is the same as not entering at all, f 47
however , going up from the current directory and then entering "foo" , you might end up somewhere else. so this is left unchanged., f 66
you cannot go up from the root directory (/) , so the ".." component doesn't do anything. "foo" however does.
in order to make your patches cross-platform compatible , you should avoid paths that are allowed on your current system , but illegal on other OSs., f 63
":" is a reserved character on MSW , so you cannot use it in a path (only for the disk volume). On un*x this is allowed.
other characters are just illegal on MSW.
sometimes even entire words are illegal on MSW.
-q: set quiet verbosity., f 49
-v: set loud verbosity., f 49
float - error-code indicating if the path is valid
symbol - the normalized path
- remove redundant elements from a path.
symbol - path to normalize
verbose <float> - set verbosity
- remove redundant elements from a path.
[file normalize] removes unnecessary elements from a path , like duplicate path separators or "./" (which just points to the same path). This only takes the string value of the path into account. no checks are performed verifying the validity/existence of any path-component., f 93
[file normalize] can also be used to check whether a path is valid. Invalid paths will also print an error to the Pd-console , which can be suppressed by reducing the verbosity., f 89
On Microsoft Windows (MSW) , "C:/" this is an absolute path , so going up from it is just discarded. However , on un*x (Linux , macOS , ...) , C: is just a relative path that is made redundant by the following "..", f 53
The 2nd outlet gives an error code , indicating whether the path is valid (0) , invalid (2) or invalid-on-other-systems (1)., f 63
less verbose (quiet)
more verbose (loud)
error reporting on the Pd-console
via flags:
via a message:
updated for Pd version 0.55
The first argument of [file] sets its function:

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
(keine Quellen mit ausgehenden Kanten gefunden)
```

## Objekte

- `file handle` ×5
- `open /tmp/test.c r`
- `close` ×3
- `1024`
- `print data, f 5`
- `seek 3` ×2
- `1`
- `open \$1`
- `openpanel` ×6
- `savepanel` ×3
- `open \$1 w`
- `open /tmp/test.c a`
- `open /tmp/test.c c`
- `104 101 108 108 111 32 119 111 114 108 100 13 10, f 26`
- `file` ×7
- `print INFO` ×2
- `creationmode 0o600` ×2
- `seek 3 start`
- `seek 0 end`
- `seek -1 end`
- `seek 1 current`
- `seek -1 relative`
- `seek 10 end`
- `seek 10 start`
- `seek 10 current`
- `t a a` ×8
- `route bang seek`
- `5 0 0 1 - - - 0`
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0` ×2
- `cnv 2 550 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0` ×18
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0` ×20
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0` ×18
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0` ×18
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0` ×17
- `cnv 1 550 1 empty empty flags: 8 12 0 13 #9f9f9f #000000 0` ×13
- `cnv 1 1025 1 empty empty empty 8 12 0 13 #000000 #000000 0`
- `bng 19 250 50 0 empty empty empty -35 10 0 10 #dfdfdf #000000 #000000` ×12
- `file handle -q`
- `file handle -v`
- `file handle -m 0o600`
- `verbose \$1` ×11
- `tgl 19 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000 0 1` ×16
- `file glob` ×7
- `print DATA`
- `print ERROR`
- `symbol ~/*.*`
- `symbol` ×6
- `symbol .*` ×3
- `symbol %WinDir%/*.exe`
- `symbol *` ×3
- `symbol .` ×9
- `symbol /tmp/*.pd`
- `symbol ../*/`
- `openpanel 1` ×7
- `t s` ×2
- `\$2 \$1` ×2
- `route 0 1` ×2
- `print files`
- `symbol \$1/*`
- `symbol \$1/*.pd \, symbol \$1/*/`
- `print pd-files`
- `symbol ..` ×2
- `symbol /tmp/*`
- `symbol /*/foo`
- `symbol file.txt`
- `symbol *.txt`
- `symbol fi?e.txt`
- `symbol */`
- `cnv 1 600 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×3
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0` ×16
- `file glob -q`
- `file glob -v`
- `file stat` ×5
- `file which` ×5
- `79 0 0 0 - - - 0`
- `print found`
- `print not!found`
- `symbol hilbert~.pd`
- `47 0 0 0 - - - 0`
- `unpack s f`

_… 161 weitere Objekt-Typen (siehe .pd.txt)_

