#!/usr/bin/env python3
"""Draws every picture Bloomoji shows, once, into build/pictures.bin.

Bloomoji itself never opens a font. This needs Python with cairo and Pango,
the Noto Color Emoji and Noto Sans fonts, and KDE's emoji list
(/usr/share/plasma/emoji/en.dict, made from Unicode CLDR).

The file, all numbers little-endian u32:
  header   16 numbers: magic, emoji, entries, strings, glyphs, glyph table,
           coverage, backdrop, width, height, tiles, ascent, base emoji
  entries  10 numbers each: emoji, name and search text (offset, length),
           category, first skin tone, number of skin tones, 0
  glyphs   7 numbers each, sorted: code, advance, left, top, width, height, coverage
  backdrop width * height pixels, premultiplied ARGB
  tiles    32 * 32 pixels each, premultiplied ARGB
"""
import math, struct, sys, unicodedata, zlib
import cairo, gi
gi.require_version("Pango", "1.0"); gi.require_version("PangoCairo", "1.0")
from gi.repository import Pango, PangoCairo

TILE, MARGIN, PAD, CELL, COLS = 32, 20, 12, 44, 10
PANEL_W, PANEL_H = COLS * CELL + 2 * PAD, 486
W, H = PANEL_W + 2 * MARGIN, PANEL_H + 2 * MARGIN
TONES = {chr(c) for c in range(0x1F3FB, 0x1F400)}
VIEW, FIELD, LINE, DIM = (32, 35, 38), (20, 22, 24), (76, 80, 84), (161, 169, 177)


def emoji_list(path):
    data = zlib.decompress(open(path, "rb").read()[4:]); at = 0
    def number():
        nonlocal at
        at += 4
        return struct.unpack_from("<I", data, at - 4)[0]
    def text():
        nonlocal at
        n = number(); at += n
        return data[at - n:at].decode()
    out = []
    for _ in range(number()):
        emoji, name, category = text(), text(), number()
        out.append((emoji, name, category, [text() for _ in range(number())]))
    return out


def plain(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return " ".join("".join(c if c.isalnum() else " " for c in s).split())


def layout(ctx, text, font, px):
    l = PangoCairo.create_layout(ctx)
    d = Pango.FontDescription(font); d.set_absolute_size(px * Pango.SCALE)
    l.set_font_description(d); l.set_text(text, -1)
    return l


def surface(w, h, fmt=cairo.FORMAT_ARGB32):
    s = cairo.ImageSurface(fmt, w, h)
    return s, cairo.Context(s)


def pixels(s):
    s.flush()
    return bytes(s.get_data())


def tile(emoji):
    s, c = surface(TILE, TILE)
    l = layout(c, emoji, "Noto Color Emoji", 26)
    assert l.get_unknown_glyphs_count() == 0, emoji
    ink, _ = l.get_pixel_extents()
    scale = min(1, TILE / max(ink.width, 1), TILE / max(ink.height, 1))
    c.translate(TILE / 2, TILE / 2); c.scale(scale, scale)
    c.translate(-(ink.x + ink.width / 2), -(ink.y + ink.height / 2))
    PangoCairo.show_layout(c, l)
    return pixels(s)


def coverage(w, h, draw):
    s, c = surface(w, h)
    c.set_source_rgba(1, 1, 1, 1)
    draw(c)
    return pixels(s)[3::4]


def rounded(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    c.close_path()


# ---- the small icons: 20 x 20, drawn with lines ----
def pen(c, w=1.5):
    c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)

def path(c, *points, close=False):
    c.move_to(*points[0])
    for p in points[1:]:
        c.line_to(*p) if len(p) == 2 else c.curve_to(*p)
    if close: c.close_path()

def circle(c, x, y, r):
    c.new_sub_path(); c.arc(x, y, r, 0, 2 * math.pi)

def recent(c):
    pen(c); circle(c, 10, 10, 7.25); path(c, (10, 5.75), (10, 10), (13, 11.75)); c.stroke()
def smileys(c):
    pen(c); circle(c, 10, 10, 7.25); c.new_sub_path(); c.arc(10, 10.5, 3.75, 0.25, math.pi - 0.25); c.stroke()
    circle(c, 7.5, 8, 1); c.fill(); circle(c, 12.5, 8, 1); c.fill()
def people(c):
    pen(c); circle(c, 10, 6.5, 3.5); path(c, (3.5, 17), (3.5, 13.5, 6.2, 12.5, 10, 12.5), (13.8, 12.5, 16.5, 13.5, 16.5, 17), close=True); c.stroke()
def animals(c):
    for x, y, r in ((4.4, 9.2, 1.7), (7.8, 5.2, 1.9), (12.2, 5.2, 1.9), (15.6, 9.2, 1.7)):
        circle(c, x, y, r); c.fill()
    path(c, (10, 9), (12.6, 9, 15, 12.4, 15, 14.4), (15, 17.4, 12, 16.2, 10, 16.2), (8, 16.2, 5, 17.4, 5, 14.4), (5, 12.4, 7.4, 9, 10, 9)); c.fill()
def food(c):
    pen(c); path(c, (3.5, 7), (14, 7), (14, 11.5), (14, 14, 12.4, 15.5, 10, 15.5), (7.5, 15.5), (5.1, 15.5, 3.5, 14, 3.5, 11.5), close=True)
    path(c, (14, 8.2), (18, 7.8, 18, 13, 13.6, 12.6)); path(c, (6.8, 2.8), (6.8, 4.4)); path(c, (10.6, 2.8), (10.6, 4.4)); c.stroke()
def travel(c):
    pen(c); path(c, (2.8, 15), (2.8, 10.5), (4.6, 9.7), (6, 5.5), (14, 5.5), (15.4, 9.7), (17.2, 10.5), (17.2, 15), close=True); path(c, (4.8, 9.7), (15.2, 9.7)); c.stroke()
    for x in (6, 14): circle(c, x, 12.4, 1.1); c.fill()
    pen(c, 2); path(c, (5, 16), (5, 16.6)); path(c, (15, 16), (15, 16.6)); c.stroke()
def activities(c):
    pen(c); circle(c, 10, 10, 7.25); path(c, (2.75, 10), (17.25, 10)); path(c, (10, 2.75), (10, 17.25))
    path(c, (4.9, 4.9), (8.2, 7.6, 8.2, 12.4, 4.9, 15.1)); path(c, (15.1, 4.9), (11.8, 7.6, 11.8, 12.4, 15.1, 15.1)); c.stroke()
def objects(c):
    pen(c); path(c, (7.6, 13.5), (7.6, 11.8, 5, 10.8, 5, 7.6), (5, 4.6, 7.2, 2.6, 10, 2.6), (12.8, 2.6, 15, 4.6, 15, 7.6), (15, 10.8, 12.4, 11.8, 12.4, 13.5), close=True)
    path(c, (8, 15.6), (12, 15.6)); path(c, (8.9, 17.6), (11.1, 17.6)); c.stroke()
def symbols(c):
    pen(c); path(c, (10, 16.6), (2, 11.2, 2.4, 4, 6.4, 4), (8.4, 4, 9.6, 5.2, 10, 6.6), (10.4, 5.2, 11.6, 4, 13.6, 4), (17.6, 4, 18, 11.2, 10, 16.6), close=True); c.stroke()
def flags(c):
    pen(c); path(c, (4.5, 17.4), (4.5, 3.4)); path(c, (4.5, 4), (8, 2.4, 11, 5.8, 16, 4), (16, 11.4), (11, 13.2, 8, 9.8, 4.5, 11.4)); c.stroke()

ICONS = [recent, smileys, people, None, animals, food, travel, activities, objects, symbols, flags]


def backdrop():
    s, c = surface(W, H)
    for i in range(MARGIN):                      # a soft shadow, darkest at the edge
        a = 0.30 * ((i + 1) / MARGIN) ** 2.4
        c.set_operator(cairo.OPERATOR_SOURCE); c.set_source_rgba(0, 0, 0, a)
        rounded(c, i, i + 4 * (1 - i / MARGIN), W - 2 * i, H - 2 * i - 4 * (1 - i / MARGIN), 10 + MARGIN - i); c.fill()
    c.set_operator(cairo.OPERATOR_OVER)
    def rgb(v): c.set_source_rgb(*(x / 255 for x in v))
    rgb(LINE); rounded(c, MARGIN - 1, MARGIN - 1, PANEL_W + 2, PANEL_H + 2, 11); c.fill()
    rgb(VIEW); rounded(c, MARGIN, MARGIN, PANEL_W, PANEL_H, 10); c.fill()
    x, y = MARGIN + PAD, MARGIN + PAD
    rgb((61, 174, 233)); rounded(c, x, y, PANEL_W - 2 * PAD, 36, 6); c.fill()
    rgb(FIELD); rounded(c, x + 1, y + 1, PANEL_W - 2 * PAD - 2, 34, 5); c.fill()
    rgb(DIM); pen(c, 1.5); circle(c, x + 16.5, y + 16.5, 5); path(c, (x + 20.2, y + 20.2), (x + 24, y + 24)); c.stroke()
    rgb((49, 53, 57)); c.rectangle(MARGIN, MARGIN + 92, PANEL_W, 1); c.rectangle(MARGIN, MARGIN + 450, PANEL_W, 1); c.fill()
    return pixels(s)


def main(source, out):
    items = emoji_list(source)
    bases = [x for x in items if not TONES & set(x[0])]
    tones = {}
    key = lambda e: "".join(c for c in e if c not in TONES and c != "\ufe0f")
    named = {x[1]: key(x[0]) for x in reversed(bases)}
    for x in items:
        if TONES & set(x[0]): tones.setdefault(named.get(x[1].split(":")[0], key(x[0])), []).append(x)
    order, spans, taken = list(bases), {}, set()
    for i, x in enumerate(bases):
        k = key(x[0])
        if k in tones and k not in taken:
            taken.add(k); spans[i] = (len(order), len(tones[k])); order += tones[k]
    lost = [x[1] for k, v in tones.items() if k not in taken for x in v]
    if lost: print(f"{len(lost)} skin tones have no plain emoji of their own: {lost[:3]}", file=sys.stderr)

    strings, entries = bytearray(), bytearray()
    def put(b):
        strings.extend(b); return len(strings) - len(b), len(b)
    for i, (emoji, name, category, words) in enumerate(order):
        title = plain(name) or name.lower()
        more = " ".join(dict.fromkeys(w for k in words for w in plain(k).split()))
        search = f" {title}\n {more}" if i < len(bases) else ""
        entries += struct.pack("<10I", *put(emoji.encode()), *put(name.encode()), *put(search.encode()), category, *spans.get(i, (0, 0)), 0)

    # letters
    glyphs, cover = [], bytearray()
    _, c = surface(1, 1)
    def add(code, advance, left, top, w, h, bits):
        glyphs.append((code, advance, left & 0xFFFFFFFF, top & 0xFFFFFFFF, w, h, len(cover))); cover.extend(bits)
    letters = sorted({ch for x in order for ch in unicodedata.normalize("NFC", x[1])} | {chr(i) for i in range(32, 127)} | set("…·"))
    ascent = round(layout(c, "x", "Noto Sans", 13.333).get_baseline() / Pango.SCALE)
    for ch in letters:
        l = layout(c, ch, "Noto Sans", 13.333)
        ink, log = l.get_pixel_extents()
        w, h = ink.width + 2, ink.height + 2
        def draw(c, l=l, ink=ink):
            c.move_to(1 - ink.x, 1 - ink.y); PangoCairo.show_layout(c, l)
        bits = coverage(w, h, draw) if ink.width else b""
        add(ord(ch), log.width, ink.x - 1, ink.y - 1, w if bits else 0, h if bits else 0, bits)
    for i, icon in enumerate(ICONS):
        if icon: add(0xE000 + i, 20, 0, 0, 20, 20, coverage(20, 20, icon))
    def box(w, h, r, fill):
        def draw(c):
            rounded(c, 0.5 if not fill else 0, 0.5 if not fill else 0, w - (not fill), h - (not fill), r)
            c.set_line_width(1); c.fill() if fill else c.stroke()
        return coverage(w, h, draw)
    add(0xE100, 42, 0, 0, 42, 42, box(42, 42, 6, True)); add(0xE101, 42, 0, 0, 42, 42, box(42, 42, 6, False))
    add(0xE102, 40, 0, 0, 40, 32, box(40, 32, 6, True))
    glyphs.sort()

    out_bytes = bytearray(64)
    def section(b, align=4):
        while len(out_bytes) % align: out_bytes.append(0)
        out_bytes.extend(b); return len(out_bytes) - len(b)
    at_entries = section(entries); at_strings = section(strings)
    at_glyphs = section(b"".join(struct.pack("<7I", *g) for g in glyphs)); at_cover = section(cover)
    at_back = section(backdrop(), 4096); at_tiles = section(b"".join(tile(x[0]) for x in order), 4096)
    struct.pack_into("<13I", out_bytes, 0, 0x4A4D4C42, len(order), at_entries, at_strings, len(glyphs), at_glyphs,
                     at_cover, at_back, W, H, at_tiles, ascent, len(bases))
    open(out, "wb").write(out_bytes)
    print(f"{len(bases)} emoji and {len(order) - len(bases)} skin tones, {len(out_bytes) / 1e6:.1f} MB")


main(sys.argv[1] if len(sys.argv) > 1 else "/usr/share/plasma/emoji/en.dict", sys.argv[2] if len(sys.argv) > 2 else "build/pictures.bin")
