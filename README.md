# Pure Data 

Within this repository you find the "doc" folder from the Pure-Data documentation°°° with some additional files. 

If you are looking for source code of Pure Data 'The free real-time computer music system', than please visit:

https://github.com/pure-data/pure-data/

_______________________________________________________________________________________________________________

In the https://github.com/einkilometer/pure-data/ repository you find PDF conversions of Pure-Data° patches base on postscript conversions saved with the help of canvas.top from the ceammc°° library.
There are .txt files that are identical to the corresponding file.pd and .json or .md files, named like the source of the copy/conversion process.

JSON files contain information about pd-object interconnections inside the name related pd patches.

The JSON-files are used to describe pd-object interconnections inside Ai Retrieval-Augmented Generation processes. The PDF files are linked in the retrival generation as visual reference.

_______________________________________________________________________________________________________________

° Pd the free real-time computer music system. https://puredata.info

°° There is also the https://github.com/uliss/pd-ceammc/releases distribution forked from pure-data.

°°° Pure-Data documentation https://github.com/pure-data/pure-data/tree/master/doc

_______________________________________________________________________________________________________________

<img src="paste the subpatch to print as ps.pd.png" />
"paste the subpatch to print as ps.pd" I used to create postscript files. The pd to ps conversion process is inited by inserting the subpatch, that is contained in the file "paste the subpatch to print as ps.pd". After pressing CMD+V a message to the patch is send that closes the patch. The patch is tested with pd-0.56.2 and the ceammc library from deken. You can install "ceammc" by "Find Externals online" from the repository. Explenation: 'Sometime I need a reference url for a display of a pd patch in pdf-format form a database, but databases results are mostly text.' The Pd -> PS -> PDF pipeline results, allow to reference pd files as pdf-view. To easy paste database results inside Pure-Data I added here also the "paste_SourceCode.pd" patch.

_______________________________________________________________________________________________________________

<img src="paste_SourceCode.png" />

The "paste_SourceCode.pd" patch is there for to insert .pd source-code inside pure-data. 

On pressing CMD+S after pasting sourcecode into the text window, the 'save_this_as.pd' patch is opened by a pd-messages.

_______________________________________________________________________________________________________________


This file https://github.com/einkilometer/pure-data/tree/main

View site https://einkilometer.github.io/pure-data/



