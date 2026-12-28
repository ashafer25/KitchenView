"""Flat plate illustrations for the Kitchen View.

Each dish gets img/plates/<slug>.svg (380x380, top-down, flat colours, no text).
Real photos in img/photos/<slug>.jpg take priority over these at build time.

Usage:  python3 src/plates.py            # (re)draw every dish in DISHES
        python3 src/plates.py <slug>     # draw one

To add a dish: write a function that returns a list of SVG strings using the
helpers below, register it in DISHES under the dish's slug (see slug() in
build.py), and run this script. Keep the house style: counter + white plate,
3-6 recognisable components, food covering ~60% of the plate, no text.
"""
import math, random, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "img" / "plates"


def rot(x, y, deg):
    return f'transform="rotate({deg:.0f} {x:.0f} {y:.0f})"'


def scatter(rng, n, cx, cy, rx, ry, min_gap=18, tries=400):
    """Points inside an ellipse, loosely spaced."""
    pts = []
    for _ in range(tries):
        if len(pts) >= n:
            break
        a, r = rng.uniform(0, 2 * math.pi), math.sqrt(rng.random())
        x, y = cx + math.cos(a) * rx * r, cy + math.sin(a) * ry * r
        if all((x - px) ** 2 + (y - py) ** 2 >= min_gap ** 2 for px, py in pts):
            pts.append((x, y))
    return pts


# ---- scene -----------------------------------------------------------------

def canvas(parts, counter="#E7E2D8", speck="#DCD5C8", napkin="#C9B79C", seed=1):
    rng = random.Random(seed)
    dots = "".join(f'<circle cx="{rng.uniform(8,372):.0f}" cy="{rng.uniform(8,372):.0f}" r="{rng.choice([2,2,3])}"/>' for _ in range(14))
    nap = (f'<g {rot(335,310,18)}><rect x="300" y="250" width="70" height="130" rx="8" fill="{napkin}"/>'
           f'<g stroke="#00000018" stroke-width="2"><line x1="308" y1="275" x2="362" y2="275"/><line x1="308" y1="290" x2="362" y2="290"/></g></g>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 380" width="380" height="380">'
            f'<rect width="380" height="380" fill="{counter}"/><g fill="{speck}">{dots}</g>{nap}'
            + "".join(parts) + "</svg>")


def plate(cx=188, cy=190, r=150):
    return (f'<circle cx="{cx+4}" cy="{cy+6}" r="{r+2}" fill="#CFC8BB"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#FBFAF6"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.75:.0f}" fill="#F2EFE7"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#E3DED3" stroke-width="2"/>')


def bowl(cx=188, cy=190, r=148, inner="#F4F1EA", rim="#2F3A45"):
    return (f'<circle cx="{cx+4}" cy="{cy+6}" r="{r+2}" fill="#C9C1B3"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{rim}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r-12}" fill="{inner}"/>')


def skillet(cx=180, cy=196, r=140):
    return (f'<rect x="{cx+r-10}" y="{cy-14}" width="80" height="28" rx="12" fill="#2B2B2B" {rot(cx, cy, -35)}/>'
            f'<circle cx="{cx+4}" cy="{cy+6}" r="{r+2}" fill="#B8B0A2"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#2E2E2E"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r-12}" fill="#3A3A3A"/>')


def pool(cx, cy, rx, ry, color, opacity=0.55):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{color}" opacity="{opacity}"/>'


# ---- components ------------------------------------------------------------

def penne(x, y, a):
    ridges = "".join(f'<line x1="{x-13+i*9:.0f}" y1="{y-6:.0f}" x2="{x-17+i*9:.0f}" y2="{y+6:.0f}"/>' for i in range(4))
    return (f'<g {rot(x,y,a)} fill="#E7B65C" stroke="#C99234" stroke-width="1">'
            f'<rect x="{x-23:.0f}" y="{y-8:.0f}" width="46" height="16" rx="6"/>{ridges}</g>')


def cube(x, y, a, fill="#E8813A", edge="#C4621F", hi="#F4A867", s=20):
    return (f'<g {rot(x,y,a)}><rect x="{x-s/2:.0f}" y="{y-s/2:.0f}" width="{s}" height="{s*0.92:.0f}" rx="4" fill="{fill}" stroke="{edge}"/>'
            f'<rect x="{x-s/2+4:.0f}" y="{y-s/2+3:.0f}" width="{s*0.35:.0f}" height="4" rx="2" fill="{hi}"/></g>')


def leaf(x, y, a, length=46, fill="#4F6B3A", edge="#33482A"):
    h = length / 2
    return (f'<g {rot(x,y,a)} fill="{fill}" stroke="{edge}" stroke-width="1">'
            f'<path d="M{x-h:.0f} {y:.0f} Q{x:.0f} {y-length*0.35:.0f} {x+h:.0f} {y:.0f} Q{x:.0f} {y+length*0.35:.0f} {x-h:.0f} {y:.0f}Z"/>'
            f'<line x1="{x-h+2:.0f}" y1="{y:.0f}" x2="{x+h-2:.0f}" y2="{y:.0f}"/></g>')


def shaving(x, y, a):
    return f'<path {rot(x,y,a)} d="M{x-5:.0f} {y-2:.0f} l10 -3 l4 6 l-11 3z" fill="#FFF6DA" stroke="#E2D3A6" stroke-width=".8"/>'


def flecks(rng, n, cx, cy, rx, ry, color="#3B3229", r=1.3):
    return "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{color}"/>' for x, y in scatter(rng, n, cx, cy, rx, ry, 8))


def bean(x, y, a, length=58):
    h = length / 2
    return (f'<g {rot(x,y,a)}><rect x="{x-h:.0f}" y="{y-4:.0f}" width="{length}" height="8" rx="4" fill="#4E8A3A" stroke="#36692A"/>'
            f'<line x1="{x-h+6:.0f}" y1="{y-1:.0f}" x2="{x+h-8:.0f}" y2="{y-1:.0f}" stroke="#78B05E" stroke-width="1.5"/></g>')


def potato(x, y, a, r=17):
    return (f'<g {rot(x,y,a)}><ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r}" ry="{r*0.8:.0f}" fill="#D9A441" stroke="#A9741F"/>'
            f'<ellipse cx="{x+2:.0f}" cy="{y+1:.0f}" rx="{r*0.7:.0f}" ry="{r*0.52:.0f}" fill="#F2D27E"/>'
            f'<ellipse cx="{x-r*0.35:.0f}" cy="{y-r*0.25:.0f}" rx="{r*0.25:.0f}" ry="{r*0.12:.0f}" fill="#B9822C" opacity=".6"/></g>')


def fillet(x, y, a, w=118, h=66, top="#F6F0E4", sear="#D9A35A", edge="#B88743", flakes="#E8DCC6"):
    lines = "".join(f'<path d="M{x-w/2+18+i*20:.0f} {y-h/2+8:.0f} q6 {h/2-8:.0f} 0 {h-16:.0f}" fill="none" stroke="{flakes}" stroke-width="2"/>' for i in range(5))
    return (f'<g {rot(x,y,a)}><rect x="{x-w/2:.0f}" y="{y-h/2:.0f}" width="{w}" height="{h}" rx="{h/2.4:.0f}" fill="{sear}" stroke="{edge}"/>'
            f'<rect x="{x-w/2+7:.0f}" y="{y-h/2+6:.0f}" width="{w-14}" height="{h-12}" rx="{h/3:.0f}" fill="{top}"/>{lines}</g>')


def caper(x, y):
    return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="3.2" fill="#7E8B3A" stroke="#5B6628"/>'


def lemon_wedge(x, y, a):
    return (f'<g {rot(x,y,a)}><path d="M{x-24:.0f} {y:.0f} A24 24 0 0 0 {x+24:.0f} {y:.0f}Z" fill="#F2D23A" stroke="#C9A71C"/>'
            f'<path d="M{x-18:.0f} {y+1:.0f} A18 18 0 0 0 {x+18:.0f} {y+1:.0f}Z" fill="#FBEA8A"/>'
            + "".join(f'<line x1="{x:.0f}" y1="{y+1:.0f}" x2="{x+17*math.cos(math.radians(t)):.0f}" y2="{y+1+17*math.sin(math.radians(t)):.0f}" stroke="#F2D23A" stroke-width="1.5"/>' for t in (30, 70, 110, 150))
            + "</g>")


def brat(x, y, a, length=96):
    h = length / 2
    marks = "".join(f'<line x1="{x-h+18+i*18:.0f}" y1="{y-9:.0f}" x2="{x-h+10+i*18:.0f}" y2="{y+9:.0f}" stroke="#5A3A22" stroke-width="3" stroke-linecap="round"/>' for i in range(4))
    return (f'<g {rot(x,y,a)}><rect x="{x-h:.0f}" y="{y-13:.0f}" width="{length}" height="26" rx="13" fill="#A8683C" stroke="#7A4626"/>'
            f'<rect x="{x-h+8:.0f}" y="{y-9:.0f}" width="{length-16}" height="6" rx="3" fill="#C78955"/>{marks}</g>')


def apple_wedge(x, y, a):
    return (f'<g {rot(x,y,a)}><path d="M{x-22:.0f} {y:.0f} Q{x:.0f} {y-22:.0f} {x+22:.0f} {y:.0f}Z" fill="#B8322C"/>'
            f'<path d="M{x-18:.0f} {y-1:.0f} Q{x:.0f} {y-17:.0f} {x+18:.0f} {y-1:.0f}Z" fill="#F3DDA0"/>'
            f'<ellipse cx="{x:.0f}" cy="{y-6:.0f}" rx="5" ry="2.5" fill="#D9B86A"/></g>')


def onion_wedge(x, y, a):
    return (f'<g {rot(x,y,a)} fill="none" stroke-linecap="round">'
            f'<path d="M{x-16:.0f} {y+6:.0f} Q{x:.0f} {y-18:.0f} {x+16:.0f} {y+6:.0f}" stroke="#7B2D5C" stroke-width="5"/>'
            f'<path d="M{x-9:.0f} {y+6:.0f} Q{x:.0f} {y-8:.0f} {x+9:.0f} {y+6:.0f}" stroke="#B66A97" stroke-width="4"/></g>')


def sprout(x, y, a, r=13):
    return (f'<g {rot(x,y,a)}><circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#5E8A35" stroke="#41652A"/>'
            f'<path d="M{x-r+3:.0f} {y:.0f} Q{x:.0f} {y-r+4:.0f} {x+r-3:.0f} {y:.0f} Q{x:.0f} {y+r-4:.0f} {x-r+3:.0f} {y:.0f}Z" fill="#B9D27A"/>'
            f'<path d="M{x+r-6:.0f} {y-r+4:.0f} a{r} {r} 0 0 1 4 8" fill="none" stroke="#3E2A16" stroke-width="3"/></g>')


def thyme(x, y, a):
    leaves = "".join(f'<ellipse cx="{x-14+i*7:.0f}" cy="{y + (-3 if i % 2 else 3):.0f}" rx="3" ry="1.6" fill="#6E8B4E"/>' for i in range(5))
    return f'<g {rot(x,y,a)}><line x1="{x-18:.0f}" y1="{y:.0f}" x2="{x+18:.0f}" y2="{y:.0f}" stroke="#7A6A48" stroke-width="1.2"/>{leaves}</g>'


def rice(rng, cx, cy, rx, ry, n=260):
    grains = "".join(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="4" ry="1.8" fill="#FFFFFF" stroke="#E4DFD3" stroke-width=".6" {rot(x,y,rng.uniform(0,180))}/>' for x, y in scatter(rng, n, cx, cy, rx, ry, 5.5, 4000))
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx+6}" ry="{ry+6}" fill="#F7F4EC"/>{grains}'


def bokchoy(x, y, a):
    return (f'<g {rot(x,y,a)}><path d="M{x-34:.0f} {y:.0f} Q{x:.0f} {y-24:.0f} {x+30:.0f} {y-4:.0f} L{x+30:.0f} {y+4:.0f} Q{x:.0f} {y+24:.0f} {x-34:.0f} {y:.0f}Z" fill="#3F7A36" stroke="#2C5A26"/>'
            f'<path d="M{x-4:.0f} {y:.0f} L{x+34:.0f} {y-5:.0f} L{x+34:.0f} {y+5:.0f}Z" fill="#DDEBC2" stroke="#B9CC97"/></g>')


def cucumber(x, y, r=11):
    return (f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#3E6B2E"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{r-2}" fill="#D7EAB6"/>'
            f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r-6}" fill="#C2DB98"/>')


def scallion(x, y):
    return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="4" fill="none" stroke="#5FA041" stroke-width="2.4"/>'


def sesame(rng, n, cx, cy, rx, ry):
    return "".join(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="1.8" ry="1" fill="#F6EBC8" {rot(x,y,rng.uniform(0,180))}/>' for x, y in scatter(rng, n, cx, cy, rx, ry, 6))


# ---- dishes ------------------------------------------------------------------

def halibut():
    rng = random.Random(4)
    p = [plate()]
    p += [potato(x, y, rng.uniform(0, 180)) for x, y in [(110, 150), (132, 120), (100, 186), (128, 205), (148, 170), (160, 140), (122, 238), (155, 228)]]
    p += [bean(240 + rng.uniform(-6, 6), 228 + i * 9, rng.uniform(-24, -12)) for i in range(-3, 5)]
    p.append(fillet(222, 150, -12))
    p.append(pool(222, 150, 50, 22, "#C98A2E", .35))
    p += [caper(x, y) for x, y in [(200, 140), (214, 156), (236, 144), (246, 160), (226, 168), (208, 162)]]
    p.append(flecks(rng, 18, 222, 150, 50, 22, "#3E7A2C", 2))
    p.append(lemon_wedge(178, 268, 15))
    return canvas(p, seed=4)


def butternut_pasta():
    rng = random.Random(2)
    p = [plate(), pool(188, 194, 92, 84, "#E9C27A")]
    p += [penne(x, y, rng.uniform(-90, 90)) for x, y in scatter(rng, 13, 188, 192, 80, 72, 30)]
    p += [cube(x, y, rng.uniform(0, 45)) for x, y in scatter(rng, 10, 190, 192, 78, 70, 26)]
    p += [leaf(x, y, rng.uniform(-90, 90), 40) for x, y in scatter(rng, 5, 188, 192, 60, 56, 34)]
    p += [shaving(x, y, rng.uniform(0, 90)) for x, y in scatter(rng, 8, 190, 190, 70, 64, 18)]
    p.append(flecks(rng, 10, 190, 192, 74, 66))
    return canvas(p, seed=2)


def beyond_brat_sheet_pan():
    rng = random.Random(3)
    p = [plate()]
    p += [brat(200, 150, -18), brat(190, 196, -12)]
    p += [sprout(x, y, rng.uniform(0, 360)) for x, y in [(110, 160), (128, 196), (108, 226), (150, 248), (240, 250), (270, 220), (126, 130)]]
    p += [apple_wedge(x, y, rng.uniform(-40, 40)) for x, y in [(160, 252), (205, 258), (262, 172), (276, 132)]]
    p += [onion_wedge(x, y, rng.uniform(-60, 60)) for x, y in [(118, 262), (232, 112), (290, 196), (175, 108)]]
    p += [thyme(x, y, rng.uniform(0, 180)) for x, y in [(150, 152), (250, 224)]]
    p.append(pool(196, 174, 60, 34, "#C98A2E", .25))
    return canvas(p, seed=3)


def salmon_rice_bowl():
    rng = random.Random(5)
    p = [bowl(), rice(rng, 188, 190, 112, 112)]
    p.append(fillet(196, 150, -20, w=104, h=58, top="#E9895A", sear="#9E4A23", edge="#7A3518", flakes="#F2B08C"))
    p.append(pool(196, 150, 46, 20, "#6B3A1C", .3))
    p += [bokchoy(x, y, a) for x, y, a in [(120, 214, -30), (150, 248, -10)]]
    p += [cucumber(x, y) for x, y in [(240, 216), (262, 236), (236, 244), (258, 206), (214, 236)]]
    p += [scallion(x, y) for x, y in scatter(rng, 9, 196, 160, 60, 36, 12)]
    p.append(sesame(rng, 22, 196, 160, 62, 38))
    return canvas(p, seed=5)


def shepherds_pie():
    rng = random.Random(6)
    p = [skillet()]
    p.append('<circle cx="180" cy="196" r="126" fill="#6B3E2A"/>')
    p += [f'<circle cx="{x:.0f}" cy="{y:.0f}" r="5" fill="#7FB04E"/>' for x, y in scatter(rng, 10, 180, 196, 122, 122, 20) if (x - 180) ** 2 + (y - 196) ** 2 > 112 ** 2]
    p.append('<circle cx="180" cy="196" r="112" fill="#F3E3B8"/>')
    for x, y in scatter(rng, 26, 180, 196, 98, 98, 30):
        p.append(f'<path d="M{x-14:.0f} {y+6:.0f} q14 -18 28 0" fill="none" stroke="#D9A64B" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M{x-10:.0f} {y+8:.0f} q10 -12 20 0" fill="none" stroke="#FFF4D6" stroke-width="3" stroke-linecap="round"/>')
    p += [f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="9" ry="5" fill="#C98A2E" opacity=".55"/>' for x, y in scatter(rng, 8, 180, 196, 90, 90, 40)]
    p.append(flecks(rng, 14, 180, 196, 96, 96, "#4E7A34", 1.8))
    return canvas(p, seed=6)


def cherry_half(x, y, a, r=13):
    return (f'<g {rot(x,y,a)}><circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#D8392B" stroke="#A82519"/>'
            f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r-4}" fill="#EE6B4D"/>'
            f'<circle cx="{x-3:.0f}" cy="{y-2:.0f}" r="2" fill="#F7D36A"/><circle cx="{x+3:.0f}" cy="{y+3:.0f}" r="2" fill="#F7D36A"/></g>')


def cherry_whole(x, y, r=13):
    return (f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#D8392B" stroke="#A82519"/>'
            f'<ellipse cx="{x-4:.0f}" cy="{y-5:.0f}" rx="4" ry="2.5" fill="#F59A86"/>'
            f'<path d="M{x-7:.0f} {y+2:.0f} q7 6 14 0" fill="none" stroke="#3A2A1A" stroke-width="1.5" opacity=".5"/>')


def olive(x, y, a):
    return (f'<g {rot(x,y,a)}><ellipse cx="{x:.0f}" cy="{y:.0f}" rx="10" ry="7" fill="#8FA34A" stroke="#6B7E2E"/>'
            f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="3.5" ry="2.5" fill="#C8D48A"/></g>')


def white_bean(x, y, a, fill="#F3EBD9", edge="#D6C8A8"):
    return f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="9" ry="5.5" fill="{fill}" stroke="{edge}" {rot(x,y,a)}/>'


def black_bean(x, y, a):
    return (f'<g {rot(x,y,a)}><ellipse cx="{x:.0f}" cy="{y:.0f}" rx="6.5" ry="4" fill="#2A2228" stroke="#141014"/>'
            f'<line x1="{x-3:.0f}" y1="{y-1:.0f}" x2="{x+3:.0f}" y2="{y-1:.0f}" stroke="#F2EEE8" stroke-width="1"/></g>')


def corn(x, y):
    return f'<rect x="{x-3.5:.0f}" y="{y-3.5:.0f}" width="7" height="7" rx="2" fill="#F4C842" stroke="#D2A21E" stroke-width=".8"/>'


def tofu(x, y, a, s=24):
    return cube(x, y, a, fill="#E3B467", edge="#B9873A", hi="#F3D79C", s=s)


def noodles(rng, cx, cy, rx, ry, n=26, color="#F4EEDD", edge="#DCD2B8"):
    out = []
    for _ in range(n):
        x, y = cx + rng.uniform(-rx, rx), cy + rng.uniform(-ry, ry)
        if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 > 1:
            continue
        a, L = rng.uniform(0, 180), rng.uniform(50, 90)
        d = f'M{x-L/2:.0f} {y:.0f} q{L/4:.0f} -10 {L/2:.0f} 0 t{L/2:.0f} 0'
        out.append(f'<path {rot(x,y,a)} d="{d}" fill="none" stroke="{edge}" stroke-width="7" stroke-linecap="round"/>'
                   f'<path {rot(x,y,a)} d="{d}" fill="none" stroke="{color}" stroke-width="5" stroke-linecap="round"/>')
    return "".join(out)


def edamame(x, y, a):
    return f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="7" ry="5" fill="#7DB04A" stroke="#5A8A32" {rot(x,y,a)}/>'


def carrot_stick(x, y, a, L=34):
    return f'<rect x="{x-L/2:.0f}" y="{y-2.5:.0f}" width="{L}" height="5" rx="2" fill="#F08A2C" stroke="#C9661A" stroke-width=".8" {rot(x,y,a)}/>'


def crescent(x, y, a, r=22, flesh="#F2A23A", skin="#E9D27A", stripe="#5E8A35"):
    """Roasted delicata half-moon."""
    return (f'<g {rot(x,y,a)}><path d="M{x-r:.0f} {y:.0f} A{r} {r} 0 0 0 {x+r:.0f} {y:.0f} L{x+r-8:.0f} {y:.0f} A{r-8} {r-8} 0 0 1 {x-r+8:.0f} {y:.0f}Z" fill="{flesh}" stroke="#B9661C"/>'
            f'<path d="M{x-r:.0f} {y:.0f} A{r} {r} 0 0 0 {x+r:.0f} {y:.0f}" fill="none" stroke="{skin}" stroke-width="3"/>'
            f'<path d="M{x-r*0.5:.0f} {y+r*0.86:.0f} l2 -3 M{x+r*0.5:.0f} {y+r*0.86:.0f} l-2 -3" stroke="{stripe}" stroke-width="2"/>'
            f'<path d="M{x-r+10:.0f} {y+4:.0f} A{r-10} {r-10} 0 0 0 {x+r-10:.0f} {y+4:.0f}" fill="none" stroke="#8A4A14" stroke-width="2" opacity=".45"/></g>')


def kale(x, y, a, length=54):
    h = length / 2
    edge = "".join(f'<circle cx="{x-h+6+i*8:.0f}" cy="{y-length*0.16:.0f}" r="4" fill="#2F5A33"/>' for i in range(int(length // 8)))
    return (f'<g {rot(x,y,a)}>{edge}<path d="M{x-h:.0f} {y:.0f} Q{x:.0f} {y-length*0.38:.0f} {x+h:.0f} {y:.0f} Q{x:.0f} {y+length*0.32:.0f} {x-h:.0f} {y:.0f}Z" fill="#2F5A33" stroke="#1F3F24"/>'
            f'<line x1="{x-h+3:.0f}" y1="{y:.0f}" x2="{x+h-3:.0f}" y2="{y:.0f}" stroke="#6E9A5E" stroke-width="1.5"/></g>')


def pom_seed(x, y):
    return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="4" fill="#B5172F" stroke="#7E0E20"/><circle cx="{x-1:.0f}" cy="{y-1:.0f}" r="1.3" fill="#F28A9A"/>'


def pecan(x, y, a):
    return (f'<g {rot(x,y,a)}><ellipse cx="{x:.0f}" cy="{y:.0f}" rx="12" ry="7" fill="#8A4F24" stroke="#5E3215"/>'
            f'<path d="M{x-9:.0f} {y:.0f} q3 -4 6 0 t6 0 t6 0" fill="none" stroke="#5E3215" stroke-width="1.4"/></g>')


def crumble(x, y, a, r=7, fill="#FBF8F0", edge="#E2DCCB"):
    return f'<path {rot(x,y,a)} d="M{x-r:.0f} {y:.0f} l{r*0.6:.0f} {-r:.0f} l{r:.0f} {r*0.3:.0f} l{r*0.5:.0f} {r*0.9:.0f} l{-r:.0f} {r*0.6:.0f}z" fill="{fill}" stroke="{edge}"/>'


def apple_slice(x, y, a):
    return (f'<g {rot(x,y,a)}><path d="M{x-20:.0f} {y:.0f} Q{x:.0f} {y-14:.0f} {x+20:.0f} {y:.0f}Z" fill="#C0352E"/>'
            f'<path d="M{x-17:.0f} {y-1:.0f} Q{x:.0f} {y-10:.0f} {x+17:.0f} {y-1:.0f}Z" fill="#F6E7B8"/></g>')


def avocado_slice(x, y, a):
    return (f'<g {rot(x,y,a)}><path d="M{x-26:.0f} {y:.0f} Q{x:.0f} {y-20:.0f} {x+26:.0f} {y:.0f} Q{x:.0f} {y+8:.0f} {x-26:.0f} {y:.0f}Z" fill="#D7E58C" stroke="#4F6B2A"/>'
            f'<path d="M{x-26:.0f} {y:.0f} Q{x:.0f} {y+8:.0f} {x+26:.0f} {y:.0f}" fill="none" stroke="#3D5A24" stroke-width="3"/></g>')


def gnocco(x, y, a):
    ridges = "".join(f'<line x1="{x-6+i*6:.0f}" y1="{y-6:.0f}" x2="{x-6+i*6:.0f}" y2="{y+6:.0f}" stroke="#C48A3A" stroke-width="1.2"/>' for i in range(3))
    return (f'<g {rot(x,y,a)}><ellipse cx="{x:.0f}" cy="{y:.0f}" rx="15" ry="10" fill="#E3B262" stroke="#B57E2E"/>'
            f'<ellipse cx="{x-3:.0f}" cy="{y-2:.0f}" rx="9" ry="5" fill="#F0CF8C"/>{ridges}</g>')


def mozz_pearl(x, y, r=9):
    return (f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#FFFDF6" stroke="#E6E0CF"/>'
            f'<ellipse cx="{x+2:.0f}" cy="{y+2:.0f}" rx="{r*0.7:.0f}" ry="{r*0.5:.0f}" fill="#F7EBC8" opacity=".7"/>')


def tofu_noodle_bowl():
    rng = random.Random(7)
    p = [bowl(rim="#3F5A6B"), noodles(rng, 188, 190, 104, 104, 34)]
    p.append(pool(188, 190, 80, 76, "#C9925A", .28))
    p += [tofu(x, y, rng.uniform(0, 60)) for x, y in [(160, 132), (188, 120), (214, 134), (174, 158), (204, 160), (150, 160), (230, 156)]]
    p += [carrot_stick(x, y, rng.uniform(-50, 50)) for x, y in [(124, 200), (118, 222), (136, 238), (112, 186), (140, 214)]]
    p += [cucumber(x, y) for x, y in [(240, 210), (262, 230), (242, 238), (264, 200)]]
    p += [edamame(x, y, rng.uniform(0, 180)) for x, y in scatter(rng, 9, 190, 248, 40, 22, 14)]
    p += [scallion(x, y) for x, y in scatter(rng, 7, 190, 142, 54, 28, 12)]
    p.append(flecks(rng, 14, 190, 146, 56, 30, "#C07A3E", 2.4))
    p += [leaf(x, y, rng.uniform(0, 180), 18, "#4E9A3A", "#357028") for x, y in [(206, 106), (150, 186), (226, 182)]]
    p.append(lemon_wedge(250, 120, 35).replace("#F2D23A", "#7FB241").replace("#FBEA8A", "#CDE68A").replace("#C9A71C", "#5E8A2A"))
    return canvas(p, seed=7)


def halibut_tomato_beans():
    rng = random.Random(8)
    p = [skillet()]
    p.append(pool(180, 196, 118, 118, "#C2492E", .85))
    p += [white_bean(x, y, rng.uniform(0, 180)) for x, y in scatter(rng, 26, 180, 196, 108, 108, 16)]
    p += [kale(x, y, rng.uniform(0, 180), 30).replace("#2F5A33", "#3D7A35") for x, y in scatter(rng, 6, 180, 210, 96, 90, 40)]
    p += [cherry_half(x, y, rng.uniform(0, 180), 11) for x, y in scatter(rng, 11, 180, 200, 104, 104, 28)]
    p += [olive(x, y, rng.uniform(0, 180)) for x, y in scatter(rng, 7, 180, 200, 100, 100, 30)]
    p.append(fillet(186, 178, -14, w=112, h=64))
    p.append(flecks(rng, 16, 186, 178, 48, 22, "#3E7A2C", 2))
    p.append(lemon_wedge(110, 262, -25))
    return canvas(p, seed=8)


def winter_salad():
    rng = random.Random(9)
    p = [plate(), pool(188, 192, 112, 106, "#B8C7A0", .5)]
    p += [kale(x, y, rng.uniform(0, 180), rng.uniform(44, 60)) for x, y in scatter(rng, 18, 188, 192, 104, 98, 26)]
    p.append(flecks(rng, 50, 188, 192, 96, 90, "#E9DFC4", 2.2))
    p.append(flecks(rng, 18, 188, 192, 90, 86, "#9C3B2E", 2))
    p += [crescent(x, y, rng.uniform(0, 360)) for x, y in [(150, 150), (220, 140), (250, 200), (140, 220), (200, 236), (180, 180)]]
    p += [apple_slice(x, y, rng.uniform(0, 180)) for x, y in [(116, 182), (262, 160), (232, 262)]]
    p += [pecan(x, y, rng.uniform(0, 180)) for x, y in [(196, 140), (124, 250), (270, 232), (168, 260), (230, 176)]]
    p += [crumble(x, y, rng.uniform(0, 90), rng.uniform(6, 9)) for x, y in scatter(rng, 12, 190, 192, 92, 86, 24)]
    p += [pom_seed(x, y) for x, y in scatter(rng, 22, 190, 192, 96, 90, 14)]
    return canvas(p, seed=9)


def salmon_bean_salsa():
    rng = random.Random(10)
    p = [plate(), rice(rng, 128, 196, 46, 70, 120)]
    p.append(flecks(rng, 10, 128, 196, 40, 62, "#4E9A3A", 1.8))
    p.append(fillet(222, 140, -10, w=110, h=60, top="#EE9466", sear="#B0592A", edge="#8A4119", flakes="#F6B994"))
    p.append(flecks(rng, 20, 222, 140, 48, 22, "#9A4A20", 1.8))
    salsa = scatter(rng, 40, 222, 230, 58, 34, 9)
    for i, (x, y) in enumerate(salsa):
        p.append(black_bean(x, y, rng.uniform(0, 180)) if i % 3 == 0 else corn(x, y) if i % 3 == 1 else
                 f'<rect x="{x-4:.0f}" y="{y-4:.0f}" width="8" height="8" rx="2" fill="#D8392B" {rot(x,y,rng.uniform(0,90))}/>')
    p += [avocado_slice(x, y, a) for x, y, a in [(150, 272, 10), (166, 288, 14), (182, 300, 18)]]
    p += [leaf(x, y, rng.uniform(0, 180), 16, "#4E9A3A", "#357028") for x, y in [(212, 220), (240, 240), (196, 244)]]
    p.append(lemon_wedge(272, 88, 200).replace("#F2D23A", "#7FB241").replace("#FBEA8A", "#CDE68A").replace("#C9A71C", "#5E8A2A"))
    return canvas(p, seed=10)


def crispy_gnocchi():
    rng = random.Random(11)
    p = [skillet()]
    p += [kale(x, y, rng.uniform(0, 180), 34).replace("#2F5A33", "#3D7A35") for x, y in scatter(rng, 9, 180, 196, 104, 104, 34)]
    p += [gnocco(x, y, rng.uniform(0, 180)) for x, y in scatter(rng, 20, 180, 196, 104, 104, 30)]
    p += [cherry_whole(x, y, 12) for x, y in scatter(rng, 8, 180, 196, 100, 100, 34)]
    p += [mozz_pearl(x, y) for x, y in scatter(rng, 9, 180, 196, 96, 96, 30)]
    p += [leaf(x, y, rng.uniform(0, 180), 26, "#4E9A3A", "#357028") for x, y in scatter(rng, 5, 180, 196, 80, 80, 40)]
    p.append(flecks(rng, 24, 180, 196, 100, 100, "#F6EDCB", 1.6))
    return canvas(p, seed=11)


def chicken_breast(x, y, a, s=1.0, seed=0):
    """Baked chicken breast with a golden Parmesan crust."""
    rng = random.Random(seed)
    shape = "M-62 2 C-62 -36 8 -50 56 -20 C74 -8 70 26 34 36 C-6 46 -62 38 -62 2Z"
    spots = ""
    for _ in range(9):
        sx, sy = rng.uniform(-38, 40), rng.uniform(-16, 20)
        spots += f'<ellipse cx="{sx:.0f}" cy="{sy:.0f}" rx="{rng.uniform(5,10):.0f}" ry="{rng.uniform(3,6):.0f}" fill="#C4863A" opacity=".7" {rot(sx, sy, rng.uniform(0,180))}/>'

    crumbs = "".join(f'<circle cx="{rng.uniform(-46,50):.0f}" cy="{rng.uniform(-24,28):.0f}" r="{rng.choice([1.6,2,2.4])}" fill="#F7E7B8"/>' for _ in range(22))
    herbs = "".join(f'<circle cx="{rng.uniform(-44,48):.0f}" cy="{rng.uniform(-22,26):.0f}" r="1.6" fill="#4E7A32"/>' for _ in range(14))
    return (f'<g transform="translate({x} {y}) rotate({a}) scale({s})">'
            f'<path d="{shape}" fill="#D9A55A" stroke="#A9773A" stroke-width="2"/>'
            f'<path d="{shape}" fill="#EBC777" transform="scale(.86) translate(0 -1)"/>'
            f'{spots}{crumbs}{herbs}</g>')


def mayo_parm_chicken():
    rng = random.Random(11)
    p = [plate()]
    p += [bean(x + rng.uniform(-3, 3), y + rng.uniform(-3, 3), rng.uniform(-75, -55)) for x, y in [(254, 250), (268, 242), (282, 232), (296, 220), (300, 196), (262, 268), (278, 258), (292, 246)]]
    p.append(chicken_breast(168, 138, -16, 1.28, seed=1))
    p.append(chicken_breast(170, 236, 6, 1.18, seed=2))
    return canvas(p, seed=11)


def broccoli(x, y, a, r=16):
    k = r / 16
    stem = f'<rect x="{x-4*k:.0f}" y="{y:.0f}" width="{8*k:.0f}" height="{20*k:.0f}" rx="{3*k:.0f}" fill="#A9C97A" stroke="#7FA357"/>'
    buds = "".join(f'<circle cx="{x+dx*k:.0f}" cy="{y+dy*k:.0f}" r="{rr*k:.0f}" fill="#3F7A34" stroke="#2C5A26"/>'
                   for dx, dy, rr in [(-9, -3, 9), (8, -4, 9), (0, -11, 9), (-4, 3, 8), (6, 4, 8)])
    hi = "".join(f'<circle cx="{x+dx*k:.0f}" cy="{y+dy*k:.0f}" r="{2.2*k:.1f}" fill="#6FA34A"/>' for dx, dy in [(-10, -5), (6, -7), (-1, -13), (2, 1)])
    return f'<g {rot(x,y,a)}>{stem}{buds}{hi}</g>'


def almond_slice(x, y, a):
    return (f'<g {rot(x,y,a)}><ellipse cx="{x:.0f}" cy="{y:.0f}" rx="9" ry="5" fill="#E6C48A" stroke="#B9874A"/>'
            f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="6" ry="3" fill="#F7E6C2"/></g>')


def rigatoni(x, y, a, w=34, h=17):
    ridges = "".join(f'<line x1="{x-w/2+6+i*5:.0f}" y1="{y-h/2+2:.0f}" x2="{x-w/2+6+i*5:.0f}" y2="{y+h/2-2:.0f}"/>' for i in range(5))
    return (f'<g {rot(x,y,a)}><rect x="{x-w/2:.0f}" y="{y-h/2:.0f}" width="{w}" height="{h}" rx="5" fill="#EFD28A" stroke="#C9A452"/>'
            f'<g stroke="#D6B064" stroke-width="1.2">{ridges}</g>'
            f'<ellipse cx="{x+w/2-3:.0f}" cy="{y:.0f}" rx="4" ry="{h/2-2:.0f}" fill="#C9A452"/></g>')


def ricotta(x, y, r=12, rng=None):
    rng = rng or random.Random(int(x * 7 + y))
    lumps = "".join(f'<circle cx="{x+rng.uniform(-r*0.6, r*0.6):.0f}" cy="{y+rng.uniform(-r*0.5, r*0.5):.0f}" r="{rng.uniform(r*0.45, r*0.7):.0f}" fill="#FFFDF7"/>' for _ in range(4))
    return (f'<circle cx="{x:.0f}" cy="{y+2:.0f}" r="{r}" fill="#E9E3D3"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#FFFDF7"/>{lumps}')


def asparagus(x, y, a, tip=False, L=32):
    h = L / 2
    body = f'<rect x="{x-h:.0f}" y="{y-4.5:.0f}" width="{L}" height="9" rx="4" fill="#6FA34A" stroke="#4E7E34"/>'
    scales = "".join(f'<path d="M{x-h+8+i*9:.0f} {y-3:.0f} l4 3 l-4 3" fill="none" stroke="#4E7E34" stroke-width="1.2"/>' for i in range(int(L // 10)))
    point = (f'<path d="M{x+h-4:.0f} {y-6:.0f} Q{x+h+12:.0f} {y:.0f} {x+h-4:.0f} {y+6:.0f}Z" fill="#5C7E3A" stroke="#43602A"/>'
             f'<path d="M{x+h-2:.0f} {y-3:.0f} l5 3 l-5 3" fill="none" stroke="#7E5A8A" stroke-width="1.2"/>') if tip else ""
    return f'<g {rot(x,y,a)}>{body}{scales}{point}</g>'


def zest(x, y, a):
    return f'<path {rot(x,y,a)} d="M{x-7:.0f} {y:.0f} q7 -5 14 0" fill="none" stroke="#F2C81E" stroke-width="2.6" stroke-linecap="round"/>'


def meatball(x, y, r=15, seed=0):
    rng = random.Random(seed)
    specks = "".join(f'<circle cx="{x+rng.uniform(-r*0.6, r*0.6):.0f}" cy="{y+rng.uniform(-r*0.6, r*0.6):.0f}" r="1.4" fill="#4A2A18"/>' for _ in range(4))
    return (f'<circle cx="{x+1:.0f}" cy="{y+2:.0f}" r="{r}" fill="#4E2E1C" opacity=".35"/>'
            f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#7A4A2C" stroke="#5A3420"/>'
            f'<ellipse cx="{x-r*0.3:.0f}" cy="{y-r*0.35:.0f}" rx="{r*0.45:.0f}" ry="{r*0.28:.0f}" fill="#A06D46"/>{specks}')


def berries(rng, cx, cy, rx, ry, n=12):
    out = [pool(cx, cy, rx, ry, "#8E1B2A", .95)]
    for x, y in scatter(rng, n, cx, cy, rx * 0.8, ry * 0.8, 9):
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="6" fill="#B3263A" stroke="#7A1222"/><circle cx="{x-2:.0f}" cy="{y-2:.0f}" r="1.6" fill="#E46A7A"/>')
    return "".join(out)


def swirls(rng, cx, cy, rx, ry, n, dark="#D9A64B", light="#FFF4D6"):
    out = []
    for x, y in scatter(rng, n, cx, cy, rx, ry, 26):
        out.append(f'<path d="M{x-12:.0f} {y+5:.0f} q12 -15 24 0" fill="none" stroke="{dark}" stroke-width="4" stroke-linecap="round"/>'
                   f'<path d="M{x-8:.0f} {y+7:.0f} q8 -10 16 0" fill="none" stroke="{light}" stroke-width="3" stroke-linecap="round"/>')
    return "".join(out)


def pesto_salmon_polenta():
    rng = random.Random(12)
    p = [plate(), pool(178, 204, 100, 88, "#E9C25E", .95), pool(178, 202, 90, 78, "#F6DC8E", 1)]
    p.append(swirls(rng, 178, 210, 78, 66, 7, "#E2B852", "#FBE9B4"))
    p.append(flecks(rng, 22, 178, 214, 80, 66, "#FFF8E2", 2.2))
    p.append(fillet(196, 164, -14, w=118, h=64, top="#EE9466", sear="#B0592A", edge="#8A4119", flakes="#F6B994"))
    p.append(pool(196, 160, 48, 20, "#3F6E26", .9))
    p.append(flecks(rng, 26, 196, 160, 44, 17, "#7FB04E", 2))
    p.append(flecks(rng, 10, 196, 160, 40, 15, "#E9E1B8", 1.6))
    p += [cherry_half(x, y, rng.uniform(0, 180), 13) for x, y in [(112, 238), (138, 268), (252, 246), (274, 212), (226, 274), (104, 200)]]
    p += [cherry_whole(x, y, 12) for x, y in [(170, 282), (282, 176), (124, 166)]]
    p.append(pool(196, 270, 60, 12, "#C2492E", .35))
    p += [leaf(x, y, rng.uniform(0, 180), 22, "#4E9A3A", "#357028") for x, y in [(232, 196), (152, 152)]]
    return canvas(p, seed=12)


def orange_tofu():
    rng = random.Random(13)
    p = [bowl(rim="#2F3A45"), rice(rng, 140, 214, 62, 78, 130)]
    p.append(pool(214, 160, 76, 58, "#D9792A", .45))
    p += [cube(x, y, rng.uniform(0, 60), fill="#E08A2E", edge="#B5621A", hi="#F6B96A", s=24)
          for x, y in [(186, 120), (216, 112), (244, 130), (200, 148), (230, 156), (258, 160), (174, 150), (214, 182)]]
    p += [broccoli(x, y, rng.uniform(-40, 40), 17) for x, y in [(206, 236), (240, 216), (262, 248), (228, 262), (274, 196)]]
    p += [scallion(x, y) for x, y in scatter(rng, 9, 218, 146, 54, 34, 12)]
    p.append(sesame(rng, 26, 218, 146, 56, 36))
    p += [zest(x, y, rng.uniform(0, 180)).replace("#F2C81E", "#F08A1E") for x, y in [(190, 134), (240, 146), (222, 126)]]
    return canvas(p, seed=13)


def trout_amandine():
    rng = random.Random(14)
    p = [plate()]
    p += [potato(x, y, rng.uniform(0, 180), 16) for x, y in [(108, 160), (126, 132), (100, 196), (128, 214), (146, 176), (152, 146), (122, 246)]]
    p += [bean(250 + rng.uniform(-6, 6), 226 + i * 9, rng.uniform(-30, -16)) for i in range(-3, 5)]
    p.append(fillet(222, 150, -10, w=120, h=64, top="#F4C9A2", sear="#C98A4A", edge="#A0682E", flakes="#F9DCC0"))
    p.append(pool(222, 152, 54, 24, "#B9752A", .4))
    p += [almond_slice(x, y, rng.uniform(0, 180)) for x, y in scatter(rng, 14, 222, 150, 48, 20, 12)]
    p.append(flecks(rng, 18, 222, 150, 52, 22, "#3E7A2C", 2))
    p.append(lemon_wedge(176, 270, 12))
    return canvas(p, seed=14)


def lemon_ricotta_pasta():
    rng = random.Random(15)
    p = [plate(), pool(188, 192, 98, 90, "#F4ECD2", .9)]
    p += [leaf(x, y, rng.uniform(0, 180), rng.uniform(26, 36), "#2F6A32", "#1F4A24") for x, y in scatter(rng, 10, 188, 192, 92, 84, 30)]
    p += [rigatoni(x, y, rng.uniform(-90, 90)) for x, y in scatter(rng, 16, 188, 192, 86, 78, 28)]
    p += [asparagus(x, y, rng.uniform(0, 180), tip=i % 2 == 0) for i, (x, y) in enumerate(scatter(rng, 8, 188, 192, 84, 76, 34))]
    p += [ricotta(x, y, rng.uniform(9, 13), rng) for x, y in scatter(rng, 9, 188, 192, 80, 72, 30)]
    p += [zest(x, y, rng.uniform(0, 180)) for x, y in scatter(rng, 10, 188, 192, 82, 74, 20)]
    p += [shaving(x, y, rng.uniform(0, 90)) for x, y in scatter(rng, 8, 190, 190, 76, 70, 18)]
    p.append(flecks(rng, 16, 190, 192, 80, 72))
    p.append(lemon_wedge(268, 270, -35))
    return canvas(p, seed=15)


def swedish_meatballs():
    rng = random.Random(16)
    p = [plate(), pool(160, 200, 92, 84, "#E9D6A6", 1), pool(160, 198, 84, 76, "#F5E7C2", 1)]
    p.append(swirls(rng, 150, 212, 60, 56, 6))
    p.append(pool(176, 176, 70, 54, "#B07A42", .9))
    p.append(pool(176, 174, 60, 44, "#C8955A", .7))
    p += [meatball(x, y, 16, i) for i, (x, y) in enumerate([(150, 156), (184, 144), (214, 166), (162, 188), (196, 194), (226, 202), (132, 180)])]
    p.append(flecks(rng, 20, 180, 176, 62, 46, "#3E7A2C", 2))
    p.append(berries(rng, 258, 258, 34, 26))
    return canvas(p, seed=16)


def mushroom_slice(x, y, a, s=1.0):
    return (f'<g transform="translate({x:.0f} {y:.0f}) rotate({a:.0f}) scale({s})">'
            f'<path d="M-17 2 Q-16 -15 0 -15 Q16 -15 17 2 Q10 6 5 2 L5 14 Q0 18 -5 14 L-5 2 Q-10 6 -17 2Z" fill="#C4935A" stroke="#7A4E28" stroke-width="2"/>'
            f'<path d="M-11 -1 Q-9 -9 0 -9 Q9 -9 11 -1" fill="none" stroke="#8A5A30" stroke-width="2.4"/></g>')


def pepper_strip(x, y, a, L=44):
    return (f'<g {rot(x,y,a)}><path d="M{x-L/2:.0f} {y:.0f} q{L/2:.0f} -14 {L} 0" fill="none" stroke="#A82519" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M{x-L/2:.0f} {y:.0f} q{L/2:.0f} -14 {L} 0" fill="none" stroke="#DE4A32" stroke-width="8" stroke-linecap="round"/></g>')


def greek_salmon():
    rng = random.Random(17)
    p = [plate(), rice(rng, 136, 176, 62, 74, 130)]
    p += [zest(x, y, rng.uniform(0, 180)) for x, y in scatter(rng, 8, 124, 172, 44, 56, 18)]
    p.append(fillet(212, 146, -12, w=124, h=66, top="#EE9466", sear="#B0592A", edge="#8A4119", flakes="#F6B994"))
    p.append(flecks(rng, 26, 212, 146, 50, 22, "#4F6B3A", 1.8))
    p += [pool(232, 238, 48, 40, "#E3DED0", 1), pool(232, 236, 45, 37, "#FFFEFA", 1)]
    p += [cucumber(x, y, 10) for x, y in [(214, 228), (242, 222), (250, 246), (224, 252)]]
    p.append(flecks(rng, 14, 232, 236, 36, 28, "#4E8A3A", 2))
    p += [cherry_whole(x, y, 12) for x, y in [(150, 268), (176, 256), (164, 290)]]
    p.append(lemon_wedge(108, 258, 25))
    return canvas(p, seed=17)


def fish_tacos():
    rng = random.Random(18)
    p = [plate()]
    for i, cy in enumerate((116, 190, 264)):
        w = 92 if i == 1 else 78
        p.append(f'<ellipse cx="188" cy="{cy}" rx="{w}" ry="33" fill="#EFD79A" stroke="#C9A452" stroke-width="2"/>')
        p += [f'<path {rot(x, y, rng.uniform(0, 180))} d="M{x-13:.0f} {y:.0f} q13 -9 26 0" fill="none" stroke="{c}" stroke-width="4" stroke-linecap="round"/>'
              for x, y in scatter(rng, 18, 188, cy, w * 0.78, 20, 10) for c in [rng.choice(["#7B2D5C", "#9A3F78", "#B66A97"])]]
        p += [cube(188 + dx, cy + rng.uniform(-6, 4), rng.uniform(-20, 20), fill="#F3E6CC", edge="#B9843F", hi="#D9A35A", s=26) for dx in (-40, -6, 28)]
        p.append(avocado_slice(188 + 38, cy + 10, -12))
        p.append(f'<path d="M{188-w*0.6:.0f} {cy+4} q14 -14 28 0 t28 0 t28 0" fill="none" stroke="#FFFEFA" stroke-width="4" stroke-linecap="round"/>')
        p += [leaf(x, y, rng.uniform(0, 180), 14, "#4E9A3A", "#357028") for x, y in scatter(rng, 4, 188, cy, w * 0.6, 14, 20)]
    p.append(lemon_wedge(292, 226, -60).replace("#F2D23A", "#7DB04A").replace("#C9A71C", "#4E7E34").replace("#FBEA8A", "#D3E8A0"))
    return canvas(p, seed=18)


def mushroom_risotto():
    rng = random.Random(19)
    p = [bowl(), pool(188, 190, 122, 122, "#EAD9AE", 1), pool(188, 188, 112, 112, "#F3E6C4", 1)]
    p.append("".join(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="6" ry="3" fill="#FFF8E4" stroke="#DCC58E" stroke-width=".8" {rot(x,y,rng.uniform(0,180))}/>' for x, y in scatter(rng, 170, 188, 188, 112, 112, 11, 5000)))
    p += [mushroom_slice(x, y, rng.uniform(-70, 70), 1.15) for x, y in scatter(rng, 11, 186, 184, 74, 70, 38)]
    p += [shaving(x, y, rng.uniform(0, 180)) for x, y in scatter(rng, 12, 188, 188, 92, 88, 26)]
    p += [thyme(x, y, a) for x, y, a in [(150, 128, 30), (236, 206, -40), (166, 252, 10)]]
    p.append(flecks(rng, 20, 188, 188, 100, 98))
    return canvas(p, seed=19)


def tomato_soup_grilled_cheese():
    rng = random.Random(20)
    p = [plate(), f'<circle cx="154" cy="164" r="92" fill="#2F3A45"/><circle cx="154" cy="164" r="82" fill="#C8432A"/><circle cx="154" cy="164" r="74" fill="#DB5A36"/>']
    p.append('<path d="M116 164 q0 -36 38 -36 q34 0 34 32 q0 26 -30 26 q-22 0 -22 -18 q0 -14 16 -14" fill="none" stroke="#FBE9D6" stroke-width="6" stroke-linecap="round"/>')
    p.append(flecks(rng, 18, 154, 164, 60, 60))
    for x, y, a in [(242, 236, -14), (184, 286, 14)]:
        p.append(f'<g transform="translate({x} {y}) rotate({a})"><path d="M-46 30 L46 30 L0 -40Z" fill="#F2A72E" stroke="#D2861A" stroke-width="10" stroke-linejoin="round"/>'
                 f'<path d="M-44 24 L44 24 L0 -40Z" fill="#D9A052" stroke="#9A642A" stroke-width="6" stroke-linejoin="round"/>'
                 f'<path d="M-32 17 L32 17 L0 -28Z" fill="#E9BE78"/><path d="M-16 12 L8 -10 M2 12 L16 -2" stroke="#B5793A" stroke-width="4" stroke-linecap="round"/></g>')
    return canvas(p, seed=20)


def halloumi_bowl():
    rng = random.Random(21)
    p = [bowl(), pool(188, 190, 120, 120, "#EBDDBB", 1)]
    p.append("".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="3" fill="{rng.choice(["#F8EFD6", "#D9C08A", "#A8553A"])}"/>' for x, y in scatter(rng, 330, 188, 190, 118, 118, 8, 7000)))
    p += [leaf(x, y, rng.uniform(0, 180), 38) for x, y in [(112, 134), (136, 112), (104, 166), (142, 146), (166, 100)]]
    p += [pepper_strip(x, y, a) for x, y, a in [(248, 124, 30), (270, 150, 50), (234, 146, 15), (274, 180, 70)]]
    p += [cucumber(x, y, 15) for x, y in [(110, 222), (130, 246), (152, 268), (122, 200)]]
    p += [cherry_half(x, y, rng.uniform(0, 180), 14) for x, y in [(232, 268), (262, 246), (204, 282), (282, 218)]]
    for x, y, a in [(172, 172, -18), (204, 200, 8), (186, 228, -10)]:
        p.append(f'<g {rot(x,y,a)}><rect x="{x-38}" y="{y-18}" width="76" height="36" rx="6" fill="#F7E7BE" stroke="#C08A3A" stroke-width="2"/>'
                 f'<rect x="{x-32}" y="{y-13}" width="64" height="26" rx="5" fill="#DFA24C"/><path d="M{x-22} {y-6} h28 M{x-8} {y+5} h30" stroke="#B87430" stroke-width="4" stroke-linecap="round"/></g>')
    p.append(flecks(rng, 26, 188, 196, 92, 88, "#3E7A2C", 2))
    return canvas(p, seed=21)


DISHES = {
    "greek-salmon-with-lemon-rice-cucumber-dill-yogurt": greek_salmon,
    "grouper-tacos-with-citrus-slaw-avocado": fish_tacos,
    "mushroom-risotto-with-thyme-parmesan": mushroom_risotto,
    "roasted-red-pepper-tomato-soup-with-grilled-cheese": tomato_soup_grilled_cheese,
    "crispy-halloumi-bowls-with-quinoa-lemon-herb-dressing": halloumi_bowl,
    "pesto-salmon-with-roasted-cherry-tomatoes-parmesan-polenta": pesto_salmon_polenta,
    "crispy-orange-tofu-with-broccoli-rice": orange_tofu,
    "trout-amandine-with-green-beans-roasted-potatoes": trout_amandine,
    "lemon-ricotta-pasta-with-spinach-asparagus": lemon_ricotta_pasta,
    "impossible-swedish-meatballs-with-mashed-potatoes": swedish_meatballs,
    "crispy-peanut-lime-tofu-noodle-bowls": tofu_noodle_bowl,
    "halibut-with-tomatoes-olives-white-beans": halibut_tomato_beans,
    "winter-salad-with-roasted-delicata-kale": winter_salad,
    "citrus-cumin-salmon-with-black-bean-corn-salsa": salmon_bean_salsa,
    "crispy-gnocchi-with-cherry-tomatoes-spinach-mozzarella": crispy_gnocchi,
    "halibut-with-lemon-caper-butter-crispy-potatoes": halibut,
    "butternut-squash-sage-brown-butter-pasta": butternut_pasta,
    "beyond-brat-sheet-pan-with-apples-onions-brussels-sprouts": beyond_brat_sheet_pan,
    "ginger-sesame-salmon-rice-bowls": salmon_rice_bowl,
    "mushroom-lentil-shepherd-s-pie": shepherds_pie,
    "mayo-parmesan-baked-chicken": mayo_parm_chicken,
}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for s in (sys.argv[1:] or DISHES):
        (OUT / f"{s}.svg").write_text(DISHES[s](), encoding="utf-8")
        print("drew", s)
