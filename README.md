# Pure Data 

**License:** see [LICENSE.txt](LICENSE.txt). The files in the `doc` folder are
BSD-licensed by Miller Puckette and others; every library in `externals/` keeps
its own license in its subfolder (e.g. [externals/lct/LICENSE](externals/lct/LICENSE)).

Within this repository you find the "doc" folder from the Pure-Data documentation°°° together with some extra files. 

_______________________________________________________________________________________________________________

If you are looking for source code of Pure Data 'The free real-time computer music system',- than please visit:

https://github.com/pure-data/pure-data/

_______________________________________________________________________________________________________________

In the https://github.com/einkilometer/pure-data/ repository are PDF conversions of Pure-Data° patches base on postscript conversions saved with the help of canvas.top from the ceammc°° library.

The .json or .md files are results of copy/conversion processes.

The .json files contain information about pd-object interconnections inside the name related pd patches.

They are used to describe pd-object interconnections inside Ai Retrieval-Augmented Generation processes. 

The PDF files are linked in the retrival generation as visual reference.

TXT files are identical to files .pd. 

_______________________________________________________________________________________________________________
How to create your own postscript from a pure-data patch.

<img src="paste the subpatch to print as ps.pd.png" />
"paste the subpatch to print as ps.pd" I used to create postscript files. The pd to ps conversion process is inited by inserting the subpatch, that is contained in the file "paste the subpatch to print as ps.pd". After pressing CMD+V the postscript file is written and a message to the patch is send, that closes the patch. The patch is tested with pd-0.56.2 and the ceammc library from deken. You can install "ceammc" by "Find Externals online" from the repository. Explenation why: 'Sometime I need a reference url for a display of a pd patch in pdf-format form a database, but databases results are mostly text.' The Pd -> PS -> PDF pipeline results, allow to reference pd files as pdf-view. 

_______________________________________________________________________________________________________________
How to paste pure-data patch source code inside pure-data vanilla. 

<img src="paste_SourceCode.png" />

The "paste_SourceCode.pd" patch is there for to insert .pd source-code inside pure-data. 

On pressing CMD+S after pasting sourcecode into the text window, the 'save_this_as.pd' patch is opened by a pd-messages.

_______________________________________________________________________________________________________________


This file https://github.com/einkilometer/pure-data/tree/main

View site https://einkilometer.github.io/pure-data/

_______________________________________________________________________________________________________________

° Pd the free real-time computer music system. https://puredata.info

°° There is also the https://github.com/uliss/pd-ceammc/releases distribution forked from pure-data.

°°° Pure-Data documentation https://github.com/pure-data/pure-data/tree/master/doc

_______________________________________________________________________________________________________________

## Using the scripts to build markdown, pdf and JSON files 

A step-by-step command list is in [RUNBOOK.md](RUNBOOK.md); after every run
`./check-corpus.py` verifies the whole corpus (missing files, stale `.pd.txt`
copies, broken JSON, empty flow sections).

The scripts build the machine-readable side of this repository: for every
patch a `.json` (object interconnections), a `.pdf` (the patch as printed
image) and a `.md` (description plus flow trace). They sit next to the `.pd`,
so each one has the same URL as the patch.

### Requirements

| Tool | Why | Check |
|---|---|---|
| `bash`, `jq` | all scripts | `jq --version` |
| `python3` | markdown/trace generation | `python3 -V` |
| `pdtk` | parses patch structure and connections | `pdtk --version` |
| Ghostscript (`gs` or `ps2pdf`) | `.ps` → `.pdf` | `gs --version` |
| `rsvg-convert` | only for the fallback renderer | `rsvg-convert --version` |

Ghostscript is not part of macOS any more. Point the scripts at a build with
`GS=/path/to/gs`; for local setups they also look at
`../../tools/gs-env/bin/gs` (outside the repository).

### One external, three files per patch

```bash
# everything for every external under externals/
./pd-externals-build-all.sh

# only one external (the folder name is the slug)
EXTERNAL=lct ./pd-externals-build-all.sh

# stage the result instead of writing next to the patches
OUT_DIR=staging ./pd-externals-build-all.sh
```

A new external is just a folder:

1. `externals/<slug>/` with the patches and an `external.json` that names the
   library, its author and the upstream repository (see below).
2. Print the patches in Pure Data ("paste the subpatch to print as ps.pd") –
   the `.ps` files land next to the patches as `<patch>.pd.ps`.
3. `./pd-externals-build-all.sh` – it converts the `.ps` to `.pdf`, writes
   `.json` and `.md`, and prints a summary per external.

### Externals, authors and upstream repositories

Every external carries its provenance next to the patches in `external.json`:

```json
{
  "slug": "lct",
  "title": "Live Coding Toolkit for Pure Data",
  "author": "Andrew R. Brown",
  "repository": "https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data",
  "license": "MIT"
}
```

`externals-index.sh` turns these files into [externals/README.md](externals/README.md),
a table with abbreviation, library, author, repository, license and size.
The author and repository also appear in the header of every generated
markdown file.

### The individual steps

| Script | Task | Notes |
|---|---|---|
| `pd-externals-build-all.sh` | runs all steps for all externals | `EXTERNAL`, `OUT_DIR`, `FORCE_PDF=1`, `PDF_FALLBACK=1` |
| `pd-externals-to-json.sh` | object graph as JSON | needs `pdtk`; keeps `online_pdf` first for link rendering |
| `pd-externals-to-md.sh` | markdown per patch (reading version) | links, numbers, comments, `## Ablauf` with legend, class roles, object list; `SLIM=1` gives the lean variant for indexes, `MAX_TRACE_LINES` / `MAX_TRACE_LINES_FULL` cap the trace |
| `pd-externals-ps2pdf.sh` | `<patch>.pd.ps` → `<patch>.pdf` | Ghostscript with `-dEPSCrop`; `SKIP_EXISTING=1` keeps old PDFs. The `.ps` files are **not** in this repository (`.gitignore`) — they stay local |
| `pd-externals-to-pdf.sh` | fallback: schematic PDF from the `.pd` | needs `pd-render-svg.py` and `rsvg-convert`; only with `PDF_FALLBACK=1` |
| `pd-trace.py` | flow trace text for one patch | `--no-classes`, `--no-repeats`, `--max-lines N` |
| `pd_class_semantics.py` | role and port semantics per class | data file, 319 classes |

### The doc folder

| Script | Task |
|---|---|
| `doc-to-md.sh` | one markdown per patch, same layout as above |
| `doc-classes-md.sh` | writes `doc/pd-klassen.md`, the class reference used by the markdown files |
| `doc-fill-pdfs.sh` | fills missing doc PDFs from a `ps/` folder (not part of the repository at the moment) |
| `pd2json.sh`, `html2md.sh` | older generators used for the first version of the doc folder |
| `externals-index.sh` | writes `externals/README.md` from the `external.json` files |
| `check-corpus.py` | verifies the whole corpus (missing or changed files, JSON, markdown sections); exit code 1 on errors |

### What the markdown is for

The `.md` file is a **reading document**, not index material. It explains a
patch to a human: the three links, the numbers, the comments, a flow trace with
a legend on how to read it (`## Ablauf`), the role of every class used
(`## Klassen in diesem Patch`) and the object inventory (`## Objekte`).

If a vector index needs a leaner variant, `SLIM=1` drops the object list and the
class list and caps the trace (`MAX_TRACE_LINES`), which keeps the number of
chunks per patch small. For the doc folder a per-patch markdown is generated by
`doc-to-md.sh`; the class reference lives once in `doc/pd-klassen.md`.

### What changed in 12/2026

Until December 2026 every patch was copied byte-for-byte to `<patch>.pd.txt`
because Arcana could not take `.pd` files. Arcana now accepts `.pd` directly,
so those copies are gone: the JSON has `online_pdf` and `online_patch` (the
`source_file` key was dropped) and the markdown shows the PDF and patch links
only.

### Output is reproducible

Running `./pd-externals-build-all.sh` and `./doc-to-md.sh` twice produces no
changes to the working tree. The exception are PDFs: Ghostscript embeds
timestamps, so existing PDFs are kept unless `FORCE_PDF=1` is set.
