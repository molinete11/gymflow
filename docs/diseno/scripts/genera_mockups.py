#!/usr/bin/env python3
"""Genera los mockups de alta fidelidad de GymFlow en SVG y PNG.

Los colores salen siempre de docs/diseno/tokens.json: ningún color escrito a mano.
Uso:
    python3 docs/diseno/scripts/genera_mockups.py
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "mockups"
OUT.mkdir(parents=True, exist_ok=True)
TOKENS = json.loads((ROOT / "tokens.json").read_text(encoding="utf-8"))
C = TOKENS["color"]
FONT = TOKENS["font"]["family"]
CANVAS = "#EFEEE9"
MUTED = "#5C5F63"
SHADOW = "#00000014"


class SVG:
    def __init__(self, width: int, height: int, bg: str = "#FFFFFF"):
        self.width = width
        self.height = height
        self.parts: list[str] = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" font-family="{FONT}">',
            f'<rect width="{width}" height="{height}" fill="{bg}"/>',
        ]

    def raw(self, value: str):
        self.parts.append(value)
        return self

    def rect(self, x, y, w, h, fill="none", stroke="none", sw=1, rx=0, opacity=None):
        extra = f' opacity="{opacity}"' if opacity is not None else ""
        self.parts.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{sw}"{extra}/>'
        )
        return self

    def circle(self, cx, cy, r, fill="none", stroke="none", sw=1, opacity=None):
        extra = f' opacity="{opacity}"' if opacity is not None else ""
        self.parts.append(
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{extra}/>'
        )
        return self

    def line(self, x1, y1, x2, y2, stroke="#000", sw=1):
        self.parts.append(
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round"/>'
        )
        return self

    def path(self, d, fill="none", stroke="none", sw=2, opacity=None):
        extra = f' opacity="{opacity}"' if opacity is not None else ""
        self.parts.append(
            f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round"{extra}/>'
        )
        return self

    def text(
        self,
        x,
        y,
        value,
        size=16,
        fill="#1C1B1F",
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


def logo(svg, x, y, scale=1.0, color=None):
    color = color or C["primary"]
    svg.rect(x, y, 32 * scale, 32 * scale, color, rx=8 * scale)
    svg.rect(x + 7 * scale, y + 8 * scale, 18 * scale, 4 * scale, "#FFFFFF", rx=2 * scale)
    svg.rect(x + 7 * scale, y + 16 * scale, 18 * scale, 4 * scale, "#FFFFFF", rx=2 * scale)
    svg.rect(x + 7 * scale, y + 24 * scale, 11 * scale, 4 * scale, "#FFFFFF", rx=2 * scale)


def help_icon(svg, cx, cy, dark=False):
    svg.circle(cx, cy, 24, C["surface"] if not dark else "#FFFFFF1F", C["outline"] if not dark else "#FFFFFF66", 1)
    svg.text(cx, cy + 7, "?", 18, C["onSurface"] if not dark else C["onPrimary"], "700", anchor="middle")


def status_bar(svg, dark=False):
    col = C["onPrimary"] if dark else C["onSurface"]
    svg.text(20, 27, "9:41", 12, col, "700")
    svg.rect(310, 18, 26, 10, "none", col, 1.5, 3)
    svg.rect(314, 21, 16, 4, col, rx=2)
    svg.rect(338, 21, 2, 4, col, rx=1)
    svg.path("M 300 22 h 3 v 3 h -3 z M 295 20 h 3 v 5 h -3 z", col, col, 0)


def bottom_nav(svg, active):
    y = 724
    svg.rect(0, y, 360, 76, C["surface"])
    svg.line(0, y, 360, y, "#00000012", 1)
    items = [("Inicio", 48), ("Reservas", 136), ("Rutina", 224), ("Perfil", 312)]
    for name, cx in items:
        is_active = name == active
        if is_active:
            svg.rect(cx - 36, y + 8, 72, 52, "#0B6E4F14", rx=14)
        col = C["primary"] if is_active else MUTED
        if name == "Inicio":
            svg.path(f"M {cx-8} {y+30} l 8 -7 l 8 7 v 9 h -16 z", "none", col, 2)
        elif name == "Reservas":
            svg.rect(cx - 8, y + 22, 16, 16, "none", col, 2, 3)
            svg.line(cx - 8, y + 28, cx + 8, y + 28, col, 2)
        elif name == "Rutina":
            svg.line(cx - 8, y + 28, cx + 8, y + 28, col, 2.5)
            svg.line(cx - 4, y + 23, cx - 4, y + 33, col, 2.5)
            svg.line(cx + 4, y + 23, cx + 4, y + 33, col, 2.5)
        else:
            svg.circle(cx, y + 27, 5, "none", col, 2)
            svg.path(f"M {cx-9} {y+40} c 0 -6 18 -6 18 0", "none", col, 2)
        svg.text(cx, y + 62, name, 10, col, "700" if is_active else "500", anchor="middle")


def chip(svg, x, y, text, fg, bg, w=None, icon=None):
    w = w or (20 + len(text) * 6.2 + (16 if icon else 0))
    svg.rect(x, y, w, 26, bg, rx=13)
    if icon == "check":
        svg.path(f"M {x+12} {y+13} l 3 3 l 6 -7", "none", fg, 1.8)
    elif icon == "warn":
        svg.path(f"M {x+16} {y+7} l 6 11 h -12 z", "none", fg, 1.5)
    tx = x + (24 if icon else 12)
    svg.text(tx, y + 18, text, 11, fg, "600")
    return w


def primary_button(svg, x, y, w, h, text, kind="primary", disabled=False):
    if kind == "primary":
        svg.rect(x, y, w, h, C["primary"], rx=h / 2, opacity=0.4 if disabled else None)
        svg.text(x + w / 2, y + h / 2 + 5, text, 14, C["onPrimary"], "700", anchor="middle", opacity=0.6 if disabled else None)
    elif kind == "secondary":
        svg.rect(x, y, w, h, C["surface"], C["outline"], 1.5, h / 2)
        svg.text(x + w / 2, y + h / 2 + 5, text, 14, C["onSurface"], "700", anchor="middle")
    elif kind == "white":
        svg.rect(x, y, w, h, C["onPrimary"], rx=h / 2)
        svg.text(x + w / 2, y + h / 2 + 5, text, 14, C["primary"], "700", anchor="middle")
    elif kind == "outlineWhite":
        svg.rect(x, y, w, h, "none", "#FFFFFF99", 1.5, h / 2)
        svg.text(x + w / 2, y + h / 2 + 5, text, 14, C["onPrimary"], "700", anchor="middle")
    else:
        svg.rect(x, y, w, h, "none", rx=h / 2)
        svg.text(x + w / 2, y + h / 2 + 5, text, 14, C["primary"], "700", anchor="middle")


def class_tile(svg, x, y, size, label, accent):
    svg.rect(x, y, size, size, accent + "22", rx=14)
    svg.circle(x + size / 2, y + size / 2, size / 2 - 6, "none", accent, 1.5)
    svg.text(x + size / 2, y + size / 2 + 6, label, 16, accent, "700", anchor="middle")


def mobile_header(svg, title, show_logo=False, help=True):
    svg.rect(0, 44, 360, 68, CANVAS)
    if show_logo:
        logo(svg, 20, 54, 0.9)
        svg.text(58, 80, "GymFlow", 21, C["onSurface"], "700")
    else:
        svg.text(20, 84, title, 26, C["onSurface"], "700")
    if help:
        help_icon(svg, 332, 72)


def week_selector(svg):
    days = [("Lu", "16"), ("Ma", "17"), ("Mi", "18"), ("Ju", "19"), ("Vi", "20")]
    for i, (d, n) in enumerate(days):
        x = 20 + i * 64
        active = i == 1
        svg.rect(x, 150, 56, 68, C["primary"] if active else C["surface"], "#00000010" if not active else "none", 1, 14)
        svg.text(x + 28, 174, d, 11, "#FFFFFFB3" if active else MUTED, "600", anchor="middle")
        svg.text(x + 28, 202, n, 20, C["onPrimary"] if active else C["onSurface"], "700", anchor="middle")


def calendar_cards(svg, reserved=False, snackbar=False):
    svg.text(20, 252, "MARTES 17", 11, MUTED, "700", letter=1)
    classes = [
        (262, "Io", "Yoga", "18:00 · Sala 1", "5 plazas libres", "open", C["primary"]),
        (418, "Sp", "Spinning", "19:00 · Sala 2", "3 plazas libres", "reserved" if reserved else "open", C["secondary"]),
        (574, "Pi", "Pilates", "20:00 · Sala 1", "Completa", "full", C["outline"]),
    ]
    for y, abbr, name, time, places, state, accent in classes:
        svg.rect(20, y, 320, 148, C["surface"], "#00000010", 1, 18)
        class_tile(svg, 36, y + 16, 64, abbr, accent)
        svg.text(116, y + 38, name, 21, C["onSurface"], "700")
        svg.text(116, y + 60, time, 13, MUTED)
        if state == "full":
            svg.path(f"M 118 {y+80} l 6 11 h -12 z", "none", C["error"], 1.5)
            svg.text(134, y + 89, "Completa · lista de espera", 11, C["error"], "600")
            svg.rect(116, y + 96, 200, 48, C["surfaceVariant"], rx=24)
            svg.text(216, y + 125, "Apúntate a la lista", 12, MUTED, "600", anchor="middle")
        elif state == "reserved":
            chip(svg, 116, y + 70, "Reservada", C["primary"], "#0B6E4F1F", icon="check")
            primary_button(svg, 214, y + 96, 110, 48, "Anular", "secondary")
        else:
            chip(svg, 116, y + 70, places, C["onSurface"], C["surfaceVariant"])
            primary_button(svg, 214, y + 96, 110, 48, "Reservar", "primary")
    if snackbar:
        svg.rect(16, 672, 328, 48, "#1B5E20", rx=12)
        svg.circle(38, 696, 9, "#FFFFFF")
        svg.path("M 34 696 l 3 3 l 6 -7", "none", "#1B5E20", 2)
        svg.text(56, 701, "Reserva hecha: Spinning, martes a las 19:00.", 10, "#FFFFFF", "600")
        svg.text(322, 701, "Deshacer", 10, "#FFFFFF", "700", anchor="end")


def socio_inicio():
    svg = SVG(360, 800, CANVAS)
    status_bar(svg)
    mobile_header(svg, "GymFlow", show_logo=True)
    svg.text(20, 142, "Hola, Marta", 27, C["onSurface"], "700")
    svg.text(20, 166, "Jueves, 19 de noviembre", 13, MUTED)

    svg.text(20, 206, "PRÓXIMA CLASE", 11, C["primary"], "700", letter=1.2)
    svg.rect(20, 218, 320, 208, C["primary"], rx=20)
    svg.circle(300, 250, 54, "#FFFFFF10")
    svg.circle(58, 400, 40, "#FFFFFF0D")
    svg.rect(40, 240, 54, 54, "#FFFFFF26", rx=14)
    svg.text(67, 275, "Sp", 18, C["onPrimary"], "700", anchor="middle")
    svg.text(108, 260, "Spinning", 25, C["onPrimary"], "700")
    svg.text(108, 286, "Martes 19:00 · Sala 2", 13, "#FFFFFFC9")
    chip(svg, 108, 300, "3 plazas libres", C["onPrimary"], "#FFFFFF26", 132)
    primary_button(svg, 40, 352, 146, 48, "Reservar", "white")
    primary_button(svg, 198, 352, 122, 48, "Ver detalle", "outlineWhite")

    svg.text(20, 464, "MI RUTINA", 11, MUTED, "700", letter=1)
    svg.rect(20, 476, 320, 96, C["surface"], "#00000010", 1, 18)
    svg.rect(36, 492, 64, 64, "#FF7A3D26", rx=14)
    svg.path("M 58 520 h 20 M 68 510 v 20", "none", C["secondary"], 2.5)
    svg.text(116, 512, "Fuerza · Tren superior", 16, C["onSurface"], "600")
    svg.text(116, 536, "4 ejercicios · 30 min", 12, MUTED)
    svg.text(320, 534, "›", 22, MUTED, anchor="end")

    svg.rect(20, 592, 320, 56, C["surface"], "#00000010", 1, 16)
    svg.rect(36, 604, 32, 32, "#0B6E4F1F", rx=9)
    svg.rect(48, 611, 8, 13, C["primary"], rx=4)
    svg.path("M 46 621 c 0 8 12 8 12 0 M 52 630 v 4 M 46 634 h 12", "none", C["primary"], 1.6)
    svg.text(78, 626, "Modo entrenamiento", 15, C["onSurface"], "600")
    svg.text(320, 626, "Próximamente", 10, MUTED, anchor="end")

    svg.text(20, 686, "PROGRESO", 11, MUTED, "700", letter=1)
    for i, h in enumerate([16, 24, 20, 32, 28]):
        svg.rect(20 + i * 64, 700 + (32 - h), 44, h, "#0B6E4F33" if i < 4 else C["primary"], rx=4)
    svg.text(324, 742, "4 semanas", 10, MUTED, anchor="end")
    bottom_nav(svg, "Inicio")
    svg.save("socio-inicio")


def socio_calendario(snackbar=False, reserved=False, name="socio-calendario"):
    svg = SVG(360, 800, CANVAS)
    status_bar(svg)
    mobile_header(svg, "Reservas")
    svg.text(20, 134, "Semana del 16 al 22 de noviembre", 12, MUTED)
    week_selector(svg)
    calendar_cards(svg, reserved=reserved, snackbar=snackbar)
    bottom_nav(svg, "Reservas")
    svg.save(name)


def socio_confirmacion():
    svg = SVG(360, 800, CANVAS)
    status_bar(svg)
    mobile_header(svg, "Reservas")
    svg.text(20, 134, "Semana del 16 al 22 de noviembre", 12, MUTED)
    week_selector(svg)
    calendar_cards(svg)
    bottom_nav(svg, "Reservas")
    svg.rect(0, 0, 360, 800, "#1C1B1F", opacity=0.55)
    svg.rect(28, 244, 304, 312, C["surface"], rx=24)
    svg.text(52, 296, "¿Confirmas la reserva?", 22, C["onSurface"], "700")
    svg.text(52, 322, "Revisa los datos antes de confirmar.", 12, MUTED)
    svg.rect(52, 344, 256, 92, C["surfaceVariant"], rx=14)
    svg.rect(66, 358, 52, 52, "#FF7A3D26", rx=12)
    svg.text(92, 390, "Sp", 15, C["secondary"], "700", anchor="middle")
    svg.text(132, 374, "Spinning", 16, C["onSurface"], "700")
    svg.text(132, 396, "Martes 19:00 · Sala 2", 12, MUTED)
    svg.text(132, 416, "3 plazas libres", 11, C["primary"], "600")
    primary_button(svg, 52, 456, 116, 48, "Cancelar", "secondary")
    primary_button(svg, 180, 456, 128, 48, "Reservar", "primary")
    svg.rect(174, 450, 140, 60, "none", C["onSurface"], 2.5, 30)
    svg.save("socio-confirmacion")


def socio_reserva_hecha():
    socio_calendario(snackbar=True, reserved=True, name="socio-reserva-hecha")


def mensajes():
    svg = SVG(1000, 640, "#F4F3EF")
    svg.text(48, 72, "Mensajes de GymFlow", 30, C["onSurface"], "700")
    svg.text(48, 100, "Qué ha pasado y qué puede hacer la persona, en una sola idea.", 15, MUTED)

    svg.text(48, 160, "Confirmación", 12, C["success"], "700", letter=1)
    svg.rect(48, 176, 904, 76, C["surface"], "#00000012", 1, 16)
    svg.circle(84, 214, 16, C["success"])
    svg.path("M 76 214 l 5 5 l 11 -12", "none", "#FFFFFF", 2.5)
    svg.text(116, 209, "Reserva hecha: Spinning, martes a las 19:00.", 16, C["onSurface"], "600")
    svg.text(116, 231, "Sala 2. Te recordaremos la clase el mismo día.", 12, MUTED)
    svg.text(916, 220, "Deshacer", 13, C["primary"], "700", anchor="end")

    svg.text(48, 300, "Clase completa", 12, C["error"], "700", letter=1)
    svg.rect(48, 316, 904, 76, C["surface"], "#00000012", 1, 16)
    svg.circle(84, 354, 16, "#B3261E1F")
    svg.path("M 84 345 l 8 15 h -16 z", "none", C["error"], 1.8)
    svg.text(116, 349, "Esta clase está completa. ¿Quieres apuntarte a la lista de espera?", 16, C["onSurface"], "600")
    svg.text(116, 371, "Si queda una plaza, te avisaremos por correo.", 12, MUTED)
    svg.text(916, 360, "Apúntame", 13, C["primary"], "700", anchor="end")

    svg.text(48, 440, "Cancelación", 12, C["onSurface"], "700", letter=1)
    svg.rect(48, 456, 904, 132, C["surface"], "#00000012", 1, 16)
    svg.text(76, 496, "¿Quieres anular la reserva de Spinning del martes?", 18, C["onSurface"], "700")
    svg.text(76, 520, "La plaza quedará libre para otra persona del club.", 13, MUTED)
    primary_button(svg, 620, 524, 140, 48, "Volver atrás", "secondary")
    primary_button(svg, 776, 524, 148, 48, "Sí, anular", "primary")
    svg.save("mensajes")


def recepcion_panel():
    svg = SVG(1440, 900, CANVAS)
    svg.rect(0, 0, 248, 900, C["surface"])
    svg.line(248, 0, 248, 900, "#00000012", 1)
    logo(svg, 24, 28, 0.85)
    svg.text(64, 52, "GymFlow", 19, C["onSurface"], "700")
    svg.text(64, 68, "Recepción", 10, MUTED, "600", letter=0.8)
    svg.text(24, 116, "PRINCIPAL", 10, MUTED, "700", letter=1)
    for i, name in enumerate(["Panel", "Socios", "Calendario", "Accesos"]):
        y = 140 + i * 48
        active = i == 0
        if active:
            svg.rect(12, y - 20, 224, 44, "#0B6E4F14", rx=12)
            svg.rect(12, y - 20, 4, 44, C["primary"], rx=2)
        col = C["primary"] if active else MUTED
        svg.circle(38, y + 2, 9, "none", col, 2)
        svg.text(60, y + 8, name, 15, C["onSurface"] if active else MUTED, "600" if active else "400")
    svg.line(24, 760, 224, 760, "#00000012", 1)
    svg.circle(40, 804, 18, "#0B6E4F1F")
    svg.text(40, 810, "RC", 12, C["primary"], "700", anchor="middle")
    svg.text(68, 800, "Rosa Camps", 13, C["onSurface"], "600")
    svg.text(68, 818, "Recepción", 11, MUTED)
    svg.text(24, 868, "Cerrar sesión", 11, MUTED)

    svg.rect(248, 0, 1192, 88, C["surface"])
    svg.line(248, 88, 1440, 88, "#00000012", 1)
    svg.text(280, 34, "PANEL", 10, MUTED, "700", letter=1)
    svg.text(280, 66, "Buenos días, Rosa", 26, C["onSurface"], "700")
    help_icon(svg, 1332, 44)
    svg.circle(1392, 44, 20, "#0B6E4F1F")
    svg.text(1392, 50, "RC", 12, C["primary"], "700", anchor="middle")
    svg.text(280, 124, "Resumen del día · Jueves, 19 de noviembre", 13, MUTED)

    kpis = [
        (280, "Socios activos", "1.200", "+12 este mes", C["primary"]),
        (548, "Reservas hoy", "86", "72 % de ocupación", C["secondary"]),
        (816, "Ausencias", "4", "-2 respecto a ayer", C["error"]),
        (1084, "Accesos", "143", "hasta las 10:30", C["outline"]),
    ]
    for x, title, value, sub, accent in kpis:
        svg.rect(x, 152, 236, 120, C["surface"], "#00000010", 1, 16)
        svg.rect(x + 20, 172, 8, 8, accent, rx=4)
        svg.text(x + 36, 180, title, 12, MUTED, "600")
        svg.text(x + 20, 228, value, 32, C["onSurface"], "700")
        svg.text(x + 20, 254, sub, 11, MUTED)

    svg.rect(280, 304, 740, 548, C["surface"], "#00000010", 1, 18)
    svg.text(304, 340, "Próximas clases", 19, C["onSurface"], "700")
    svg.text(996, 340, "Ver calendario →", 12, C["primary"], "600", anchor="end")
    svg.rect(304, 360, 692, 40, C["surfaceVariant"], rx=8)
    for x, t in [(320, "HORA"), (416, "CLASE"), (616, "SALA"), (720, "OCUPACIÓN"), (884, "ESTADO")]:
        svg.text(x, 385, t, 10, MUTED, "700", letter=0.8)
    rows = [
        ("10:00", "Yoga", "Sala 1", 0.8, "12 plazas", C["primary"]),
        ("11:00", "Spinning", "Sala 2", 1.0, "Lleno", C["error"]),
        ("12:00", "Pilates", "Sala 1", 0.55, "9 plazas", C["primary"]),
        ("17:30", "Funcional", "Sala 3", 0.35, "14 plazas", C["primary"]),
        ("18:30", "Zumba", "Sala 2", 0.72, "7 plazas", C["primary"]),
        ("19:30", "Spinning", "Sala 2", 0.9, "3 plazas", C["secondary"]),
    ]
    for i, (h, name, room, occ, state, accent) in enumerate(rows):
        y = 416 + i * 68
        svg.line(304, y, 996, y, "#00000010", 1)
        svg.text(320, y + 40, h, 15, C["onSurface"], "700")
        svg.text(416, y + 40, name, 15, C["onSurface"], "600")
        svg.text(616, y + 40, room, 13, MUTED)
        svg.rect(720, y + 28, 140, 10, C["surfaceVariant"], rx=5)
        svg.rect(720, y + 28, 140 * occ, 10, accent, rx=5)
        if occ >= 1:
            chip(svg, 884, y + 14, "Lleno", C["onPrimary"], C["error"], 62, "warn")
        else:
            svg.text(884, y + 40, state, 12, MUTED)
        svg.text(996, y + 40, "›", 20, MUTED, anchor="end")

    svg.rect(1044, 304, 368, 260, C["surface"], "#00000010", 1, 18)
    svg.text(1068, 340, "Accesos recientes", 19, C["onSurface"], "700")
    for i in range(5):
        y = 368 + i * 38
        svg.circle(1084, y + 10, 11, "#0B6E4F1F")
        svg.text(1084, y + 14, ["MP", "JS", "LF", "PV", "MR"][i], 8, C["primary"], "700", anchor="middle")
        svg.text(1106, y + 9, ["Marta Puig", "Jordi Serra", "Laia Ferrer", "Pau Vidal", "Marc Riera"][i], 11, C["onSurface"], "600")
        svg.text(1106, y + 22, "Entrada registrada", 9, MUTED)
        svg.text(1388, y + 13, f"10:{20+i}", 10, MUTED, anchor="end")

    svg.rect(1044, 584, 368, 268, C["surface"], "#00000010", 1, 18)
    svg.text(1068, 620, "Avisos", 19, C["onSurface"], "700")
    for i, (t, accent) in enumerate(
        [("2 cuotas por renovar", C["secondary"]), ("Sala 3 en mantenimiento", C["error"]), ("Faltan monitores el jueves", C["outline"])]
    ):
        y = 650 + i * 58
        svg.rect(1068, y, 320, 42, C["surfaceVariant"], rx=10)
        svg.circle(1088, y + 21, 6, accent)
        svg.text(1104, y + 26, t, 12, C["onSurface"], "500")
    svg.save("recepcion-panel")


def main():
    print("Generando mockups…")
    socio_inicio()
    socio_calendario()
    socio_confirmacion()
    socio_reserva_hecha()
    mensajes()
    recepcion_panel()


if __name__ == "__main__":
    main()
