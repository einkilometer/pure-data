# Pure Data 

In this repository you find in the folder "doc" pd files from the Pure-Data documentation°°° and PDF print-outs of the Pure-Data° patches.

The PDF files are base on postscript print-outs saved with the help of canvas.top from the ceammc°° library.

_______________________________________________________________________________________________________________

° Pd the free real-time computer music system. https://puredata.info

°° There is also the https://github.com/uliss/pd-ceammc/releases distribution forked from pure-data.

°°° Pure-Data documentation https://github.com/pure-data/pure-data/tree/master/doc

_______________________________________________________________________________________________________________

The pd to ps conversion process is inited by inserting the subpatch, that is contained in the file "paste the subpatch to print as ps.pd".

After pressing CMD+V a message to the patch is send that closes the patch. 

<img src="paste the subpatch to print as ps.pd.png" />
"paste the subpatch to print as ps.pd" I used to create postscript files. The patch is tested with pd-0.56.2 and the ceammc library from deken. You can install "ceammc" by "Find Externals online" from the repository. 

Sometime I need a reference a view from a puredata patch in pdf-format form a database.
But databases results are mostly text.

Pd -> PS -> PDF pipeline hosted here on github allows to reference pd files as pdf-view.

To use pd-source code and to have later visual references handy, I use the "paste the subpatch to print as ps.pd" patch.

To easy paste database results inside Pure-Data i have added here also the "paste_SourceCode.pd" patch.

<img src="paste_SourceCode.png" />

The "paste_SourceCode.pd" patch is there for to insert .pd source-code inside pure-data. 

On pressing CMD+S after pasting sourcecode into the text window the resulting patch is opened by messages to be view and copied.

_______________________________________________________________________________________________________________

Beside the PDF there are additional .txt and .json or .md files, named like the source of the copy or conversion process.

JSON files contain information about pd-object interconnections inside the pd patches.

The JSON-files can be used to describe pd-object interconnections inside Ai Retrieval-Augmented Generation processes.


This file https://github.com/einkilometer/pure-data/tree/main

View site https://einkilometer.github.io/pure-data/



