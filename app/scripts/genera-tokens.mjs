#!/usr/bin/env node
import { readFileSync, writeFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const tokensPath = resolve(here, '../../docs/disseny/tokens.json');
const outPath = resolve(here, '../src/tokens.css');
const tokens = JSON.parse(readFileSync(tokensPath, 'utf8'));

const kebab = (value) => value.replace(/[A-Z]/g, (letter) => `-${letter.toLowerCase()}`);

const lines = [
  '/* Fitxer generat per scripts/genera-tokens.mjs. No l\'editis a mà. */',
  '/* Font: docs/disseny/tokens.json */',
  '',
  '@theme {',
];

for (const [name, value] of Object.entries(tokens.color)) {
  lines.push(`  --color-${kebab(name)}: ${value};`);
}

lines.push('', `  --font-sans: ${tokens.font.family};`);

const lineHeights = tokens.font.lineHeight ?? {};
for (const [name, value] of Object.entries(tokens.font.size)) {
  lines.push(`  --text-${kebab(name)}: ${value}px;`);
  const lineHeight = lineHeights[name] ?? 1.5;
  lines.push(`  --text-${kebab(name)}--line-height: ${lineHeight};`);
}

lines.push('', '  /* Base de 8 px: cada unitat de Tailwind són 4 px. */', '  --spacing: 4px;');
for (const [name, value] of Object.entries(tokens.space)) {
  lines.push(`  --spacing-${kebab(name)}: ${value}px;`);
}

lines.push('');
const radiusNames = { s: 'sm', m: 'md', l: 'lg', full: 'full' };
for (const [name, value] of Object.entries(tokens.radius)) {
  lines.push(`  --radius-${radiusNames[name] ?? kebab(name)}: ${value}px;`);
}

lines.push('}', '', '/* Mode fosc: els mateixos rols, una altra paleta. */', '.dark {');
for (const [name, value] of Object.entries(tokens.colorDark)) {
  lines.push(`  --color-${kebab(name)}: ${value};`);
}
lines.push('}', '');

writeFileSync(outPath, lines.join('\n'), 'utf8');
console.log(`tokens.css generat des de ${tokensPath}`);
