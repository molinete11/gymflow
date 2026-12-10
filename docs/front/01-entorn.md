# Setmana 12 — Entorn de front-end

## Versions

| Eina | Versió instal·lada |
| --- | --- |
| Node.js | 24.24.0 LTS |
| npm | 11.21.3 |
| Angular CLI | 22.3.1 |
| Angular | 22.3.3 |
| TypeScript | 6.0.3 |
| Tailwind CSS | 4.3.5 |
| @tailwindcss/postcss | 4.3.5 |
| PostCSS | 8.5.35 |
| Vitest | 5.1.2 |
| Jest (arrel) | 30.x |

## Estructura

```text
gymflow/
├── docs/
│   ├── disseny/            # tokens.json, guia d'estil i mockups
│   ├── front/              # aquest document
│   └── prototip/           # prototip navegable de la setmana 11
├── tests/
│   └── contrast.test.js    # Jest: contrast WCAG dels tokens
├── package.json            # Jest de l'arrel
└── app/                    # projecte Angular 22
    ├── .postcssrc.json     # Tailwind per a Angular
    ├── scripts/
    │   └── genera-tokens.mjs
    └── src/
        ├── index.html
        ├── main.ts
        ├── styles.css      # @import "tailwindcss" + tokens.css
        ├── tokens.css      # GENERAT, no editar a mà
        └── app/
            ├── app.ts
            ├── app.html
            ├── app.spec.ts
            └── components/boto/
                ├── boto.ts
                ├── boto.html
                ├── boto.css
                └── boto.spec.ts
```

## Comandes

| Acció | Carpeta | Ordre |
| --- | --- | --- |
| Instal·lar dependències | `app/` | `npm install` |
| Generar `tokens.css` | `app/` | `npm run tokens` |
| Arrencar el projecte | `app/` | `npm start` |
| Compilar | `app/` | `npm run build` |
| Tests d'Angular | `app/` | `npm test -- --watch=false` |
| Test de contrast | arrel | `npm test` |

`npm start`, `npm run build` i `npm test` executen abans `npm run tokens`, de manera que `tokens.css` sempre està actualitzat.

## Del JSON a Tailwind

`app/scripts/genera-tokens.mjs` llegeix `docs/disseny/tokens.json` i genera `src/tokens.css`:

| Token | Variable de Tailwind | Utilitat |
| --- | --- | --- |
| `color.primary` | `--color-primary` | `bg-primary`, `text-primary`, `border-primary` |
| `color.onPrimary` | `--color-on-primary` | `text-on-primary` |
| `color.surface` | `--color-surface` | `bg-surface` |
| `color.error` | `--color-error` | `text-error` |
| `font.family` | `--font-sans` | `font-sans` |
| `font.size.body` | `--text-body` | `text-body` |
| `font.size.title` | `--text-title` | `text-title` |
| `space.xs`… | `--spacing-xs`… | `p-xs`, `gap-m`, `mt-2xl` |
| `radius.m` | `--radius-md` | `rounded-md` |

El mode fosc sobreescriu les mateixes variables dins de `.dark`. L'aplicació porta un botó de canvi de tema a la capçalera.

`tokens.css` no s'edita mai a mà. Si canvia un color o una mida, es canvia al JSON i es torna a executar `npm run tokens`.

## Component botó

`app-boto` té tres propietats:

| Propietat | Tipus | Valor per defecte |
| --- | --- | --- |
| `variant` | `'primary' \| 'secondary'` | `'primary'` |
| `disabled` | `boolean` | `false` |
| `type` | `'button' \| 'submit' \| 'reset'` | `'button'` |

```html
<app-boto>Reservar</app-boto>
<app-boto variant="secondary">Veure calendari</app-boto>
<app-boto [disabled]="true">Classe plena</app-boto>
```

El component fa 48 px d'alçada mínima, té una vora de focus de 3 px i aplica l'opacitat del 40 % quan està desactivat. La pàgina d'Inici el fa servir tres vegades.

## Proves

| Prova | Resultat |
| --- | --- |
| Jest de contrast (arrel) | 32 tests en verd |
| Vitest d'Angular (`app/`) | 9 tests en verd |
| Compilació de producció | Correcta (137,67 kB inicials, 39,94 kB estimats de transferència) |

### Prova de teclat

Feta amb Chromium headless sobre la compilació de producció, prement `Tab` i comprovant l'element actiu i l'estil del focus.

| Ordre | Control | Focus visible |
| --- | --- | --- |
| 1 | Enllaç GymFlow, inici | Sí, 3 px |
| 2 | Botó de mode fosc | Sí, 3 px |
| 3 | Botó d'ajuda | Sí, 3 px |
| 4 | Reservar | Sí, 3 px |
| 5 | Veure calendari | Sí, 3 px |
| 6 | Inici | Sí, 3 px |
| 7 | Reserves | Sí, 3 px |
| 8 | Rutina | Sí, 3 px |
| 9 | Perfil | Sí, 3 px |
| — | Classe plena (desactivat) | No rep el focus, com ha de ser |

El color del focus és `primary` (#0B6E4F) i totes les àrees tàctils principals fan 48 × 48 px com a mínim. La captura és a [`prova-teclat.png`](prova-teclat.png).

## Pendent

- Afegir l'enllaç de visualització del fitxer de Figma al README.
- Fer la prova d'usabilitat amb una persona real i omplir els resultats de [`04-prova.md`](../disseny/04-prova.md).
- La resta de components (targeta de classe i barra de navegació) arriben a la setmana 13.
