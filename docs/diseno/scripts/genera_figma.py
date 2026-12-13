#!/usr/bin/env python3
"""
Genera docs/diseno/gymflow.fig a partir de los SVG de wireframes, guía de estilo y mockups.

El archivo .fig es el formato de Figma. Se construye con OpenPencil, un editor
open-source compatible, y después se puede importar a Figma con File > Import.

Requisitos:
  - Node.js 22 o superior y npx en el PATH.
  - Conexión a internet la primera vez (npx descarga @open-pencil/cli@0.18.0).

Uso:
  python3 docs/diseno/scripts/genera_figma.py
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve()
DOCS = SCRIPT.parents[1]
ROOT = SCRIPT.parents[3]
OUT = DOCS / "gymflow.fig"
PREVIEW_DIR = DOCS / "figma"
CLI = ["npx", "-y", "@open-pencil/cli@0.18.0"]

ASSETS = {
    "guia": DOCS / "wireframes" / "guia-estilo.svg",
    "logo": DOCS / "logo-gymflow.svg",
    "wf_socio_inicio": DOCS / "wireframes" / "socio-inicio.svg",
    "wf_socio_calendario": DOCS / "wireframes" / "socio-calendario.svg",
    "wf_recepcion_inicio": DOCS / "wireframes" / "recepcion-inicio-sesion.svg",
    "wf_recepcion_panel": DOCS / "wireframes" / "recepcion-panel.svg",
    "wf_recepcion_lista": DOCS / "wireframes" / "recepcion-lista-socios.svg",
    "wf_recepcion_ficha": DOCS / "wireframes" / "recepcion-ficha-socio.svg",
    "mk_socio_inicio": DOCS / "mockups" / "socio-inicio.svg",
    "mk_socio_calendario": DOCS / "mockups" / "socio-calendario.svg",
    "mk_socio_confirma": DOCS / "mockups" / "socio-confirmacion.svg",
    "mk_socio_hecha": DOCS / "mockups" / "socio-reserva-hecha.svg",
    "mk_mensajes": DOCS / "mockups" / "mensajes.svg",
    "mk_recepcion_panel": DOCS / "mockups" / "recepcion-panel.svg",
}

PREVIEWS = [
    ("00 · Portada", "00-portada.png"),
    ("01 · Wireframes", "01-wireframes.png"),
    ("02 · Guía de estilo", "02-guia-estilo.png"),
    ("03 · Mockups", "03-mockups.png"),
    ("04 · Flujo de reserva", "04-flujo-reserva.png"),
]


def run(args: list[str], *, stdin: str | None = None, check: bool = True) -> subprocess.CompletedProcess:
    result = subprocess.run(
        args,
        input=stdin,
        text=True,
        capture_output=True,
        check=False,
    )
    if check and result.returncode != 0:
        sys.stderr.write(result.stdout)
        sys.stderr.write(result.stderr)
        raise SystemExit(f"Ha fallado: {' '.join(args)}")
    return result


def build_script(tokens: dict, assets: dict[str, str]) -> str:
    return """
(async () => {
  const TOKENS = __TOKENS__;
  const ASSETS = __ASSETS__;

  const hexToRgb = (hex) => {
    const h = String(hex).replace('#', '');
    return {
      r: parseInt(h.slice(0, 2), 16) / 255,
      g: parseInt(h.slice(2, 4), 16) / 255,
      b: parseInt(h.slice(4, 6), 16) / 255,
    };
  };
  const rgba = (hex, alpha) => Object.assign(hexToRgb(hex), { a: alpha === undefined ? 1 : alpha });
  const solid = (hex, opacity) => {
    const paint = { type: 'SOLID', color: hexToRgb(hex) };
    if (opacity !== undefined) paint.opacity = opacity;
    return paint;
  };

  await Promise.all(['Regular', 'Medium', 'SemiBold', 'Bold'].map((style) =>
    figma.loadFontAsync({ family: 'Inter', style }),
  ));

  figma.root.name = 'GymFlow · Diseño y prototipo';

  // ---------------------------------------------------------------- variables
  const collection = figma.variables.createVariableCollection('Tema');
  const lightMode = collection.modes[0].modeId;
  collection.renameMode(lightMode, 'Light');
  const darkMode = collection.addMode('Dark');

  const colorVars = {};
  Object.keys(TOKENS.color).forEach((name) => {
    const variable = figma.variables.createVariable(name, collection, 'COLOR');
    variable.setValueForMode(lightMode, rgba(TOKENS.color[name]));
    variable.setValueForMode(darkMode, rgba(TOKENS.colorDark[name]));
    colorVars[name] = variable;
  });

  const floatVars = {};
  const addFloat = (name, value) => {
    const variable = figma.variables.createVariable(name, collection, 'FLOAT');
    variable.setValueForMode(lightMode, value);
    variable.setValueForMode(darkMode, value);
    floatVars[name] = variable;
  };
  Object.keys(TOKENS.space).forEach((name) => addFloat('space/' + name, TOKENS.space[name]));
  Object.keys(TOKENS.radius).forEach((name) => addFloat('radius/' + name, TOKENS.radius[name]));
  addFloat('target/min', TOKENS.target.min);
  addFloat('target/recommended', TOKENS.target.recommended);

  const boundSolid = (name) => figma.variables.setBoundVariableForPaint(
    { type: 'SOLID', color: { r: 0, g: 0, b: 0 } },
    'color',
    colorVars[name],
  );

  // -------------------------------------------------------------- text styles
  const textStyles = {};
  [
    ['Display', 36, 'Bold', 120],
    ['Headline', 28, 'SemiBold', 120],
    ['Title', 22, 'SemiBold', 130],
    ['Body', 16, 'Regular', 150],
    ['Label', 12, 'SemiBold', 150],
    ['Page', 48, 'Bold', 110],
  ].forEach(([name, size, weight, lineHeight]) => {
    const style = figma.createTextStyle();
    style.name = 'Tipos/' + name;
    style.fontName = { family: 'Inter', style: weight };
    style.fontSize = size;
    style.lineHeight = { unit: 'PERCENT', value: lineHeight };
    textStyles[name] = style;
  });

  // ------------------------------------------------------------------- helpers
  const pages = {};
  const newPage = (name) => {
    const result = figma.createPage();
    result.name = name;
    pages[name] = result;
    return result;
  };

  const addText = (parent, chars, x, y, options) => {
    const o = options || {};
    const node = figma.createText();
    node.fontName = { family: 'Inter', style: o.weight || 'Regular' };
    node.characters = chars;
    node.fontSize = o.size || 16;
    node.fills = [solid(o.color || TOKENS.color.onSurface)];
    if (o.lineHeight) node.lineHeight = { unit: 'PERCENT', value: o.lineHeight };
    if (o.letterSpacing !== undefined) node.letterSpacing = { unit: 'PIXELS', value: o.letterSpacing };
    if (o.styleName && textStyles[o.styleName]) node.textStyleId = textStyles[o.styleName].id;
    parent.appendChild(node);
    node.x = x;
    node.y = y;
    return node;
  };

  const pageHeader = (page, title, subtitle) => {
    addText(page, title, 100, 72, { size: 48, weight: 'Bold' });
    addText(page, subtitle, 100, 142, { size: 18, weight: 'Regular', color: TOKENS.color.onSurfaceVariant });
  };

  const groupLabel = (page, label, x, y) => {
    addText(page, label, x, y, { size: 24, weight: 'Bold', color: TOKENS.color.primary });
  };

  const addCard = (page, asset, title, caption, x, y) => {
    const screen = figma.createNodeFromSvg(ASSETS[asset]);
    const width = screen.width;
    const height = screen.height;
    const pad = 24;
    const header = 88;

    const card = figma.createFrame();
    card.name = title;
    card.resize(width + pad * 2, height + header + pad);
    card.x = x;
    card.y = y;
    card.fills = [solid(TOKENS.color.surface)];
    card.cornerRadius = 16;
    card.strokes = [{ type: 'SOLID', color: hexToRgb(TOKENS.color.surfaceVariant) }];
    card.strokeWeight = 1;
    card.effects = [{
      type: 'DROP_SHADOW',
      color: { r: 0, g: 0, b: 0, a: 0.08 },
      offset: { x: 0, y: 8 },
      radius: 24,
      spread: 0,
      visible: true,
      blendMode: 'NORMAL',
    }];
    page.appendChild(card);

    addText(card, title, pad, 18, { size: 22, weight: 'SemiBold' });
    addText(card, caption, pad, 50, { size: 13, weight: 'Regular', color: TOKENS.color.onSurfaceVariant });

    card.appendChild(screen);
    screen.name = title + ' · pantalla';
    screen.x = pad;
    screen.y = header;
    return card;
  };

  const addPanel = (page, title, x, y, width, height, dark) => {
    const surface = dark ? TOKENS.colorDark.surface : TOKENS.color.surface;
    const onSurface = dark ? TOKENS.colorDark.onSurface : TOKENS.color.onSurface;
    const outline = dark ? TOKENS.colorDark.surfaceVariant : TOKENS.color.surfaceVariant;

    const panel = figma.createFrame();
    panel.name = title;
    panel.resize(width, height);
    panel.x = x;
    panel.y = y;
    panel.fills = [solid(surface)];
    panel.cornerRadius = 16;
    panel.strokes = [{ type: 'SOLID', color: hexToRgb(outline) }];
    panel.strokeWeight = 1;
    if (dark) panel.setExplicitVariableModeForCollection(collection, darkMode);
    page.appendChild(panel);
    addText(panel, title, 24, 20, { size: 18, weight: 'SemiBold', color: onSurface });
    return panel;
  };

  // -------------------------------------------------------------------- portada
  // La página que crea OpenPencil al importar el HTML vacío se reutiliza como portada.
  const cover = figma.root.children[0] || figma.createPage();
  cover.name = '00 · Portada';
  pages[cover.name] = cover;
  const coverBg = figma.createFrame();
  coverBg.name = 'Portada';
  coverBg.resize(1440, 900);
  coverBg.x = 0;
  coverBg.y = 0;
  coverBg.fills = [solid(TOKENS.color.surface)];
  coverBg.clipsContent = true;
  cover.appendChild(coverBg);

  const bar = figma.createRectangle();
  bar.name = 'Barra principal';
  bar.resize(16, 900);
  bar.x = 0;
  bar.y = 0;
  bar.fills = [boundSolid('primary')];
  coverBg.appendChild(bar);

  const logo = figma.createNodeFromSvg(ASSETS.logo);
  logo.name = 'Logotipo GymFlow';
  coverBg.appendChild(logo);
  logo.x = 96;
  logo.y = 80;
  logo.rescale(2);

  addText(coverBg, 'DISEÑO DE PRODUCTO', 96, 330, {
    size: 18, weight: 'SemiBold', color: TOKENS.color.primary, letterSpacing: 3,
  });
  addText(coverBg, 'GymFlow', 96, 370, { size: 96, weight: 'Bold' });
  addText(coverBg, 'Wireframes, guía de estilo, mockups y prototipo', 96, 500, {
    size: 28, weight: 'Regular', color: TOKENS.color.onSurfaceVariant,
  });
  addText(coverBg, 'Club Deportivo Turó · Semanas 10–12 · 2026', 96, 552, {
    size: 18, weight: 'Medium', color: TOKENS.color.onSurfaceVariant,
  });

  const indexItems = [
    '01 · Wireframes',
    '02 · Guía de estilo',
    '03 · Mockups',
    '04 · Flujo de reserva',
  ];
  addText(coverBg, 'PÁGINAS', 990, 330, {
    size: 12, weight: 'SemiBold', color: TOKENS.color.primary, letterSpacing: 2,
  });
  indexItems.forEach((item, i) => {
    addText(coverBg, item, 990, 370 + i * 46, {
      size: 20, weight: 'Medium', color: TOKENS.color.onSurfaceVariant,
    });
  });

  const paletteNames = ['primary', 'secondary', 'surfaceVariant', 'onSurface', 'error', 'success'];
  paletteNames.forEach((name, i) => {
    const swatch = figma.createRectangle();
    swatch.name = 'Token · ' + name;
    swatch.resize(120, 120);
    swatch.x = 96 + i * 136;
    swatch.y = 680;
    swatch.cornerRadius = 12;
    swatch.fills = [boundSolid(name)];
    coverBg.appendChild(swatch);
    addText(coverBg, name, 96 + i * 136, 812, {
      size: 12, weight: 'Regular', color: TOKENS.color.onSurfaceVariant,
    });
  });

  addText(coverBg, 'Archivo .fig generado desde docs/diseno/tokens.json · OpenPencil', 96, 858, {
    size: 12, weight: 'Regular', color: TOKENS.color.outline,
  });

  // ---------------------------------------------------------------- wireframes
  const wf = newPage('01 · Wireframes');
  pageHeader(wf, 'Wireframes', 'Baja fidelidad · 6 pantallas · Semana 10');
  groupLabel(wf, 'Socio', 100, 220);
  addCard(wf, 'wf_socio_inicio', 'Socio · Inicio', '360 × 800 · Resumen del día y próxima clase', 100, 280);
  addCard(wf, 'wf_socio_calendario', 'Socio · Calendario', '360 × 800 · Días, clases y plazas', 560, 280);

  groupLabel(wf, 'Recepción', 100, 1280);
  const desktopWireframes = [
    ['wf_recepcion_inicio', 'Recepción · Inicio de sesión', '1440 × 900 · Acceso del personal', 100, 1340],
    ['wf_recepcion_panel', 'Recepción · Panel', '1440 × 900 · Ocupación y avisos', 1640, 1340],
    ['wf_recepcion_lista', 'Recepción · Lista de socios', '1440 × 900 · Búsqueda y filtros', 100, 2400],
    ['wf_recepcion_ficha', 'Recepción · Ficha de socio', '1440 × 900 · Datos e historial', 1640, 2400],
  ];
  desktopWireframes.forEach(([asset, title, caption, x, y]) => {
    addCard(wf, asset, title, caption, x, y);
  });

  // -------------------------------------------------------------- guía de estilo
  const sg = newPage('02 · Guía de estilo');
  pageHeader(sg, 'Guía de estilo', 'Colores, tipografía, espaciado, radios y componentes · Semana 10');

  const poster = figma.createNodeFromSvg(ASSETS.guia);
  poster.name = 'Póster de la guía de estilo';
  sg.appendChild(poster);
  poster.x = 100;
  poster.y = 240;

  const lightPalette = addPanel(sg, 'Paleta · Light', 1400, 240, 380, 912, false);
  Object.keys(TOKENS.color).forEach((name, i) => {
    const y = 64 + i * 64;
    const swatch = figma.createRectangle();
    swatch.name = 'Muestra · ' + name;
    swatch.resize(48, 48);
    swatch.x = 24;
    swatch.y = y;
    swatch.cornerRadius = 8;
    swatch.fills = [boundSolid(name)];
    lightPalette.appendChild(swatch);
    addText(lightPalette, name, 84, y + 2, { size: 14, weight: 'SemiBold' });
    addText(lightPalette, TOKENS.color[name], 84, y + 24, {
      size: 12, weight: 'Regular', color: TOKENS.color.onSurfaceVariant,
    });
  });

  const darkPalette = addPanel(sg, 'Paleta · Dark', 1820, 240, 380, 912, true);
  Object.keys(TOKENS.color).forEach((name, i) => {
    const y = 64 + i * 64;
    const swatch = figma.createRectangle();
    swatch.name = 'Muestra · ' + name;
    swatch.resize(48, 48);
    swatch.x = 24;
    swatch.y = y;
    swatch.cornerRadius = 8;
    swatch.fills = [boundSolid(name)];
    darkPalette.appendChild(swatch);
    addText(darkPalette, name, 84, y + 2, {
      size: 14, weight: 'SemiBold', color: TOKENS.colorDark.onSurface,
    });
    addText(darkPalette, TOKENS.colorDark[name], 84, y + 24, {
      size: 12, weight: 'Regular', color: TOKENS.colorDark.onSurfaceVariant,
    });
  });

  const typography = addPanel(sg, 'Tipografía', 1400, 1208, 820, 450, false);
  const samples = [
    ['Display', 'GymFlow', '36 px · 1.2 · Bold', 36, 'Bold', 0],
    ['Headline', 'Reserva tu clase', '28 px · 1.2 · SemiBold', 28, 'SemiBold', 0],
    ['Title', 'Spinning · Martes 19:00', '22 px · 1.3 · SemiBold', 22, 'SemiBold', 0],
    ['Body', '3 plazas libres · Sala 2', '16 px · 1.5 · Regular', 16, 'Regular', 0],
    ['Label', 'PRÓXIMA CLASE', '12 px · 1.5 · SemiBold', 12, 'SemiBold', 1],
  ];
  samples.forEach(([name, sample, spec, size, weight, spacing], i) => {
    const y = 66 + i * 70;
    addText(typography, sample, 24, y, {
      size, weight, letterSpacing: spacing, color: TOKENS.color.onSurface,
    });
    addText(typography, name + ' · ' + spec, 500, y + 6, {
      size: 13, weight: 'Regular', color: TOKENS.color.onSurfaceVariant,
    });
  });

  const spacing = addPanel(sg, 'Espaciado', 1400, 1700, 400, 380, false);
  addText(spacing, 'Base 8 px · 4 px por unidad de Tailwind', 24, 50, {
    size: 12, weight: 'Regular', color: TOKENS.color.onSurfaceVariant,
  });
  Object.keys(TOKENS.space).forEach((name, i) => {
    const value = TOKENS.space[name];
    const y = 86 + i * 46;
    addText(spacing, 'space/' + name, 24, y, { size: 12, weight: 'SemiBold' });
    addText(spacing, value + ' px', 120, y, { size: 12, weight: 'Regular', color: TOKENS.color.onSurfaceVariant });
    const bar = figma.createRectangle();
    bar.name = 'Espacio · ' + name;
    bar.resize(value * 5, 12);
    bar.x = 190;
    bar.y = y - 2;
    bar.cornerRadius = 6;
    bar.fills = [solid(TOKENS.color.primary)];
    spacing.appendChild(bar);
  });

  const radii = addPanel(sg, 'Radios y áreas táctiles', 1820, 1700, 400, 380, false);
  addText(radii, 'Radios', 24, 50, { size: 14, weight: 'SemiBold' });
  [['s', 8], ['m', 12], ['l', 16], ['full', 999]].forEach(([name, radius], i) => {
    const x = 24 + i * 88;
    const box = figma.createRectangle();
    box.name = 'Radio · ' + name;
    box.resize(64, 64);
    box.x = x;
    box.y = 78;
    box.cornerRadius = radius;
    box.fills = [solid(TOKENS.color.surfaceVariant)];
    box.strokes = [{ type: 'SOLID', color: hexToRgb(TOKENS.color.outline) }];
    box.strokeWeight = 1;
    radii.appendChild(box);
    addText(radii, name + ' · ' + radius + (radius === 999 ? '' : ' px'), x, 150, {
      size: 11, weight: 'Regular', color: TOKENS.color.onSurfaceVariant,
    });
  });

  addText(radii, 'Áreas táctiles', 24, 214, { size: 14, weight: 'SemiBold' });
  [['min', 24], ['recommended', 48]].forEach(([name, size], i) => {
    const x = 24 + i * 120;
    const box = figma.createRectangle();
    box.name = 'Área · ' + name;
    box.resize(size, size);
    box.x = x;
    box.y = 246;
    box.cornerRadius = 8;
    box.fills = [solid(TOKENS.color.primary)];
    radii.appendChild(box);
    addText(radii, 'target/' + name, x, 246 + 56, {
      size: 11, weight: 'Regular', color: TOKENS.color.onSurfaceVariant,
    });
  });

  const buttons = addPanel(sg, 'Botones', 1400, 2120, 820, 310, false);
  [
    ['primary', 'Reservar', TOKENS.color.primary, TOKENS.color.onPrimary, 1],
    ['secondary', 'Ver calendario', TOKENS.color.secondary, TOKENS.color.onSecondary, 1],
    ['disabled', 'Clase completa', TOKENS.color.primary, TOKENS.color.onPrimary, 0.4],
  ].forEach(([variant, label, background, foreground, opacity], i) => {
    const y = 70 + i * 72;
    const button = figma.createFrame();
    button.name = 'Botón · ' + variant;
    button.resize(260, 48);
    button.x = 24;
    button.y = y;
    button.cornerRadius = 24;
    button.fills = [solid(background)];
    button.opacity = opacity;
    buttons.appendChild(button);

    const text = addText(button, label, 0, 0, {
      size: 16, weight: 'SemiBold', color: foreground,
    });
    text.x = (button.width - text.width) / 2;
    text.y = (button.height - text.height) / 2;

    addText(buttons, 'variant="' + variant + '"', 320, y + 10, {
      size: 13, weight: 'Regular', color: TOKENS.color.onSurfaceVariant,
    });
    addText(buttons, opacity < 1 ? 'opacity 40 % · disabled' : '48 px mínimo · focus 3 px', 320, y + 30, {
      size: 11, weight: 'Regular', color: TOKENS.color.onSurfaceVariant,
    });
  });

  // ------------------------------------------------------------------- mockups
  const mk = newPage('03 · Mockups');
  pageHeader(mk, 'Mockups', 'Alta fidelidad · Flujo «reservar una clase» · Semana 11');
  groupLabel(mk, 'Socio', 100, 220);
  const mobileMockups = [
    ['mk_socio_inicio', 'Socio · Inicio', '360 × 800 · Próxima clase y rutina', 100, 280],
    ['mk_socio_calendario', 'Socio · Calendario', '360 × 800 · Selección de día y clase', 560, 280],
    ['mk_socio_confirma', 'Socio · Confirmación', '360 × 800 · Diálogo modal', 1020, 280],
    ['mk_socio_hecha', 'Socio · Reserva hecha', '360 × 800 · Confirmación y deshacer', 1480, 280],
  ];
  mobileMockups.forEach(([asset, title, caption, x, y]) => {
    addCard(mk, asset, title, caption, x, y);
  });

  groupLabel(mk, 'Mensajes y Recepción', 100, 1240);
  addCard(mk, 'mk_mensajes', 'Mensajes', '1000 × 640 · Estados de reserva', 100, 1300);
  addCard(mk, 'mk_recepcion_panel', 'Recepción · Panel', '1440 × 900 · Vista de ocupación', 1200, 1300);

  // ------------------------------------------------------------ flujo de reserva
  const flow = newPage('04 · Flujo de reserva');
  pageHeader(flow, 'Flujo de reserva', 'Inicio → Calendario → Confirmación → Reserva hecha');
  const steps = [
    ['mk_socio_inicio', '1 · Inicio', 'La próxima clase y el botón Reservar', 100],
    ['mk_socio_calendario', '2 · Calendario', 'Elige el día y la clase', 620],
    ['mk_socio_confirma', '3 · Confirmación', 'Revisa y confirma la reserva', 1140],
    ['mk_socio_hecha', '4 · Reserva hecha', 'Mensaje, estado y opción de deshacer', 1660],
  ];
  steps.forEach(([asset, title, caption, x]) => {
    addCard(flow, asset, title, caption, x, 280);
  });
  [0, 1, 2].forEach((i) => {
    addText(flow, '→', 100 + i * 520 + 432, 708, {
      size: 48, weight: 'Bold', color: TOKENS.color.primary,
    });
  });
  addText(flow, 'La versión navegable está en docs/prototipo/index.html · incluye modo oscuro y navegación por teclado.', 100, 1260, {
    size: 16, weight: 'Regular', color: TOKENS.color.onSurfaceVariant,
  });

  figma.currentPage = pages['00 · Portada'];
  return JSON.stringify({
    pages: Object.keys(pages),
    variables: Object.keys(colorVars).length + Object.keys(floatVars).length,
    colorVariables: Object.keys(colorVars).length,
    floatVariables: Object.keys(floatVars).length,
    textStyles: Object.keys(textStyles).length,
  });
})()
""".replace("__TOKENS__", json.dumps(tokens, ensure_ascii=False)).replace(
        "__ASSETS__", json.dumps(assets, ensure_ascii=False)
    )


def main() -> None:
    if not shutil.which("npx"):
        raise SystemExit("Se necesita Node.js y npx en el PATH.")

    missing = [str(path) for path in ASSETS.values() if not path.exists()]
    if missing:
        raise SystemExit("Faltan assets:\n  " + "\n  ".join(missing))

    tokens = json.loads((DOCS / "tokens.json").read_text(encoding="utf-8"))
    assets = {name: path.read_text(encoding="utf-8") for name, path in ASSETS.items()}
    script = build_script(tokens, assets)

    PREVIEW_DIR.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="gymflow-figma-") as tmp:
        tmp_path = Path(tmp)
        base_html = tmp_path / "base.html"
        base_fig = tmp_path / "base.fig"
        base_html.write_text(
            '<!doctype html><html lang="es"><head><meta charset="utf-8"><title>GymFlow</title></head><body></body></html>',
            encoding="utf-8",
        )

        print("· Importando el documento base en OpenPencil…")
        run(CLI + ["import", str(base_html), "-o", str(base_fig), "--json"])

        print("· Construyendo páginas, variables y estilos…")
        result = run(
            CLI + ["eval", str(base_fig), "--stdin", "-w", "-o", str(OUT)],
            stdin=script,
        )
        for line in result.stdout.splitlines():
            if line.strip():
                print("  " + line.strip())

    print("· Comprobando el documento…")
    info = run(CLI + ["info", str(OUT)])
    print(info.stdout.rstrip())

    print("· Exportando previews de cada página…")
    for page_name, filename in PREVIEWS:
        preview = PREVIEW_DIR / filename
        run(
            CLI + [
                "export", str(OUT), "-f", "png", "-o", str(preview),
                "--page", page_name, "--scale", "0.5",
            ]
        )
        print(f"  {preview.relative_to(ROOT)}")

    print(f"\nHecho: {OUT.relative_to(ROOT)} ({OUT.stat().st_size / 1024:.0f} kB)")


if __name__ == "__main__":
    main()
