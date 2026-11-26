# -*- coding: utf-8 -*-
"""Pustaka kecil SVG: diagram himpunan, bagan, dan ikon."""
NAVY, BLUE, RED, GOLD, WHITE, LGREY = "#123B5D", "#2878B5", "#D71920", "#D9A441", "#FFFFFF", "#F3F5F7"
FONT = "font-family:'Segoe UI',Arial,sans-serif;"


def svg(w, h, inner, cls="", style=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" class="{cls}" viewBox="0 0 {w} {h}" '
            f'width="{w}" height="{h}" style="{style}">{inner}</svg>')


def ell(cx, cy, rx, ry, fill=BLUE, op=0.12, stroke=BLUE, sw=1.6, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" fill-opacity="{op}" '
            f'stroke="{stroke}" stroke-width="{sw}"{d}/>')


def txt(x, y, s, size=11, fill=NAVY, anchor="middle", weight="600", italic=False, extra=""):
    st = "font-style:italic;" if italic else ""
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{fill}" '
            f'style="{FONT}font-size:{size}px;font-weight:{weight};{st}" {extra}>{s}</text>')


def cross(x, y, s=6, color=RED, sw=2.2):
    return (f'<path d="M{x-s} {y-s} L{x+s} {y+s} M{x+s} {y-s} L{x-s} {y+s}" stroke="{color}" '
            f'stroke-width="{sw}" stroke-linecap="round" fill="none"/>')


def line(x1, y1, x2, y2, color=NAVY, sw=1.5, dash=None, arrow=False):
    import math
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out = f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{sw}" stroke-linecap="round"{d}/>'
    if arrow:
        a = math.atan2(y2 - y1, x2 - x1)
        L = 7
        p1 = (x2 - L * math.cos(a - 0.45), y2 - L * math.sin(a - 0.45))
        p2 = (x2 - L * math.cos(a + 0.45), y2 - L * math.sin(a + 0.45))
        out += f'<path d="M{p1[0]:.1f} {p1[1]:.1f} L{x2} {y2} L{p2[0]:.1f} {p2[1]:.1f}" stroke="{color}" stroke-width="{sw}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return out


# ---------------------------------------------------------------- diagram AEIO
def aeio(kind, w=170, h=96):
    s_col, p_col = BLUE, NAVY
    inner = ""
    if kind == "A":
        inner += ell(85, 50, 42, 40, p_col, .10, p_col)
        inner += ell(85, 60, 22, 20, s_col, .25, s_col)
        inner += txt(85, 20, "P", 12, p_col) + txt(85, 64, "S", 12, s_col)
    elif kind == "E":
        inner += ell(45, 50, 32, 32, s_col, .22, s_col) + ell(125, 50, 32, 32, p_col, .12, p_col)
        inner += txt(45, 54, "S", 12, s_col) + txt(125, 54, "P", 12, p_col)
    elif kind == "I":
        inner += ell(68, 50, 36, 36, s_col, .22, s_col) + ell(102, 50, 36, 36, p_col, .12, p_col)
        inner += txt(46, 16, "S", 12, s_col) + txt(124, 16, "P", 12, p_col) + cross(85, 50, 6)
    elif kind == "O":
        inner += ell(68, 50, 36, 36, s_col, .22, s_col) + ell(102, 50, 36, 36, p_col, .12, p_col)
        inner += txt(46, 16, "S", 12, s_col) + txt(124, 16, "P", 12, p_col) + cross(50, 50, 6)
    return svg(w, h, inner)


# ---------------------------------------------------------------- himpunan bersarang
def nested(labels, w=300, h=190, hl=None, colors=None):
    """labels = [terluar, tengah, terdalam]"""
    c = colors or [NAVY, BLUE, RED]
    out = ell(w / 2, h / 2, w / 2 - 4, h / 2 - 4, c[0], .07, c[0], 2)
    out += ell(w / 2, h / 2 + h * .11, (w / 2 - 4) * .68, (h / 2 - 4) * .70, c[1], .12, c[1], 2)
    out += ell(w / 2, h / 2 + h * .23, (w / 2 - 4) * .36, (h / 2 - 4) * .35, c[2], .18, c[2], 2)
    fs0 = 10.5 if len(labels[0]) > 16 else 12.5
    fs1 = 10.5 if len(labels[1]) > 11 else 12.5
    fs2 = 10.5 if len(labels[2]) > 9 else 12
    out += txt(w / 2, h * .18, labels[0], fs0, c[0], weight="700")
    out += txt(w / 2, h * .42, labels[1], fs1, c[1], weight="700")
    out += txt(w / 2, h * .74 + 4, labels[2], fs2, c[2], weight="700")
    return svg(w, h, out)


def compare_valid(w=250, h=150):
    return nested(["Hewan", "Mamalia", "Kucing"], w, h)


def compare_invalid(w=250, h=150):
    out = ell(w / 2, h / 2, w / 2 - 4, h / 2 - 4, NAVY, .07, NAVY, 2)
    out += txt(w / 2, 24, "Mamalia", 13, NAVY, weight="700")
    out += ell(78, 88, 40, 36, BLUE, .20, BLUE, 2) + txt(78, 92, "Kucing", 12, BLUE, weight="700")
    out += ell(172, 88, 40, 36, RED, .14, RED, 2) + txt(172, 92, "Anjing", 12, RED, weight="700")
    out += txt(125, 92, "?", 22, RED, weight="800")
    return svg(w, h, out)


def claim_invalid(w=250, h=150):
    """Yang diklaim kesimpulan: kucing berada di dalam anjing (tidak dijamin)."""
    out = ell(w / 2, h / 2, w / 2 - 4, h / 2 - 4, NAVY, .07, NAVY, 2, dash="5 4")
    out += txt(w / 2, 24, "Mamalia", 13, NAVY, weight="700")
    out += ell(125, 88, 56, 44, RED, .14, RED, 2, dash="4 3") + txt(125, 60, "Anjing", 12, RED, weight="700")
    out += ell(125, 98, 26, 22, BLUE, .22, BLUE, 2, dash="4 3") + txt(125, 102, "Kucing", 11, BLUE, weight="700")
    out += cross(205, 40, 9, RED, 3)
    return svg(w, h, out)


def badge(n, color=NAVY, size=22):
    return (f'<span class="num" style="width:{size}px;height:{size}px;background:{color};">{n}</span>')
