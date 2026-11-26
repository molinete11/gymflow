const tokens = require('../docs/disseny/tokens.json');

function lluminancia(hex) {
  const [r, g, b] = hex
    .replace('#', '')
    .match(/.{2}/g)
    .map((c) => parseInt(c, 16) / 255)
    .map((c) => (c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4));
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
}

function contrast(hex1, hex2) {
  const [clar, fosc] = [lluminancia(hex1), lluminancia(hex2)].sort((a, b) => b - a);
  return (clar + 0.05) / (fosc + 0.05);
}

const parelles = [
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

const parellesFosques = parelles.map(([davant, fons, minim]) => [davant, fons, minim]);

function comprovaPaleta(paleta, llista) {
  return llista.map(([davant, fons, minim]) => [paleta[davant], paleta[fons], minim, davant, fons]);
}

describe('Contrast de la paleta de GymFlow (WCAG 2.2 AA)', () => {
  test.each(comprovaPaleta(tokens.color, parelles))(
    '%s sobre %s >= %d:1 (%s / %s)',
    (davant, fons, minim) => {
      expect(contrast(davant, fons)).toBeGreaterThanOrEqual(minim);
    },
  );
});

describe('Contrast de la paleta fosca de GymFlow (WCAG 2.2 AA)', () => {
  test.each(comprovaPaleta(tokens.colorDark, parellesFosques))(
    '%s sobre %s >= %d:1 (%s / %s)',
    (davant, fons, minim) => {
      expect(contrast(davant, fons)).toBeGreaterThanOrEqual(minim);
    },
  );
});

describe('Escala d\'espaiat i objectius tàctils', () => {
  test.each(Object.entries(tokens.space))('%s = %d px és múltiple de 4', (_nom, valor) => {
    expect(valor % 4).toBe(0);
  });

  test('els objectius tàctils compleixen el mínim de 24 px', () => {
    expect(tokens.target.min).toBeGreaterThanOrEqual(24);
    expect(tokens.target.recommended).toBeGreaterThanOrEqual(48);
  });

  test.each(Object.entries(tokens.font.size))('%s = %d px no baixa de 12 px', (_nom, valor) => {
    expect(valor).toBeGreaterThanOrEqual(12);
  });
});
