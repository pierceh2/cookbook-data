from spritekit import *

STYLE_VERSION = 1
c = canvas()

# Light comes from the top-left: tone index 0 = brightest.
LX, LY = -0.6, -0.8


def tone_at(x, y, cx, cy, rx, ry, tones, bias=0.0):
    dx, dy = (x - cx) / rx, (y - cy) / ry
    t = (-(dx * LX + dy * LY) + 1) / 2 + bias
    return tones[min(len(tones) - 1, max(0, int(t * len(tones))))]


def in_ellipse(x, y, cx, cy, rx, ry):
    return ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1


def lit_ellipse(cx, cy, rx, ry, tones, bias=0.0, rows=None):
    for y in range(64):
        if rows and not (rows[0] <= y <= rows[1]):
            continue
        for x in range(64):
            if in_ellipse(x, y, cx, cy, rx, ry):
                px(c, x, y, tone_at(x, y, cx, cy, rx, ry, tones, bias))


# Serveware: wide, shallow blue-glazed stoneware bowl with a brown clay rim.
BX, BY = 32, 39
lit_ellipse(BX, BY, 29, 16, ['slate', 'slate', 'shadow', 'shadow', 'navy', 'navy'], rows=(BY, BY + 15))
rect(c, BX - 9, BY + 14, BX + 9, BY + 15, 'navy')                          # foot ring
lit_ellipse(BX, BY, 29, 13, ['clay', 'copper', 'copper', 'wood_dark'])    # clay rim
lit_ellipse(BX, BY, 27, 11, ['slate', 'shadow', 'shadow', 'navy', 'navy'])  # glazed well
line(c, 6, 35, 11, 30, 'cyan')                                             # glaze glint, top-left
line(c, 5, 42, 6, 46, 'cyan')


import math
import random
rng = random.Random(7)


# Tortilla chips standing up behind the chili, fanned around the back-left.
def chip(points):
    poly(c, points, 'cheese')
    (ax, ay), (bx, by), (cx_, cy_) = points
    line(c, ax, ay, bx, by, 'cream')        # lit edge, top-left
    line(c, bx, by, cx_, cy_, 'crust_dark') # shaded edge separates overlapping chips
    line(c, cx_, cy_, ax, ay, 'crust')
    for _ in range(4):                       # toasted bubbles, inside the chip
        u, v = rng.random(), rng.random()
        if u + v > 1:
            u, v = 1 - u, 1 - v
        px(c, int(ax + u * (bx - ax) + v * (cx_ - ax)), int(ay + u * (by - ay) + v * (cy_ - ay)), 'crust')

for pts in [[(5, 42), (10, 26), (19, 36)], [(12, 33), (19, 17), (27, 30)],
            [(22, 29), (33, 16), (37, 30)], [(6, 49), (9, 38), (17, 47)]]:
    chip(pts)

# Mound of turkey chili: crumbly red-brown with a raised, lit top.
CX, CY, RX, RY = 27, 40, 16, 9
lit_ellipse(CX, CY, RX, RY, ['sauce', 'tomato', 'tomato_dark', 'tomato_dark', 'plum_shadow'])
for y in range(CY - RY, CY + RY + 1):
    for x in range(CX - RX, CX + RX + 1):
        if in_ellipse(x, y, CX, CY, RX - 1, RY - 1) and rng.random() < 0.35:
            lit = tone_at(x, y, CX, CY, RX, RY, ['crust', 'crust_dark', 'crust_dark', 'wine'])
            px(c, x, y, lit)                                   # ground turkey crumbles
for x, y in [(24, 37), (32, 43), (19, 43), (35, 38)]:            # kidney beans
    rect(c, x, y, x + 1, y, 'wine')
    px(c, x, y, 'berry')

# Melted Mexican cheese: lots of short shreds, denser toward the top.
for _ in range(22):
    x = rng.randint(CX - RX + 3, CX + RX - 4)
    y = rng.randint(CY - RY + 1, CY + RY - 3)
    if not in_ellipse(x, y, CX, CY, RX - 2, RY - 1):
        continue
    dx = rng.choice([-3, -2, 2, 3])
    line(c, x, y, x + dx, y + rng.choice([-1, 0, 1]), rng.choice(['cheese', 'cheese', 'gold', 'cream']))
for x, y in [(19, 35), (26, 34), (22, 38)]:                     # glossy melted glints
    px(c, x, y, 'paper')


# Avocado slices: curved crescents fanned along the right side.
def avocado_slice(cx, cy, r, a0, a1, thick):
    for k in range(40):
        a = a0 + (a1 - a0) * k / 39
        for t in range(thick):
            rr = r - t
            x = round(cx + rr * math.cos(a))
            y = round(cy + rr * math.sin(a) * 0.8)
            if t == 0:
                col = 'leaf_dark'                   # skin on the outer curve
            elif t == 1:
                col = 'leaf'
            elif t < thick - 1:
                col = 'moss'
            else:
                col = 'cheese'                      # pale inner flesh
            px(c, x, y, col)

for cx, cy, r in [(32, 34, 21), (34, 38, 18), (35, 42, 14)]:
    avocado_slice(cx, cy, r, -0.95, 0.95, 6)
for x, y in [(48, 26), (47, 33), (45, 40)]:
    px(c, x, y, 'cream')                            # glints on the flesh
