#!/usr/bin/env python3
"""Plate for Crowley Lecture 01, 'Two Trees: Correspondence Is Not Descent'.
Drawn in code (PIL). 1200x800. No people, no copied artwork.

Left: the Tree of Life (10 sephiroth, 22 paths, standard layout, drawn from the
usual path list; the layout is NOT a quotation from Liber 777) with some animal
entries of Liber 777 Col. XXXVIII (1909 table, p. 10), on the Key Scale line
(path) number where each is printed.
Right: a branching descent tree of the same animals, drawn after the *idea* of
the diagram in Darwin's Origin (1859), ch. IV, p. 116 ff.; Darwin's figure has
abstract species A-L, so this tree is my own coarse toy tree (same as
lean/TwoTrees.lean), not a copy and not a phylogeny from a paper.
"""
from PIL import Image, ImageDraw, ImageFont
import math

W, H = 1200, 800
INDIGO = (22, 24, 64); INDIGO2 = (35, 40, 98); INDIGO3 = (56, 62, 132)
GOLD = (222, 184, 74); GOLD_D = (160, 128, 48); CREAM = (244, 236, 208)
VIOLET = (150, 140, 215)

F = "/usr/share/fonts/truetype/dejavu/"
def font(sz, bold=False, serif=False):
    n = ("DejaVuSerif-Bold.ttf" if bold else "DejaVuSerif.ttf") if serif else \
        ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf")
    return ImageFont.truetype(F + n, sz)

img = Image.new("RGB", (W, H), INDIGO)
d = ImageDraw.Draw(img)

def text(xy, s, f, fill=CREAM, anchor="la"):
    d.text(xy, s, font=f, fill=fill, anchor=anchor)

# --- frame and title
d.rectangle([6, 6, W-7, H-7], outline=GOLD, width=3)
d.rectangle([12, 12, W-13, H-13], outline=GOLD_D, width=1)
text((W//2, 34), "TWO TREES: CORRESPONDENCE IS NOT DESCENT", font(24, True, True), GOLD, "mm")
text((W//2, 62), "Liber 777, Col. XXXVIII (Animals), by line of the Key Scale  |  a toy descent tree, after Darwin, Origin (1859), ch. IV and XIII",
     font(13), CREAM, "mm")

# --- panels
LP = (24, 84, 598, 644); RP = (610, 84, 1176, 644)
for p in (LP, RP):
    d.rounded_rectangle(p, 10, fill=INDIGO2, outline=GOLD_D, width=2)
text(((LP[0]+LP[2])//2, 104), "LEFT: A TABLE OF CORRESPONDENCES", font(15, True), GOLD, "mm")
text(((LP[0]+LP[2])//2, 124), "10 sephiroth, 22 paths; rows grouped by symbolic likeness", font(12), CREAM, "mm")
text(((RP[0]+RP[2])//2, 104), "RIGHT: A TREE OF DESCENT", font(15, True), GOLD, "mm")
text(((RP[0]+RP[2])//2, 124), "groups are nested or disjoint (toy tree, checked in Lean)", font(12), CREAM, "mm")

# --- LEFT: Tree of Life
ox = 200
S = {1: (ox, 160), 2: (ox+120, 215), 3: (ox-120, 215), 4: (ox+120, 325), 5: (ox-120, 325),
     6: (ox, 390), 7: (ox+120, 470), 8: (ox-120, 470), 9: (ox, 535), 10: (ox, 600)}
names = {1: "Kether", 2: "Chokmah", 3: "Binah", 4: "Chesed", 5: "Geburah", 6: "Tiphareth",
         7: "Netzach", 8: "Hod", 9: "Yesod", 10: "Malkuth"}
paths = {11: (1, 2), 12: (1, 3), 13: (1, 6), 14: (2, 3), 15: (2, 6), 16: (2, 4), 17: (3, 6),
         18: (3, 5), 19: (4, 5), 20: (4, 6), 21: (4, 7), 22: (5, 6), 23: (5, 8), 24: (6, 7),
         25: (6, 9), 26: (6, 8), 27: (7, 8), 28: (7, 9), 29: (7, 10), 30: (8, 9), 31: (8, 10),
         32: (9, 10)}
assert len(paths) == 22
TPOS = {25: 0.3, 22: 0.5, 32: 0.5}
def mid(n):
    a, b = paths[n]; t = TPOS.get(n, 0.5)
    return (S[a][0]+(S[b][0]-S[a][0])*t, S[a][1]+(S[b][1]-S[a][1])*t)

hot = {24: GOLD, 25: GOLD, 27: GOLD, 29: GOLD, 30: GOLD}   # paths carrying labelled rows
for n, (a, b) in paths.items():
    col = GOLD_D if n in hot else INDIGO3
    d.line([S[a], S[b]], fill=col, width=3 if n in hot else 2)
for n in paths:
    x, y = mid(n)
    r = 8
    d.ellipse([x-r, y-r, x+r, y+r], fill=INDIGO if n not in hot else GOLD, outline=GOLD_D)
    text((x, y), str(n), font(9, True), CREAM if n not in hot else INDIGO, "mm")
for n, (x, y) in S.items():
    r = 17
    d.ellipse([x-r, y-r, x+r, y+r], fill=INDIGO, outline=GOLD, width=3)
    text((x, y), str(n), font(14, True), GOLD, "mm")
    if n == 9:
        text((x+r+4, y+2), names[n], font(10), CREAM, "lm")
    else:
        text((x, y+r+2), names[n], font(10), CREAM, "ma")

# animal rows as printed (real animals only; mythical/human omitted here)
rows = {6: "6  Lion (Phoenix, Child)", 24: "24  Scorpion, Beetle, Lobster\n     or Crayfish, Wolf",
        25: "25  Horse, Dog (Centaur,\n     Hippogriff)", 27: "27  Horse, Bear, Wolf",
        29: "29  Fish, Dolphin", 30: "30  Lion, Sparrowhawk"}
def anchor_pt(n):
    return S[6] if n == 6 else mid(n)
ly = {6: 150, 24: 215, 25: 295, 27: 365, 29: 430, 30: 495}
LX = 372
for n, label in rows.items():
    y = ly[n]
    lines = label.split("\n")
    h = 22 + 15*len(lines)
    d.rounded_rectangle([LX, y-10, LX+218, y-10+h], 6, fill=INDIGO, outline=GOLD, width=2 if n != 6 else 1)
    for i, ln in enumerate(lines):
        text((LX+8, y-4+15*i), ln, font(11, True if i == 0 else False), CREAM)
    ax, ay = anchor_pt(n)
    d.line([(LX, y+h/2-10), (ax+9, ay)], fill=GOLD_D, width=1)

# overlap markers
def ring(cx, cy, r, col=GOLD):
    d.ellipse([cx-r, cy-r, cx+r, cy+r], outline=col, width=3)
# callout: overlaps
d.rounded_rectangle([24, 652, 598, 716], 6, fill=INDIGO, outline=VIOLET, width=2)
text((36, 658), "OVERLAP (not nested, not disjoint):", font(11, True), GOLD)
text((36, 676), "Wolf is in lines 24 and 27;  Horse is in lines 25 and 27.", font(11), CREAM)
text((36, 696), "Lean: rows25_27_not_laminar, rows24_27_not_laminar", font(10), VIOLET)

# --- RIGHT: descent tree (toy). nested tuples: (label, [children]) or leaf str
tree = ("Animalia", [
    ("Arthropoda", [("Crustacea", ["Lobster"]), "Scorpion", "Beetle"]),
    ("Vertebrata", [
        "Fish",
        ("Tetrapoda", [
            ("Archosauria", ["Crocodile", ("Aves", ["Eagle"])]),
            ("Mammalia", [
                "Horse",
                ("Cetartiodactyla", ["Dolphin", "Ram"]),
                ("Carnivora", ["Bear", ("Canidae", ["Dog", "Wolf"])]),
            ]),
        ]),
    ]),
])
leaves = []
def collect(t):
    if isinstance(t, str): leaves.append(t)
    else:
        for c in t[1]: collect(c)
collect(tree)
TOP, BOT = 160, 616
step = (BOT-TOP)/(len(leaves)-1)
LEAFX = 1000
leafy = {nm: TOP + i*step for i, nm in enumerate(leaves)}
ROOTX = 700
def depth(t):
    return 0 if isinstance(t, str) else 1 + max(depth(c) for c in t[1])
maxd = depth(tree)
node_pos = {}
def layout(t, level=0):
    """returns (x,y) of node t; internal x by level, leaves at LEAFX"""
    if isinstance(t, str):
        return (LEAFX, leafy[t])
    kids = [layout(c, level+1) for c in t[1]]
    x = ROOTX + level*(LEAFX-ROOTX-90)/(maxd-1)
    y = (kids[0][1] + kids[-1][1]) / 2
    for kx, ky in kids:
        d.line([(x, y), (x, ky)], fill=CREAM, width=2)       # vertical join
        d.line([(x, ky), (kx, ky)], fill=CREAM, width=2)     # branch
    d.ellipse([x-5, y-5, x+5, y+5], fill=GOLD, outline=INDIGO)
    node_pos[t[0]] = (x, y)
    return (x, y)
layout(tree)
for nm, (x, y) in node_pos.items():
    f = font(9, True)
    off, anc = ((x+8, y), "lm") if nm in ("Cetartiodactyla", "Canidae", "Aves") else ((x-8, y+5), "ra")
    bb = d.textbbox(off, nm, font=f, anchor=anc)
    d.rectangle([bb[0]-2, bb[1]-1, bb[2]+2, bb[3]+1], fill=INDIGO2)
    text(off, nm, f, GOLD, anc)

rowsof = {"Scorpion": [24], "Beetle": [24], "Lobster": [24], "Wolf": [24, 27], "Horse": [25, 27],
          "Dog": [25], "Bear": [27], "Fish": [29], "Dolphin": [29]}
for nm, y in leafy.items():
    d.ellipse([LEAFX-4, y-4, LEAFX+4, y+4], fill=GOLD)
    text((LEAFX+10, y), nm, font(12, True), CREAM, "lm")
    for j, r in enumerate(rowsof.get(nm, [])):
        cx = LEAFX + 82 + j*26
        d.ellipse([cx-11, y-9, cx+11, y+9], fill=GOLD, outline=INDIGO)
        text((cx, y), str(r), font(10, True), INDIGO, "mm")

# brackets: rows that descent separates (24 and 29)
def bracket(names_, x, col, label):
    ys = sorted(leafy[n] for n in names_)
    d.line([(x, ys[0]), (x, ys[-1])], fill=col, width=2)
    for y in ys:
        d.line([(x-6, y), (x, y)], fill=col, width=2)
    return ys
x24 = 1160
ys24 = bracket(["Scorpion", "Beetle", "Lobster", "Wolf"], x24, GOLD, "24")
ys29 = bracket(["Fish", "Dolphin"], x24-14, VIOLET, "29")
text((x24, ys24[0]-12), "24", font(10, True), GOLD, "mm")
text((x24-14, ys29[0]-12), "29", font(10, True), VIOLET, "mm")

d.rounded_rectangle([610, 652, 1176, 716], 6, fill=INDIGO, outline=VIOLET, width=2)
text((622, 658), "ANALOGY ROWS DESCENT SEPARATES (gold numbers, brackets):", font(11, True), GOLD)
text((622, 676), "Line 24 joins arthropods with a Wolf; line 29 joins a Fish with a Dolphin.", font(11), CREAM)
text((622, 696), "Lean: row24_only_in_root, row29_spans_vertebrata, toyTree_laminar", font(10), VIOLET)

# --- bottom strip
d.rounded_rectangle([24, 724, 1176, 790], 8, fill=INDIGO2, outline=GOLD, width=2)
text((40, 730), "SHARED: both are trees of ten-or-more labelled nodes, and both can be drawn on one page.", font(12), CREAM)
text((40, 748), "DIFFERENT: a row of the table is a likeness chosen by a reader (Crowley's notes: 'spirited nature', 'water scorpions', a pun on Dauphin);",
     font(12), CREAM)
text((40, 766), "a clade is a set of descendants of one ancestor. Only the second predicts rudiments and nesting. The Thoth table claims no lineage.",
     font(12), GOLD)

img.save("/workspace/crowley-lab/lectures/plates/01-two-trees.png")
print("saved", img.size)
