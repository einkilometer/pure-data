#!/usr/bin/env python3
"""
pd-render-svg.py — rendert die oberste Canvas eines Pd-Patches als SVG.

Grundlage der Geometrie ist die .pd-Datei selbst (#X obj/msg/text/connect …)
und die Fontmetriken aus Pd (src/s_main.c, sys_fontspec):
    {8:(5,11), 10:(6,13), 12:(7,16), 16:(10,19), 24:(14,29), 36:(22,44)}
also Zeichenbreite/Zeilenhoehe je Fontgroesse.

Bewusst nur die oberste Ebene: Pd druckt ebenfalls nur die aktuelle Canvas,
Unterpatches erscheinen dort als Box (entsteht beim "#X restore").

Pd schreibt Objekt-Argumente teils über mehrere Zeilen (GUI-Objekte wie
bng/tgl/nbx). Deshalb wird die Datei in Anweisungen zerlegt: eine Anweisung
endet mit ";" (nicht "\\;") oder wenn eine neue "#X/#N/#A"-Zeile beginnt.

Aufruf:
    pd-render-svg.py patch.pd > patch.svg
    pd-render-svg.py patch.pd -o patch.svg
"""

import html
import re
import sys

FONTS = {8: (5, 11), 10: (6, 13), 12: (7, 16),
         16: (10, 19), 24: (14, 29), 36: (22, 44)}

# Klassen, die Pd als Widget zeichnet — im PDF als kleine Box mit Klassennamen
GUI_CLASSES = {
    "bng", "tgl", "hradio", "vradio", "hslider", "vslider", "nbx",
    "vumeter", "cnv", "vu", "my_nbx", "numbox",
}
ATOM_KINDS = {"floatatom", "symbolatom", "listbox"}

HEAD_RE = re.compile(r'^#X (obj|msg|text|floatatom|symbolatom|listbox)\s+'
                     r'(-?\d+)\s+(-?\d+)\s?(.*)$', re.S)
CONNECT_RE = re.compile(r'^#X connect\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*;?\s*$')
RESTORE_RE = re.compile(r'^#X restore\s+(-?\d+)\s+(-?\d+)\s?(.*)$', re.S)
CANVAS_RE = re.compile(r'^#N canvas\s+(.*?);?\s*$')

FONT_FAMILY = "Menlo, DejaVu Sans Mono, monospace"


def metrics(fontsize):
    nearest = min(FONTS, key=lambda k: abs(k - fontsize))
    return FONTS[nearest]


def split_statements(raw):
    """Zerlegt den Patch in Anweisungen; mehrzeilige Argumente bleiben zusammen."""
    statements, buf = [], []

    def flush():
        if buf:
            statements.append("\n".join(buf))
            buf.clear()

    for line in raw.splitlines():
        line = line.rstrip("\r")
        if line.startswith(("#X", "#N", "#A")):
            flush()
        buf.append(line)
        stripped = line.rstrip()
        if stripped.endswith(";") and not stripped.endswith("\\;"):
            flush()
    flush()
    return statements


def clean_payload(body):
    body = body.rstrip()
    if body.endswith(";"):
        body = body[:-1]
    # mehrzeilige Argumente gehören zum selben Objekt
    return " ".join(body.split())


class Obj:
    __slots__ = ("index", "kind", "x", "y", "text", "w", "h", "fs",
                 "n_in", "n_out", "is_widget")

    def __init__(self, index, kind, x, y, text, fs):
        self.index = index
        self.kind = kind
        self.x = x
        self.y = y
        self.text = text
        self.fs = fs
        self.n_in = 1
        self.n_out = 1
        self.is_widget = False
        tw, th = metrics(fs)
        if kind == "text":
            self.w = max(1, len(text)) * tw
            self.h = th
        else:
            self.w = max(1, len(text)) * tw + 8
            self.h = th + 4

    @property
    def x2(self):
        return self.x + self.w

    @property
    def y2(self):
        return self.y + self.h

    def port(self, which, side):
        count = max(1, self.n_in if side == "in" else self.n_out)
        spacing = self.h / (count + 1)
        px = self.x if side == "in" else self.x2
        return px, self.y + spacing * (which + 1)

    def label(self):
        if self.is_widget:
            return self.text.split()[0] if self.text else "?"
        if self.kind in ATOM_KINDS:
            return "0"
        return self.text


def parse(path):
    with open(path, "r", encoding="utf-8", errors="replace") as fh:
        raw = fh.read()

    level = 0
    fontsize = 12
    canvas_w, canvas_h = 600, 400
    objs, conns = [], []

    for stmt in split_statements(raw):
        first = stmt.split("\n", 1)[0]

        m = CANVAS_RE.match(first)
        if m:
            level += 1
            if level == 1:
                parts = m.group(1).split()
                if len(parts) >= 5:
                    try:
                        canvas_w, canvas_h = int(parts[2]), int(parts[3])
                        fontsize = int(parts[4])
                    except ValueError:
                        pass
            continue

        if first.startswith("#X restore"):
            level -= 1
            if level == 1:
                m = RESTORE_RE.match(stmt)
                if m:
                    x, y = int(m.group(1)), int(m.group(2))
                    payload = clean_payload(m.group(3))
                    # "pd foo" -> "foo", "graph"/"array" bleiben als solches
                    if payload.startswith("pd "):
                        payload = payload[3:]
                    elif payload == "pd":
                        payload = "pd"
                    objs.append(Obj(len(objs), "obj", x, y, payload, fontsize))
            continue

        if level != 1:
            continue

        m = CONNECT_RE.match(first)
        if m:
            conns.append(tuple(int(g) for g in m.groups()))
            continue

        m = HEAD_RE.match(stmt)
        if not m:
            continue

        kind, x, y = m.group(1), int(m.group(2)), int(m.group(3))
        body = clean_payload(m.group(4))
        obj = Obj(len(objs), kind, x, y, body, fontsize)

        if kind in ATOM_KINDS:
            fields = body.split()
            if fields:
                try:
                    chars = int(fields[0])
                    tw, th = metrics(fontsize)
                    obj.w = max(1, chars) * tw + 8
                    obj.h = th + 4
                except ValueError:
                    pass
        elif body:
            cls = body.split()[0]
            if cls in GUI_CLASSES:
                obj.is_widget = True
                tw, th = metrics(fontsize)
                obj.w, obj.h = 16, th + 4

        objs.append(obj)

    for src, src_out, dst, dst_in in conns:
        if 0 <= src < len(objs):
            objs[src].n_out = max(objs[src].n_out, src_out + 1)
        if 0 <= dst < len(objs):
            objs[dst].n_in = max(objs[dst].n_in, dst_in + 1)

    return objs, conns, canvas_w, canvas_h, fontsize


def esc(text):
    return html.escape(text, quote=True)


def render(objs, conns, canvas_w, canvas_h, fontsize):
    xs = [o.x for o in objs] + [o.x2 for o in objs] + [0, canvas_w]
    ys = [o.y for o in objs] + [o.y2 for o in objs] + [0, canvas_h]
    minx, maxx, miny, maxy = min(xs), max(xs), min(ys), max(ys)
    margin = 20
    vx, vy = minx - margin, miny - margin
    vw, vh = (maxx - minx) + 2 * margin, (maxy - miny) + 2 * margin

    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           f'<svg xmlns="http://www.w3.org/2000/svg" version="1.1" '
           f'width="{vw}" height="{vh}" viewBox="{vx} {vy} {vw} {vh}">',
           f'<rect x="{vx}" y="{vy}" width="{vw}" height="{vh}" fill="#ffffff"/>',
           f'<g font-family="{FONT_FAMILY}" font-size="{fontsize}">']

    out.append('<g fill="none" stroke="#000000" stroke-width="1">')
    for src, src_out, dst, dst_in in conns:
        if not (0 <= src < len(objs) and 0 <= dst < len(objs)):
            continue
        x1, y1 = objs[src].port(src_out, "out")
        x2, y2 = objs[dst].port(dst_in, "in")
        dx = max(12, abs(x2 - x1) / 2)
        out.append(f'<path d="M {x1} {y1} C {x1 + dx} {y1}, {x2 - dx} {y2}, {x2} {y2}"/>')
    out.append('</g>')

    for o in objs:
        baseline = o.y + metrics(o.fs)[1] - 4
        text = esc(o.label())
        if o.kind == "text":
            out.append(f'<text x="{o.x}" y="{baseline}" fill="#000000">{text}</text>')
        else:
            out.append(f'<rect x="{o.x}" y="{o.y}" width="{o.w}" height="{o.h}" '
                       f'fill="#ffffff" stroke="#000000" stroke-width="1"/>')
            if o.is_widget:
                out.append(f'<text x="{o.x + o.w / 2}" y="{baseline}" fill="#000000" '
                           f'text-anchor="middle">{text}</text>')
            else:
                out.append(f'<text x="{o.x + 4}" y="{baseline}" fill="#000000">{text}</text>')

    out += ['</g>', '</svg>']
    return "\n".join(out) + "\n"


def main(argv):
    if len(argv) < 2:
        print("Aufruf: pd-render-svg.py <patch.pd> [-o <out.svg>]", file=sys.stderr)
        return 2
    src = argv[1]
    dest = argv[argv.index("-o") + 1] if "-o" in argv else None
    objs, conns, cw, ch, fs = parse(src)
    svg = render(objs, conns, cw, ch, fs)
    if dest:
        with open(dest, "w", encoding="utf-8") as fh:
            fh.write(svg)
    else:
        sys.stdout.write(svg)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
