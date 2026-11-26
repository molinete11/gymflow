#!/usr/bin/env python3
"""Genera els wireframes de baixa fidelitat de GymFlow en SVG i PNG.

Cada pantalla parteix d'un frame de 8 px (mòbil 360 px / escriptori 1440 px)
perquè les mides i les separacions siguin coherents amb la guia d'estil.

Ús:
    python3 docs/disseny/scripts/genera_wireframes.py
"""

from __future__ import annotations

import subprocess
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "wireframes"
OUT.mkdir(parents=True, exist_ok=True)

WIRE = {
    "bg": "#F4F4F4",
    "surface": "#FFFFFF",
    "fill": "#E6E6E6",
    "fill2": "#D8D8D8",
    "fill3": "#C9C9C9",
    "border": "#9A9A9A",
    "text": "#2E2E2E",
    "muted": "#6B6B6B",
    "soft": "#F0F0F0",
}


class SVG:
    def __init__(self, width: int, height: int, bg: str = "#FFFFFF"):
        self.width = width
        self.height = height
        self.parts: list[str] = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" font-family="Inter, DejaVu Sans, sans-serif">',
            f'<rect width="{width}" height="{height}" fill="{bg}"/>',
        ]

    def rect(self, x, y, w, h, fill="none", stroke="none", sw=1, rx=0, dash=None, opacity=None):
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        if opacity is not None:
            extra += f' opacity="{opacity}"'
        self.parts.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{sw}"{extra}/>'
        )
        return self

    def line(self, x1, y1, x2, y2, stroke="#9A9A9A", sw=1, dash=None):
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" '
            f'stroke-width="{sw}"{extra}/>'
        )
        return self

    def circle(self, cx, cy, r, fill="none", stroke="none", sw=1):
        self.parts.append(
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
        )
        return self

    def text(
        self,
        x,
        y,
        value,
        size=16,
        fill="#2E2E2E",
        weight="normal",
        anchor="start",
        opacity=None,
        letter=0,
    ):
        extra = f' opacity="{opacity}"' if opacity is not None else ""
        if letter:
            extra += f' letter-spacing="{letter}"'
        self.parts.append(
            f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" '
            f'text-anchor="{anchor}"{extra}>{escape(value)}</text>'
        )
        return self

    def save(self, name: str):
        self.parts.append("</svg>")
        svg_path = OUT / f"{name}.svg"
        svg_path.write_text("\n".join(self.parts), encoding="utf-8")
        subprocess.run(
            ["rsvg-convert", "-w", str(self.width), "-h", str(self.height), "-o", str(OUT / f"{name}.png"), str(svg_path)],
            check=True,
        )
        print(f"  {name}.png")


def label(svg, x, y, value):
    svg.text(x, y, value, 12, WIRE["muted"], "600", letter=0.4)


def placeholder_lines(svg, x, y, width, lines=2, gap=14, height=8):
    for i in range(lines):
        w = width if i == 0 else width * 0.7
        svg.rect(x, y + i * gap, w, height, WIRE["fill2"], rx=4)


def logo_wire(svg, x, y, scale=1.0):
    svg.rect(x, y, 32 * scale, 32 * scale, WIRE["fill3"], WIRE["border"], 1, 8 * scale)
    svg.rect(x + 7 * scale, y + 7 * scale, 18 * scale, 4 * scale, WIRE["surface"], rx=2)
    svg.rect(x + 7 * scale, y + 15 * scale, 18 * scale, 4 * scale, WIRE["surface"], rx=2)
    svg.rect(x + 7 * scale, y + 23 * scale, 10 * scale, 4 * scale, WIRE["surface"], rx=2)
    svg.text(x + 44 * scale, y + 22 * scale, "GymFlow", 20 * scale, WIRE["text"], "700")


def sidebar(svg, h, active):
    w = 248
    svg.rect(0, 0, w, h, WIRE["surface"])
    svg.line(w, 0, w, h, WIRE["fill3"], 1)
    logo_wire(svg, 24, 24, 0.85)
    label(svg, 24, 92, "NAVEGACIÓ PRINCIPAL")
    items = [("Tauler", 116), ("Socis", 164), ("Calendari", 212), ("Accessos", 260)]
    for name, y in items:
        if name == active:
            svg.rect(12, y - 20, w - 24, 44, WIRE["fill"], rx=10)
            svg.rect(12, y - 20, 4, 44, WIRE["text"], rx=2)
        svg.circle(38, y + 2, 9, WIRE["fill2"])
        svg.text(60, y + 8, name, 16, WIRE["text"], "600" if name == active else "normal")
    label(svg, 24, h - 128, "SESSIÓ")
    svg.circle(40, h - 88, 18, WIRE["fill2"])
    placeholder_lines(svg, 68, h - 96, 96, 2, 16)
    svg.text(68, h - 52, "Tanca la sessió", 13, WIRE["muted"])


def desktop_header(svg, title, breadcrumb=None):
    svg.rect(248, 0, 1192, 88, WIRE["surface"])
    svg.line(248, 88, 1440, 88, WIRE["fill3"], 1)
    if breadcrumb:
        svg.text(280, 32, breadcrumb, 12, WIRE["muted"], "600", letter=0.4)
        svg.text(280, 64, title, 26, WIRE["text"], "700")
    else:
        svg.text(280, 54, title, 26, WIRE["text"], "700")
    svg.circle(1332, 44, 20, WIRE["fill"], WIRE["border"], 1)
    svg.text(1332, 50, "?", 18, WIRE["muted"], "700", anchor="middle")
    svg.circle(1392, 44, 20, WIRE["fill2"])
    svg.text(1392, 50, "RC", 13, WIRE["surface"], "700", anchor="middle")
    svg.text(1360, 64, "Rosa", 11, WIRE["muted"], anchor="middle")


def button(svg, x, y, w, h, text, kind="primary"):
    if kind == "primary":
        svg.rect(x, y, w, h, WIRE["fill3"], WIRE["border"], 1, h / 2)
        svg.text(x + w / 2, y + h / 2 + 5, text, 15, WIRE["surface"], "700", anchor="middle")
    elif kind == "secondary":
        svg.rect(x, y, w, h, WIRE["surface"], WIRE["border"], 1, h / 2)
        svg.text(x + w / 2, y + h / 2 + 5, text, 15, WIRE["text"], "700", anchor="middle")
    else:
        svg.rect(x, y, w, h, WIRE["fill"], rx=h / 2)
        svg.text(x + w / 2, y + h / 2 + 5, text, 15, WIRE["muted"], "700", anchor="middle")


def field(svg, x, y, w, text, h=48):
    svg.rect(x, y, w, h, WIRE["surface"], WIRE["border"], 1, 10)
    svg.text(x + 16, y + h / 2 + 5, text, 15, WIRE["muted"])


def badge(svg, x, y, text, w=None):
    w = w or max(64, 18 + len(text) * 8)
    svg.rect(x, y, w, 28, WIRE["fill"], rx=14)
    svg.text(x + w / 2, y + 19, text, 12, WIRE["text"], "700", anchor="middle")


def mobile_status(svg):
    svg.text(20, 26, "9:41", 12, WIRE["muted"], "700")
    svg.rect(312, 17, 24, 10, WIRE["fill2"], rx=3)
    svg.rect(316, 19, 16, 6, WIRE["text"], rx=2)


def mobile_header(svg, title, help_icon=True):
    svg.rect(0, 44, 360, 68, WIRE["bg"])
    svg.text(20, 82, title, 24, WIRE["text"], "700")
    if help_icon:
        svg.circle(332, 72, 18, WIRE["surface"], WIRE["border"], 1)
        svg.text(332, 78, "?", 16, WIRE["muted"], "700", anchor="middle")


def bottom_nav(svg, active):
    y = 724
    svg.rect(0, y, 360, 76, WIRE["surface"])
    svg.line(0, y, 360, y, WIRE["fill3"], 1)
    items = [("Inici", 48), ("Reserves", 136), ("Rutina", 224), ("Perfil", 312)]
    for name, cx in items:
        if name == active:
            svg.rect(cx - 40, y + 8, 80, 60, WIRE["fill"], rx=14)
        svg.circle(cx, y + 30, 9, WIRE["fill3"] if name == active else WIRE["fill2"])
        svg.text(cx, y + 58, name, 11, WIRE["text"] if name == active else WIRE["muted"], "700", anchor="middle")


def recepcio_inici_sessio():
    svg = SVG(1440, 900, WIRE["bg"])
    svg.rect(0, 0, 680, 900, WIRE["fill2"])
    logo_wire(svg, 64, 56, 1.0)
    svg.text(64, 340, "Entra al club", 46, WIRE["text"], "700")
    svg.text(64, 386, "Gestiona socis, classes i accessos", 22, WIRE["text"])
    svg.text(64, 420, "des d'un sol lloc.", 22, WIRE["text"])
    svg.rect(64, 496, 360, 180, WIRE["fill"], WIRE["border"], 1, 16, dash="8 8")
    label(svg, 84, 528, "IL·LUSTRACIÓ / ESPAI RESERVAT")
    svg.rect(84, 552, 320, 100, WIRE["surface"], WIRE["border"], 1, 10)
    svg.text(244, 608, "Imatge de marca", 14, WIRE["muted"], anchor="middle")

    svg.rect(840, 150, 440, 600, WIRE["surface"], WIRE["border"], 1, 20)
    svg.text(880, 226, "Inicia sessió", 30, WIRE["text"], "700")
    svg.text(880, 256, "Utilitza el teu compte de recepció.", 15, WIRE["muted"])
    label(svg, 880, 306, "CORREU ELECTRÒNIC")
    field(svg, 880, 320, 360, "nom@clubturo.cat")
    label(svg, 880, 394, "CONTRASENYA")
    field(svg, 880, 408, 360, "••••••••")
    svg.text(880, 492, "Has oblidat la contrasenya?", 14, WIRE["text"])
    button(svg, 880, 520, 360, 52, "Entra")
    svg.line(880, 610, 1240, 610, WIRE["fill3"], 1)
    svg.text(1060, 646, "Accés només per al personal del club", 12, WIRE["muted"], anchor="middle")
    svg.text(880, 766, "Club Esportiu Turó · 2026", 12, WIRE["muted"], opacity=0.8)
    svg.save("recepcio-inici-sessio")


def recepcio_tauler():
    svg = SVG(1440, 900, WIRE["bg"])
    sidebar(svg, 900, "Tauler")
    desktop_header(svg, "Bon dia, Rosa", "TAULER")
    svg.text(280, 124, "Resum del dia · Dijous, 19 de novembre", 14, WIRE["muted"])

    kpis = [
        (280, "Socis actius", "1.200", "+12 aquest mes"),
        (548, "Reserves avui", "86", "72 % d'ocupació"),
        (816, "Inasistències", "4", "-2 respecte ahir"),
        (1084, "Accessos", "143", "fins a les 10:30"),
    ]
    for x, title, value, sub in kpis:
        svg.rect(x, 152, 236, 120, WIRE["surface"], WIRE["border"], 1, 14)
        svg.text(x + 20, 182, title, 13, WIRE["muted"], "600")
        svg.text(x + 20, 228, value, 32, WIRE["text"], "700")
        svg.text(x + 20, 254, sub, 12, WIRE["muted"])

    svg.rect(280, 304, 740, 548, WIRE["surface"], WIRE["border"], 1, 16)
    svg.text(304, 340, "Properes classes", 20, WIRE["text"], "700")
    svg.text(996, 340, "Veure calendari", 13, WIRE["muted"], anchor="end")
    svg.rect(304, 360, 692, 40, WIRE["fill"], rx=8)
    for x, t in [(320, "HORA"), (416, "CLASSE"), (616, "SALA"), (720, "OCUPACIÓ"), (884, "ESTAT")]:
        svg.text(x, 385, t, 11, WIRE["muted"], "700", letter=0.5)
    rows = [
        ("10:00", "Ioga", "Sala 1", 0.8, "12 places"),
        ("11:00", "Spinning", "Sala 2", 1.0, "Ple"),
        ("12:00", "Pilates", "Sala 1", 0.55, "9 places"),
        ("17:30", "Funcional", "Sala 3", 0.35, "14 places"),
        ("18:30", "Zumba", "Sala 2", 0.72, "7 places"),
        ("19:30", "Spinning", "Sala 2", 0.9, "3 places"),
    ]
    for i, (h, name, room, occ, state) in enumerate(rows):
        y = 416 + i * 68
        svg.line(304, y, 996, y, WIRE["fill"], 1)
        svg.text(320, y + 40, h, 16, WIRE["text"], "700")
        svg.text(416, y + 40, name, 16, WIRE["text"])
        svg.text(616, y + 40, room, 14, WIRE["muted"])
        svg.rect(720, y + 24, 140, 12, WIRE["fill"], rx=6)
        svg.rect(720, y + 24, 140 * occ, 12, WIRE["fill3"], rx=6)
        if occ >= 1:
            badge(svg, 878, y + 16, "Ple", 78)
        else:
            svg.text(884, y + 40, state, 13, WIRE["muted"])
        svg.text(996, y + 40, "›", 20, WIRE["muted"], anchor="end")

    svg.rect(1044, 304, 368, 260, WIRE["surface"], WIRE["border"], 1, 16)
    svg.text(1068, 340, "Accessos recents", 20, WIRE["text"], "700")
    for i in range(5):
        y = 368 + i * 38
        svg.circle(1084, y + 10, 11, WIRE["fill2"])
        svg.rect(1106, y + 3, 150, 8, WIRE["fill2"], rx=4)
        svg.rect(1106, y + 16, 90, 6, WIRE["fill"], rx=3)
        svg.text(1388, y + 13, "10:2" + str(i), 11, WIRE["muted"], anchor="end")

    svg.rect(1044, 584, 368, 268, WIRE["surface"], WIRE["border"], 1, 16)
    svg.text(1068, 620, "Avisos", 20, WIRE["text"], "700")
    for i, t in enumerate(["2 quotes per renovar", "Sala 3 en manteniment", "Falten monitors dijous"]):
        y = 654 + i * 58
        svg.rect(1068, y, 320, 42, WIRE["soft"], rx=8)
        svg.circle(1088, y + 21, 10, WIRE["fill3"])
        svg.text(1108, y + 26, t, 12, WIRE["text"])
    svg.save("recepcio-tauler")


def recepcio_llista():
    svg = SVG(1440, 900, WIRE["bg"])
    sidebar(svg, 900, "Socis")
    desktop_header(svg, "Socis", "GESTIÓ")
    button(svg, 1192, 108, 220, 48, "+ Nou soci")
    svg.rect(280, 184, 560, 44, WIRE["surface"], WIRE["border"], 1, 10)
    svg.text(300, 212, "Cerca per nom, cognom o correu…", 14, WIRE["muted"])
    svg.rect(864, 184, 260, 44, WIRE["surface"], WIRE["border"], 1, 10)
    svg.text(884, 212, "Totes les quotes", 14, WIRE["muted"])
    svg.text(1094, 212, "▾", 14, WIRE["muted"])
    svg.rect(1148, 184, 264, 44, WIRE["surface"], WIRE["border"], 1, 10)
    svg.text(1168, 212, "Tots els estats", 14, WIRE["muted"])
    svg.text(1390, 212, "▾", 14, WIRE["muted"])

    svg.rect(280, 256, 1132, 552, WIRE["surface"], WIRE["border"], 1, 16)
    svg.rect(280, 256, 1132, 48, WIRE["fill"], rx=16)
    svg.rect(280, 288, 1132, 16, WIRE["fill"])
    cols = [(304, "SOCI"), (584, "CORREU"), (854, "QUOTA"), (1004, "ESTAT"), (1184, "ACCIÓ")]
    for x, t in cols:
        svg.text(x, 286, t, 11, WIRE["muted"], "700", letter=0.5)
    names = [
        ("Marta Puig", "marta.puig@mail.cat", "Mensual", "Actiu"),
        ("Jordi Serra", "jordi.serra@mail.cat", "Trimestral", "Actiu"),
        ("Laia Ferrer", "laia.ferrer@mail.cat", "Mensual", "Pendent"),
        ("Pau Vidal", "pau.vidal@mail.cat", "Anual", "Actiu"),
        ("Nuria Soler", "nuria.soler@mail.cat", "Mensual", "Baixa"),
        ("Marc Riera", "marc.riera@mail.cat", "Mensual", "Actiu"),
        ("Anna Bosch", "anna.bosch@mail.cat", "Trimestral", "Actiu"),
        ("Omar Haddad", "omar.haddad@mail.cat", "Mensual", "Pendent"),
    ]
    for i, (name, mail, quota, state) in enumerate(names):
        y = 304 + i * 58
        svg.line(304, y + 34, 1388, y + 34, WIRE["fill"], 1)
        svg.circle(320, y + 17, 14, WIRE["fill2"])
        svg.text(344, y + 22, name, 15, WIRE["text"], "600")
        svg.text(584, y + 22, mail, 14, WIRE["muted"])
        svg.text(854, y + 22, quota, 14, WIRE["text"])
        badge(svg, 1004, y + 3, state, 88 if state != "Actiu" else 72)
        svg.text(1184, y + 22, "Veure fitxa", 13, WIRE["text"])
        svg.text(1388, y + 22, "⋮", 18, WIRE["muted"], anchor="end")

    svg.text(300, 846, "Mostrant 1–8 de 1.200 socis", 13, WIRE["muted"])
    button(svg, 1152, 822, 96, 40, "Anterior", "ghost")
    button(svg, 1260, 822, 96, 40, "Següent", "secondary")
    svg.save("recepcio-llista-socis")


def recepcio_fitxa():
    svg = SVG(1440, 900, WIRE["bg"])
    sidebar(svg, 900, "Socis")
    desktop_header(svg, "Marta Puig", "SOCIS / FITXA")
    button(svg, 1064, 108, 170, 48, "Exporta PDF", "secondary")
    button(svg, 1248, 108, 164, 48, "Edita")
    svg.rect(280, 184, 356, 624, WIRE["surface"], WIRE["border"], 1, 16)
    svg.circle(458, 270, 52, WIRE["fill2"])
    svg.text(458, 282, "MP", 28, WIRE["surface"], "700", anchor="middle")
    svg.text(458, 360, "Marta Puig", 24, WIRE["text"], "700", anchor="middle")
    svg.text(458, 388, "Sòcia des del 2021", 13, WIRE["muted"], anchor="middle")
    badge(svg, 414, 408, "Activa", 88)
    svg.line(304, 460, 612, 460, WIRE["fill"], 1)
    rows = [("Correu", "marta.puig@mail.cat"), ("Telèfon", "612 345 678"), ("Quota", "Mensual · 39 €"), ("Alta", "12/09/2021")]
    for i, (k, v) in enumerate(rows):
        y = 498 + i * 62
        svg.text(304, y, k, 12, WIRE["muted"], "600")
        svg.text(304, y + 22, v, 15, WIRE["text"])
        svg.line(304, y + 38, 612, y + 38, WIRE["fill"], 1)
    label(svg, 304, 780, "NOTES DE RECEPCIÓ")
    placeholder_lines(svg, 304, 796, 280, 2, 16)

    sw = 748
    cards = [
        (656, 184, 360, 170, "Quota", "39 € / mes", "Següent cobrament: 1 de desembre"),
        (1044, 184, 368, 170, "Assistència", "18 classes", "Aquest mes · 92 % d'assistència"),
        (656, 378, 360, 190, "Propera reserva", "Spinning", "Dimarts 19:00 · Sala 2"),
        (1044, 378, 368, 190, "Objectiu", "3 / 4", "Classes aquesta setmana"),
    ]
    for x, y, w, h, title, value, sub in cards:
        svg.rect(x, y, w, h, WIRE["surface"], WIRE["border"], 1, 16)
        svg.text(x + 24, y + 38, title, 13, WIRE["muted"], "600")
        svg.text(x + 24, y + 82, value, 28, WIRE["text"], "700")
        svg.text(x + 24, y + 112, sub, 12, WIRE["muted"])
        placeholder_lines(svg, x + 24, y + 138, w - 72, 1, 14)

    svg.rect(656, 596, 756, 212, WIRE["surface"], WIRE["border"], 1, 16)
    svg.text(680, 634, "Últimes assistències", 18, WIRE["text"], "700")
    for i in range(4):
        y = 658 + i * 34
        svg.circle(696, y + 10, 7, WIRE["fill3"])
        svg.text(716, y + 15, ["Ioga", "Spinning", "Pilates", "Funcional"][i], 13, WIRE["text"])
        svg.text(920, y + 15, ["12/11", "10/11", "08/11", "06/11"][i], 12, WIRE["muted"])
        svg.rect(1110, y + 5, 190, 8, WIRE["fill"], rx=4)
    svg.save("recepcio-fitxa-soci")


def soci_inici():
    svg = SVG(360, 800, WIRE["bg"])
    mobile_status(svg)
    mobile_header(svg, "GymFlow")
    svg.text(20, 140, "Hola, Marta", 26, WIRE["text"], "700")
    svg.text(20, 164, "Dijous, 19 de novembre", 14, WIRE["muted"])

    label(svg, 20, 204, "PROPERA CLASSE")
    svg.rect(20, 216, 320, 196, WIRE["surface"], WIRE["border"], 1, 18)
    svg.rect(40, 236, 80, 80, WIRE["fill2"], rx=12)
    svg.text(80, 282, "SP", 18, WIRE["surface"], "700", anchor="middle")
    svg.text(136, 260, "Spinning", 24, WIRE["text"], "700")
    svg.text(136, 286, "Dimarts 19:00 · Sala 2", 14, WIRE["muted"])
    badge(svg, 136, 306, "3 places lliures", 132)
    button(svg, 40, 350, 140, 44, "Reservar")
    button(svg, 194, 350, 126, 44, "Veure detall", "secondary")

    label(svg, 20, 456, "LA MEVA RUTINA")
    svg.rect(20, 468, 320, 104, WIRE["surface"], WIRE["border"], 1, 16)
    svg.circle(52, 520, 20, WIRE["fill"])
    svg.text(84, 514, "Força · Cos superior", 16, WIRE["text"], "600")
    svg.text(84, 538, "4 exercicis · 30 min", 13, WIRE["muted"])
    svg.text(320, 526, "›", 22, WIRE["muted"], anchor="end")

    svg.rect(20, 596, 320, 56, WIRE["surface"], WIRE["border"], 1, 14)
    svg.circle(48, 624, 16, WIRE["fill"])
    svg.text(80, 630, "Mode entrenament", 16, WIRE["text"], "600")
    label(svg, 276, 607, "FUTUR")
    svg.rect(308, 612, 10, 16, WIRE["fill3"], rx=5)
    svg.line(313, 628, 313, 634, WIRE["muted"], 2)
    svg.line(306, 634, 320, 634, WIRE["muted"], 2)
    svg.circle(313, 620, 8, "none", WIRE["muted"], 1.5)

    label(svg, 20, 686, "PROGRÉS")
    for i, h in enumerate([18, 26, 22, 34, 30]):
        svg.rect(20 + i * 64, 704 + (34 - h), 44, h, WIRE["fill3"], rx=4)
    svg.text(324, 740, "4 setmanes", 11, WIRE["muted"], anchor="end")
    bottom_nav(svg, "Inici")
    svg.save("soci-inici")


def soci_calendari():
    svg = SVG(360, 800, WIRE["bg"])
    mobile_status(svg)
    mobile_header(svg, "Reserves")
    svg.text(20, 140, "Setmana del 16 al 22 de novembre", 13, WIRE["muted"])

    days = [("Dl", "16"), ("Dt", "17"), ("Dc", "18"), ("Dj", "19"), ("Dv", "20")]
    for i, (d, n) in enumerate(days):
        x = 20 + i * 64
        active = i == 1
        svg.rect(x, 156, 56, 68, WIRE["fill"] if active else WIRE["surface"], WIRE["border"], 1, 12)
        svg.text(x + 28, 180, d, 12, WIRE["muted"], "600", anchor="middle")
        svg.text(x + 28, 208, n, 20, WIRE["text"], "700", anchor="middle")

    label(svg, 20, 258, "DIMARTS 17")
    classes = [
        (270, "Ioga", "18:00 · Sala 1", "5 places lliures", "Reservar", "open"),
        (442, "Spinning", "19:00 · Sala 2", "3 places lliures", "Reservar", "open"),
        (614, "Pilates", "20:00 · Sala 1", "Plena", "Plena", "full"),
    ]
    for y, name, time, places, action, state in classes:
        svg.rect(20, y, 320, 156, WIRE["surface"], WIRE["border"], 1, 16)
        svg.rect(36, y + 16, 72, 72, WIRE["fill2"], rx=10)
        svg.text(72, y + 58, name[:2].upper(), 16, WIRE["surface"], "700", anchor="middle")
        svg.text(124, y + 38, name, 20, WIRE["text"], "700")
        svg.text(124, y + 62, time, 13, WIRE["muted"])
        if state == "full":
            svg.circle(132, y + 88, 7, WIRE["fill3"])
            svg.text(146, y + 93, "Plena · apunta't a la llista d'espera", 12, WIRE["muted"])
            button(svg, 124, y + 108, 200, 36, "Llista d'espera", "ghost")
        else:
            badge(svg, 124, y + 78, places, 120)
            button(svg, 214, y + 100, 110, 40, action, "secondary")
    bottom_nav(svg, "Reserves")
    svg.save("soci-calendari")


def guia_estil():
    svg = SVG(1200, 1500, "#FFFFFF")
    svg.text(64, 84, "GymFlow · Guia d'estil", 40, "#1C1B1F", "700")
    svg.text(64, 116, "Colors per rol, tipografia, espaiat i estats dels controls · WCAG 2.2 AA", 17, "#5C5F63")

    svg.text(64, 180, "Logotip", 24, "#1C1B1F", "700")
    svg.rect(64, 204, 64, 64, "#0B6E4F", rx=16)
    svg.rect(78, 218, 36, 8, "#FFFFFF", rx=4)
    svg.rect(78, 232, 36, 8, "#FFFFFF", rx=4)
    svg.rect(78, 246, 22, 8, "#FFFFFF", rx=4)
    svg.text(148, 236, "GymFlow", 32, "#1C1B1F", "700")
    svg.text(148, 260, "Club Esportiu Turó", 14, "#5C5F63")
    svg.text(420, 232, "Versió principal sobre fons clar", 14, "#5C5F63")
    svg.rect(420, 246, 64, 40, "#1C1B1F", rx=10)
    svg.text(492, 272, "Versió reduïda / icona", 14, "#5C5F63")
    svg.text(700, 232, "No deformar · no girar · no canviar colors", 14, "#5C5F63")

    svg.text(64, 330, "Paleta de colors", 24, "#1C1B1F", "700")
    roles = [
        ("primary", "#0B6E4F", "Acció principal"),
        ("onPrimary", "#FFFFFF", "Text sobre primary"),
        ("secondary", "#FF7A3D", "Acció secundària"),
        ("onSecondary", "#1C1B1F", "Text sobre secondary"),
        ("surface", "#FAFAF7", "Fons de l'app"),
        ("onSurface", "#1C1B1F", "Text normal"),
        ("surfaceVariant", "#E7E5DF", "Fons de suport"),
        ("outline", "#74777F", "Vores i separadors"),
        ("error", "#B3261E", "Errors"),
        ("success", "#1B5E20", "Confirmació"),
    ]
    for i, (role, hexv, use) in enumerate(roles):
        col = i % 5
        row = i // 5
        x = 64 + col * 220
        y = 360 + row * 150
        svg.rect(x, y, 184, 72, hexv, "#D0CEC8", 1, 12)
        svg.text(x, y + 96, role, 15, "#1C1B1F", "700")
        svg.text(x, y + 116, hexv, 13, "#5C5F63")
        svg.text(x, y + 134, use, 12, "#5C5F63")

    svg.text(64, 700, "Tipografia · Inter", 24, "#1C1B1F", "700")
    svg.text(64, 752, "Display · 36 px · 700", 12, "#5C5F63")
    svg.text(64, 792, "Entrena millor", 36, "#1C1B1F", "700")
    svg.text(64, 840, "Headline · 28 px · 700", 12, "#5C5F63")
    svg.text(64, 876, "La teva propera classe", 28, "#1C1B1F", "700")
    svg.text(64, 918, "Title · 22 px · 600", 12, "#5C5F63")
    svg.text(64, 952, "Reserves de la setmana", 22, "#1C1B1F", "600")
    svg.text(64, 994, "Body · 16 px · 400", 12, "#5C5F63")
    svg.text(64, 1024, "Spinning · Dimarts 19:00 · Sala 2", 16, "#1C1B1F")
    svg.text(64, 1064, "Label · 12 px · 600 · majúscules", 12, "#5C5F63")
    svg.text(64, 1090, "PROPERA CLASSE", 12, "#1C1B1F", "600", letter=1.2)

    svg.text(64, 1150, "Espaiat · base de 8 px", 24, "#1C1B1F", "700")
    for i, (name, val) in enumerate([("xs", 4), ("s", 8), ("m", 16), ("l", 24), ("xl", 32), ("2xl", 48)]):
        x = 64 + i * 160
        svg.rect(x, 1176, val * 2, 24, "#0B6E4F", rx=4)
        svg.text(x, 1224, f"{name} · {val} px", 13, "#5C5F63")

    svg.text(64, 1290, "Controls i estats", 24, "#1C1B1F", "700")
    states = ["Normal", "Hover", "Focus", "Premut", "Desactivat"]
    for i, state in enumerate(states):
        x = 64 + i * 220
        disabled = state == "Desactivat"
        svg.rect(x, 1320, 180, 56, "#0B6E4F" if not disabled else "#0B6E4F", rx=28, opacity=0.4 if disabled else 1)
        svg.text(x + 90, 1355, "Reservar", 16, "#FFFFFF", "700", anchor="middle")
        if state == "Focus":
            svg.rect(x - 5, 1315, 190, 66, "none", "#1C1B1F", 3, 33)
        svg.text(x, 1402, state, 13, "#5C5F63", "600")
    svg.text(64, 1464, "Focus visible obligatori (WCAG 2.4.7) · objectius tàctils mínim 24×24 px, recomanat 48×48 px", 13, "#5C5F63")
    svg.save("guia-estil")


def main():
    print("Generant wireframes…")
    recepcio_inici_sessio()
    recepcio_tauler()
    recepcio_llista()
    recepcio_fitxa()
    soci_inici()
    soci_calendari()
    print("Generant guia d'estil…")
    guia_estil()


if __name__ == "__main__":
    main()
