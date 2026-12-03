# Pure Data 

Here you find: 

Paste_SourceCode.pd + Pd -> PS2PDF batch conversion results + JSON files for pd-object interconnections.

The folder "doc" contains PDF print-outs of Pure-Data° Help-Patches from the Pure-Data documentation°°°.

The PDF files are base on postscript print-outs saved with the help of canvas.top from the ceammc°° library.

_______________________________________________________________________________________________________________

° Pd the free real-time computer music system. https://puredata.info

°° There is also the https://github.com/uliss/pd-ceammc/releases distribution forked from pure-data.

°°° Pure-Data documentation https://github.com/pure-data/pure-data/tree/master/doc

_______________________________________________________________________________________________________________

"paste the subpatch to print as ps.pd" I used to create postscript files.
<img src="paste the subpatch to print as ps.pd.png" />
It is tested with pd-0.56.2 and the ceammc library from deken. You can install "ceammc" by "Find Externals online" from the repository. 

Why:

Sometime you need to reference patch views in pdf-format form a database.
But databases results are mostly text.

Pd -> PS -> PDF pipeline allows to reference pd files as pdf-view.

To use pd-source code and to have later visual references handy, I use the "paste the subpatch to print as ps.pd" patch.

To easy paste database results inside Pure-Data i have here the "paste_SourceCode.pd" patch.

<img src="paste_SourceCode.png" />

The "paste_SourceCode.pd" patch is there for to insert .pd source-code inside pure-data.

The JSON-files are used to describe pd-object interconnections during Retrieval-Augmented Generation processes.

This file https://github.com/einkilometer/pure-data/tree/main

View site https://einkilometer.github.io/pure-data/



