"""Rendert das Titelbild (LED-Tafel, 128x40) und die Standbilder der Startseite.

Aufruf:  uv run --with numpy --with pillow tools/led_tafel.py
"""
from pathlib import Path

import numpy as np
from PIL import Image

ZIEL = Path(__file__).resolve().parent.parent / "Profile"
B, H = 128, 40          # LEDs
ZELLE = 10              # Pixel je LED
FPS, DAUER = 10, 3.0    # Bilder je Sekunde, Sekunden je Szene
N = int(FPS * DAUER)
BLENDE = 5              # Bilder für den Übergang
Y, X = np.mgrid[0:H, 0:B].astype(float)
rng = np.random.default_rng(7)

SCHRIFT = {
    "s": ["......", ".#####", "##....", "##....", ".####.", "....##", "....##", "#####."],
    "w": ["........", "##....##", "##....##", "##.##.##", "##.##.##", "##.##.##", "########", ".##..##."],
    "e": ["......", ".####.", "##..##", "##..##", "######", "##....", "##....", ".#####"],
    "a": ["......", ".####.", "....##", ".#####", "##..##", "##..##", "##..##", ".#####"],
    "d": ["....##", "....##", "....##", "....##", ".#####", "##..##", "##..##", "##..##", "##..##", "##..##", ".#####"],
    "y": ["......", "##..##", "##..##", "##..##", "##..##", "##..##", "##..##", ".#####", "....##", "....##", ".####."],
    "l": ["##"] * 11,
    "b": ["##....", "##....", "##....", "##....", "#####.", "##..##", "##..##", "##..##", "##..##", "##..##", "#####."],
}


def wortmarke():
    maske = np.zeros((H, B), bool)
    for wort, grund in (("sweady", 16), ("labs", 33)):
        x = 6
        for z in wort:
            zeilen = SCHRIFT[z]
            oben = grund - 8 if z == "y" else grund - len(zeilen)
            for dy, zeile in enumerate(zeilen):
                for dx, c in enumerate(zeile):
                    maske[oben + dy, x + dx] |= c == "#"
            x += len(zeilen[0]) + 1
    return maske


WORT = wortmarke()
HOF = WORT.copy()
for dy in (-1, 0, 1):
    for dx in (-1, 0, 1):
        HOF |= np.roll(WORT, (dy, dx), (0, 1))


def rgb(h):
    return np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]) ** 2.2


def verlauf(t, *farben):
    """Farbverlauf, t in 0..1."""
    f = np.array([rgb(c) for c in farben])
    t = np.clip(t, 0, 1) * (len(f) - 1)
    i = np.minimum(t.astype(int), len(f) - 2)
    return f[i] + (f[i + 1] - f[i]) * (t - i)[..., None]


def mische(bild, farbe, deckung):
    d = np.clip(deckung, 0, 1)[..., None]
    return bild * (1 - d) + farbe * d


def rauschen(x, y):
    return (np.sin(x * .31 + 1.7 * np.sin(y * .23)) + np.sin(y * .47 + 1.3 * np.sin(x * .19 + 2))) / 4 + .5


STERNE = [(rng.uniform(0, B), rng.uniform(0, H), rng.uniform(.15, 1)) for _ in range(75)]


def weltall(t):
    """Ringplanet mit Mond, das Licht kommt von links oben."""
    b = np.zeros((H, B, 3))
    for x, y, h in STERNE:
        b[int(y), int(x - t * 14 * h) % B] = rgb("cfe0ff") * h ** 2 * .7
    cx, cy, r = 95, 20, 13.5
    dx, dy = X - cx, Y - cy
    d = np.hypot(dx, dy)
    z = np.sqrt(np.clip(r * r - d * d, 0, None)) / r
    licht = np.clip(-.62 * dx / r - .5 * dy / r + .6 * z, 0, 1)
    baender = .5 + .5 * np.sin((dy + .25 * dx) * .95 + .7 * np.sin(dx * .25 + t * 5))
    planet = verlauf(baender, "b4401c", "ff9a3d", "ffe0a0") * (licht ** 1.2 * 1.25 + .015)[..., None]
    u, v = dx * .966 + dy * -.259, dx * .259 + dy * .966
    ring = np.hypot(u, v / .24)
    rd = np.clip(1.2 - np.abs(ring - 23) / 4, 0, 1) * (np.abs(ring - 23.6) > .8)
    ringfarbe = verlauf((ring - 18) / 10, "ffd9a0", "c98cff", "5b6cff") * .75
    schatten = 1 - .85 * ((dx > 4) & (v < 0) & (np.abs(dy * .8 - dx * .5) < 10))
    b = mische(b, ringfarbe * schatten[..., None], rd * (v < 0))
    b = mische(b, planet, r - d + .5)
    b = mische(b, ringfarbe * 1.25, 1.6 * rd * (v >= 0))
    w = 2 * np.pi * t + 2.4
    mx, my = cx + 29 * np.cos(w), cy + 11 * np.sin(w)
    if np.sin(w) > 0 or np.hypot(mx - cx, my - cy) > r + 2:
        md = np.hypot(X - mx, Y - my)
        b = mische(b, rgb("dfe8ff") * np.clip(.7 - (X - mx) * .3, .08, 1)[..., None], 2.6 - md)
    return b


FLOCKEN = [(rng.uniform(0, B), rng.uniform(0, H), rng.integers(1, 3), rng.uniform(.25, .9)) for _ in range(80)]
HAEUSER = [(58, 9, 9), (66, 7, 14), (72, 10, 10), (81, 6, 17), (99, 8, 12), (106, 9, 19), (114, 7, 11), (120, 8, 15)]


def eisstadt(t):
    """Verschneite Stadt mit Fernsehturm unter Polarlicht."""
    b = verlauf(Y / H, "02040f", "0a1a3c", "1d4166")
    kante = 9 + 4 * np.sin(X * .075 + 2 * np.pi * t) + 2 * np.sin(X * .17 - 4 * np.pi * t)
    hoehe = Y - kante
    vorhang = np.where(hoehe < 0, np.exp(hoehe / 5), np.exp(-hoehe / 1.3))
    streifen = .55 + .45 * np.sin(X * .8 + 3 * np.sin(X * .1 + 2 * np.pi * t))
    b = b + verlauf(np.clip(-hoehe / 9, 0, 1), "2dffa0", "1fc8c0", "7a3cff") * (vorhang * streifen * .8)[..., None]
    for i, (x, w, h) in enumerate(HAEUSER):
        o = 35 - h
        b[o:35, x:x + w] = rgb("0b1730")
        b[o:35, x] = rgb("294a78")
        b[o, x:x + w] = rgb("d6ecff")
        for wy in range(o + 2, 34, 3):
            for wx in range(x + 2, x + w - 1, 2):
                if (wx * 7 + wy * 13 + i * 5) % 11 < 4:
                    an = .75 + .25 * np.sin(2 * np.pi * t * (1 + (wx + wy) % 2) + wx)
                    b[wy, wx] = rgb("ffa53a") * an
    tx = 92
    b[14:35, tx:tx + 2] = rgb("86a9cc")
    b[22:35, tx + 1] = rgb("3f628c")
    b[1:8, tx] = rgb("c4d6e8")
    b[3:5, tx] = rgb("ff3b30")
    kd = np.hypot(X - tx - .4, Y - 11)
    b = mische(b, verlauf((X - tx + 4) / 8, "f2fbff", "8fb4d8", "2f527c"), 4.1 - kd)
    b[11, tx - 3:tx + 5] = rgb("ffb347")
    b[1, tx] = rgb("ff2a20") * (1.4 if int(t * 8) % 2 else .15)
    b = mische(b, verlauf((Y - 34) / 6, "eaf6ff", "6f9cc8"), Y - 34.2 + .8 * np.sin(X * .12))
    for x, y, v, h in FLOCKEN:
        b[int(y + t * H * v) % H, int(x + 2 * np.sin(2 * np.pi * t + y)) % B] += rgb("eaf6ff") * h
    return b


GEWICHT = rng.dirichlet(np.ones(10) * .35, 10)


def attention(t):
    """Token für Token: Bögen zeigen, worauf das aktuelle Token schaut."""
    b = np.zeros((H, B, 3))
    b += verlauf(Y / H, "04020c", "120a2c")
    pos = t * 9.99
    akt, rest = int(pos), pos % 1
    mitte = [62 + 6.6 * i for i in range(10)]
    grund = 31
    for j in range(akt):
        g = GEWICHT[akt, j] / GEWICHT[akt, :akt].max()
        a, e = mitte[j] + 1.5, mitte[akt] + 1.5
        r = (e - a) / 2
        hoch = min(27, r * 1.1 + 2)
        for w in np.linspace(0, np.pi, 160):
            fort = 1 - w / np.pi
            if fort > rest * 2.2:
                continue
            x, y = (a + e) / 2 + r * np.cos(np.pi - w), grund - 2 - hoch * np.sin(w)
            puls = 1.6 if abs(fort - (rest * 2.2 - .12)) < .07 else 1
            c = verlauf(np.array(g), "35208a", "d42a8c", "ffb84a") * (.18 + .82 * g) * puls
            iy, ix = int(round(y)), int(round(x))
            b[iy, ix] = np.maximum(b[iy, ix], c)
    for i, m in enumerate(mitte):
        x = int(round(m))
        if i < akt:
            g = GEWICHT[akt, i] / GEWICHT[akt, :akt].max()
            c = verlauf(np.array(g), "3b2a8c", "d42a8c", "ffb84a") * (.5 + .6 * g)
        elif i == akt:
            c = rgb("ffffff") * min(1.1, .3 + rest * 3)
        else:
            c = rgb("1c1640")
        b[grund:grund + 4, x:x + 4] = c
    return b


def chip(t):
    """Wafer, der Die für Die belichtet wird."""
    b = np.zeros((H, B, 3)) + rgb("030507")
    cx, cy, r = 95, 20, 18.6
    d = np.hypot(X - cx, Y - cy)
    winkel = np.arctan2(Y - cy, X - cx)
    glanz = (.5 + .5 * np.cos(2 * winkel + 2 * np.pi * t)) ** 3
    schiller = (np.sin(winkel * 2 + d * .16 - 2 * np.pi * t) + 1) / 2
    roh = verlauf(np.full_like(X, .5), "1a2a34", "2c414c") * (.35 + 1.3 * glanz)[..., None]
    fertig = verlauf(schiller, "0a4fff", "00d6c2", "7dff4a", "ffc21a", "ff2f6d", "0a4fff") * (.35 + .75 * glanz)[..., None]
    dies = [(zx, zy) for k, zy in enumerate(range(3, 37, 5))
            for zx in (range(77, 113, 5) if k % 2 == 0 else range(112, 76, -5))
            if np.hypot(zx + 2 - cx, zy + 2 - cy) < 16.4]
    pos = min(t * 1.12, 1) * len(dies)
    b = mische(b, roh, r - d + .5)
    for i, (x, y) in enumerate(dies):
        s = np.s_[y:y + 4, x:x + 4]
        if i < int(pos):
            b[s] = fertig[s] + rgb("9fe8ff") * max(0, 1 - (pos - i) / 4)
        elif i == int(pos):
            b[s] = rgb("d9f4ff") * 1.5
            b[:y, x + 1:x + 3] += rgb("6a5cff") * .8
    b[36:, 93:97] *= .05
    return b


PAKETE = [(rng.uniform(), i % 4, rng.uniform(.6, 1)) for i in range(14)]


def zuhause(t):
    """Haus am Abend: Räume gehen an, Daten bleiben unter dem eigenen Dach."""
    b = verlauf(Y / H, "0a0620", "3a1450", "b03a4a", "ff9a4a") * .55
    b = mische(b, rgb("ffd27a") * np.ones((H, B, 1)), 5.5 - np.hypot(X - 66, Y - 31))
    b[35:] = rgb("0c0a14")
    x0, x1 = 78, 118
    dach = (Y >= 4 + np.abs(X - 98) * .55) & (Y < 16) & (np.abs(X - 98) < 23)
    b[dach] = rgb("1a1230")
    b[dach & (Y < 5.6 + np.abs(X - 98) * .55)] = rgb("ff7a5c")
    b[16:35, x0:x1 + 1] = rgb("120e22")
    raeume = [(80, 17, 11, 8, "ffb03a"), (93, 17, 11, 8, "35c8ff"), (106, 17, 11, 8, "ff5ca0"),
              (80, 27, 17, 8, "ffd27a"), (99, 27, 18, 8, "46ff9a")]
    for i, (x, y, w, h, f) in enumerate(raeume):
        an = np.clip((t * 7 - i) * 2, .08, 1)
        abfall = 1 - .75 * np.linspace(0, 1, h)[:, None, None]
        b[y:y + h, x:x + w] = rgb(f) * an * .55 * abfall
        b[y, x + w // 2 - 1:x + w // 2 + 2] = np.minimum(rgb(f) * 1.5 * an + an * .3, 1.4)
    b[29:35, 105:111] = rgb("05070a")                      # der kleine Server
    for k in range(3):
        b[30 + 2 * k, 106:110] = rgb("46ff9a") * (np.array([1, 0, 1, 1]) if int(t * 24 + k) % 3 else .2 * np.ones(4))[:, None]
    ziele = [(85, 21), (98, 21), (111, 21), (88, 31)]
    if t > .45:
        for p, z, h in PAKETE:
            f = (p + t * 3) % 1
            zx, zy = ziele[z]
            x = 107 + (zx - 107) * min(1, f * 2)
            y = 26 + (zy - 26) * max(0, f * 2 - 1)
            b[int(y), int(x)] = rgb("eafff4") * h
    for r in (3, 5.5, 8):                                    # Funk am Schornstein
        bogen = (np.abs(np.hypot(X - 98, Y - 6) - r) < .55) & (Y < 5) & (np.abs(X - 98) < (6 - Y) * .9)
        b[bogen] = rgb("ffe9c8") * (1 if int(t * 12) % 4 * 2.6 + 1 > r else .12)
    return b


def vmodell(t):
    """V-Modell: links Anforderungen, rechts Tests; jeder Test belegt seine Anforderung."""
    b = verlauf(Y / H, "02060c", "06182a")
    pos = t * 10.5
    offen, belegt = rgb("2f8cff"), rgb("3dff8f")

    def block(x, y, w, farbe, an):
        b[y:y + 5, x:x + w] = farbe * (.07 + .75 * np.clip(an, 0, 1))
        b[y, x:x + w] = farbe * (.12 + 1.1 * np.clip(an, 0, 1))
        b[y + 2, x + 2:x + w - 2] = rgb("ffffff") * (.03 + .8 * np.clip(an, 0, 1))

    for k in range(4):
        y, links, rechts = 3 + 8 * k, 59 + 6 * k, 114 - 6 * k
        fort = np.clip(pos - (8 - k), 0, 1)                  # Test k ist fertig, die Spur läuft zurück
        a, e = links + 13, rechts
        for x in range(a, e):
            if (x + int(t * 30)) % 3:
                b[y + 2, x] = belegt * .9 if x >= e - fort * (e - a) and fort > 0 else rgb("1b3a5c") * .5
        block(links, y, 13, belegt if fort >= 1 else offen, pos - k)
        block(rechts, y, 13, belegt, pos - (8 - k))
    block(86, 34, 14, rgb("ffb02e"), pos - 4)
    return b


def strecke(punkte, f):
    """Punkt bei Anteil f auf einem Linienzug."""
    p = np.array(punkte, float)
    laengen = np.abs(np.diff(p, axis=0)).sum(1)
    weg = np.clip(f, 0, 1) * laengen.sum()
    for i, l in enumerate(laengen):
        if weg <= l or i == len(laengen) - 1:
            return p[i] + (p[i + 1] - p[i]) * min(1, weg / max(l, 1e-6))
        weg -= l


def agenten(t):
    """Ein Koordinator verteilt, vier Agenten bauen, ein Tor prüft; eins geht zurück."""
    b = verlauf(Y / H, "06030e", "140a26")
    farben = [rgb(f) for f in ("35d0ff", "ffb02e", "ff4f9a", "a06bff")]
    reihen = (4, 14, 25, 35)
    gut, schlecht = rgb("3dff8f"), rgb("ff3524")
    hin = [[(66, 20), (76, 20), (76, y), (88, y)] for y in reihen]
    her = [[(92, y), (104, y), (104, 20), (115, 20)] for y in reihen]
    for wege in (hin, her):
        for weg in wege:
            for f in np.linspace(0, 1, 90):
                x, y = strecke(weg, f)
                b[int(y), int(x)] = rgb("3a2c66") * .8

    def paket(weg, f, farbe):
        for k in range(6):
            if 0 < f - k * .035 < 1:
                x, y = strecke(weg, f - k * .035)
                b[int(y), int(x)] = np.maximum(b[int(y), int(x)], farbe * 1.4 * .68 ** k)

    for i, f in enumerate(farben):
        paket(hin[i], t / .3 - i * .08, f)
        paket(her[i], (t - .42 - i * .03) / .28, f)
        if i == 2:
            paket(her[i][::-1], (t - .78) / .2, schlecht)
    for i, (y, f) in enumerate(zip(reihen, farben)):
        arbeit = .28 + i * .02 < t < .46 + i * .03
        hell = .75 + .5 * np.sin(t * 60 + i) if arbeit else .3 if t < .28 else .75
        farbe = schlecht if i == 2 and t > .96 else f
        b[y - 3:y + 4, 87:94] = farbe * hell
        b[y - 1:y + 2, 89:92] = rgb("ffffff") * (.9 if arbeit else .25)
    b = mische(b, rgb("ffffff") * (1.1 if t < .12 else .7) * np.ones((H, B, 1)), 5.6 - np.hypot(X - 64, Y - 20))
    b = mische(b, rgb("2a1f4d") * np.ones((H, B, 1)), 2.8 - np.hypot(X - 64, Y - 20))
    tor = np.abs(X - 118) + np.abs(Y - 20)
    farbe = rgb("4a3c78") if t < .7 else schlecht if .76 < t < .88 else gut
    b = mische(b, farbe * (1.1 if t >= .7 else .8) * np.ones((H, B, 1)), 7.5 - tor)
    b = mische(b, rgb("0a0614") * np.ones((H, B, 1)), 4.5 - tor)
    b = mische(b, farbe * np.ones((H, B, 1)), 2.5 - tor)
    return b


# (Breite, Farbe, bleibt) je Zeile des Kontextfensters
KONTEXT = [[(14, 0, 1), (9, 4, 0), (19, 4, 0)], [(8, 4, 0), (20, 1, 1), (13, 4, 0)], [(24, 4, 0), (17, 2, 1)],
           [(11, 1, 1), (19, 4, 0), (11, 3, 1)], [(27, 4, 0), (14, 4, 0)], [(16, 2, 1), (25, 4, 0)]]


def kontext(t):
    """Kontextfenster: läuft voll, Rauschen fliegt raus, das Wichtige rückt zusammen."""
    b = np.zeros((H, B, 3)) + rgb("04060a")
    farben = [rgb(f) for f in ("ffffff", "35d0ff", "ffb02e", "ff4f9a", "56627a")]
    b[2:38, 71:118] = rgb("0a1220")
    voll = np.clip(t / .42, 0, 1) if t < .5 else 1 - .62 * np.clip((t - .5) / .25, 0, 1)
    rand = verlauf(np.array(voll), "3dff8f", "ffd23a", "ff3524")
    b[1:39, [70, 118]] = b[[1, 38], 70:119] = rand * .9
    b[int(37 - 34 * voll):38, 122:125] = rand * 1.1            # Füllstand
    bleiben, nr = [], 0
    for z, zeile in enumerate(KONTEXT):
        x = 73
        for w, f, bleibt in zeile:
            bleiben.append((z, x, w, f, bleibt, nr))
            x += w + 1
            nr += 1
    zx, zz = 73, 0
    for z, x, w, f, bleibt, i in bleiben:
        ein = np.clip((t - i * .026) / .07, 0, 1)
        if ein <= 0:
            continue
        hell, px, pz = .85, x + (1 - ein) ** 2 * 50, float(z)
        if bleibt:
            if zx + w > 117:
                zx, zz = 73, zz + 1
            m = np.clip((t - .62) / .16, 0, 1)
            m = m * m * (3 - 2 * m)
            px, pz = px + (zx - px) * m, z + (zz - z) * m
            zx += w + 1
        else:
            hell *= 1 - np.clip((t - .48 - (i % 5) * .02) / .06, 0, 1)
        if hell > 0:
            o, l = int(round(4 + pz * 5.6)), int(round(px))
            b[o:o + 4, l:min(l + w, 118)] = farben[f] * hell
    if t > .8:                                                # die Antwort
        lang = int(41 * min(1, (t - .8) / .15))
        b[29:34, 73:73 + lang] = rgb("3dff8f") * 1.2
    return b


SZENEN = [("weltall", weltall), ("vmodell", vmodell), ("agenten", agenten), ("attention", attention),
          ("kontext", kontext), ("eisstadt", eisstadt), ("chip", chip), ("zuhause", zuhause)]


def led_kern():
    a = (np.arange(ZELLE) + .5) - ZELLE / 2
    d = np.hypot(*np.meshgrid(a, a))
    return np.clip(ZELLE * .40 - d + .5, 0, 1) * (1.12 - .3 * (d / (ZELLE * .4)) ** 2)


KERN = np.tile(led_kern(), (H, B))[..., None]


def unscharf(leds, sigma):
    def kern(n):
        i = np.arange(n)
        return np.exp(-(i[:, None] - i) ** 2 / (2 * sigma ** 2)) / (sigma * np.sqrt(2 * np.pi))
    return np.einsum("ij,jkc,lk->ilc", kern(leds.shape[0]), leds, kern(leds.shape[1]), optimize=True)


def als_bild(leds, breite=B):
    """Lineares LED-Bild -> Pixelbild mit Leuchtpunkten und Lichthof."""
    gross = np.repeat(np.repeat(leds, ZELLE, 0), ZELLE, 1)
    kern = KERN[:, :breite * ZELLE]
    hof = np.zeros_like(gross)
    for sigma, anteil in ((.9, .22), (3, .16)):
        weich = unscharf(leds, sigma).astype(np.float32)
        for k in range(3):
            hof[..., k] += anteil * np.asarray(
                Image.fromarray(weich[..., k]).resize((breite * ZELLE, H * ZELLE), Image.BICUBIC))
    licht = rgb("07080b") + kern * rgb("1b1d24") + gross * kern * 1.35 + hof
    licht = 1 - np.exp(-1.55 * np.clip(licht, 0, None))
    return Image.fromarray((np.clip(licht, 0, 1) ** (1 / 2.2) * 255).round().astype(np.uint8))


def mit_wort(b):
    b = b * np.where(HOF, .06, np.clip(.3 + (X - 44) / 26, .3, 1))[..., None]
    b[WORT] = rgb("fff6e8") * 1.25
    return b


def main():
    reihenfolge = rng.permutation(B * H).reshape(H, B) / (B * H)
    welle = (X / B * .7 + reihenfolge * .3)
    roh = [[f(i / N) for i in range(N)] for _, f in SZENEN]
    bilder = []
    for s in range(len(roh)):
        for i in range(N):
            b = roh[s][i]
            rest = i - (N - BLENDE)
            if rest >= 0:
                b = np.where((welle < (rest + 1) / (BLENDE + 1))[..., None], roh[(s + 1) % len(roh)][0], b)
            bilder.append(als_bild(mit_wort(b)))
    bilder[0].save(ZIEL / "tafel.webp", save_all=True, append_images=bilder[1:], duration=round(1000 / FPS),
                   loop=0, quality=48, method=4)
    bilder[0].save(ZIEL / "tafel-still.webp", quality=88)
    for (name, f), t in zip(SZENEN, (.1, .72, .66, .98, .46, .3, .62, .8)):
        als_bild(f(t)[:, 56:], B - 56).save(ZIEL / f"{name}.webp", quality=86)


if __name__ == "__main__":
    main()
