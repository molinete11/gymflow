const tokens = require('../docs/diseno/tokens.json');

function luminancia(hex) {
  const [r, g, b] = hex
    .replace('#', '')
    .match(/.{2}/g)
    .map((c) => parseInt(c, 16) / 255)
    .map((c) => (c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4));
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
}

function contraste(hex1, hex2) {
  const [claro, oscuro] = [luminancia(hex1), luminancia(hex2)].sort((a, b) => b - a);
  return (claro + 0.05) / (oscuro + 0.05);
}

const parejas = [
  ['onPrimary', 'primary', 4.5],
  ['onSecondary', 'secondary', 4.5],
  ['onSurface', 'surface', 4.5],
  ['onError', 'error', 4.5],
  ['primary', 'surface', 3],
  ['outline', 'surface', 3],
  ['onSurfaceVariant', 'surface', 4.5],
  ['onSurfaceVariant', 'surfaceVariant', 4.5],
  ['onSuccess', 'success', 4.5],
  ['error', 'surface', 3],
];

const parejasOscuras = parejas.map(([frente, fondo, minimo]) => [frente, fondo, minimo]);

function compruebaPaleta(paleta, lista) {
  return lista.map(([frente, fondo, minimo]) => [paleta[frente], paleta[fondo], minimo, frente, fondo]);
}

describe('Contraste de la paleta de GymFlow (WCAG 2.2 AA)', () => {
  test.each(compruebaPaleta(tokens.color, parejas))(
    '%s sobre %s >= %d:1 (%s / %s)',
    (frente, fondo, minimo) => {
      expect(contraste(frente, fondo)).toBeGreaterThanOrEqual(minimo);
    },
  );
});

describe('Contraste de la paleta oscura de GymFlow (WCAG 2.2 AA)', () => {
  test.each(compruebaPaleta(tokens.colorDark, parejasOscuras))(
    '%s sobre %s >= %d:1 (%s / %s)',
    (frente, fondo, minimo) => {
      expect(contraste(frente, fondo)).toBeGreaterThanOrEqual(minimo);
    },
  );
});

describe('Escala de espaciado y objetivos táctiles', () => {
  test.each(Object.entries(tokens.space))('%s = %d px es múltiplo de 4', (_nombre, valor) => {
    expect(valor % 4).toBe(0);
  });

  test('los objetivos táctiles cumplen el mínimo de 24 px', () => {
    expect(tokens.target.min).toBeGreaterThanOrEqual(24);
    expect(tokens.target.recommended).toBeGreaterThanOrEqual(48);
  });

  test.each(Object.entries(tokens.font.size))('%s = %d px no baja de 12 px', (_nombre, valor) => {
    expect(valor).toBeGreaterThanOrEqual(12);
  });
});
