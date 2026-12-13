# Semana 12 — Entorno de front-end

## Versiones

| Herramienta | Versión instalada |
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
| Jest (raíz) | 30.x |

## Estructura

```text
gymflow/
├── docs/
│   ├── diseno/             # tokens.json, guía de estilo y mockups
│   ├── front/              # este documento
│   └── prototipo/          # prototipo navegable de la semana 11
├── tests/
│   └── contrast.test.js    # Jest: contraste WCAG de los tokens
├── package.json            # Jest de la raíz
└── app/                    # proyecto Angular 22
    ├── .postcssrc.json     # Tailwind para Angular
    ├── scripts/
    │   └── genera-tokens.mjs
    └── src/
        ├── index.html
        ├── main.ts
        ├── styles.css      # @import "tailwindcss" + tokens.css
        ├── tokens.css      # GENERADO, no editar a mano
        └── app/
            ├── app.ts
            ├── app.html
            ├── app.spec.ts
            └── components/boton/
                ├── boton.ts
                ├── boton.html
                ├── boton.css
                └── boton.spec.ts
```

## Comandos

| Acción | Carpeta | Orden |
| --- | --- | --- |
| Instalar dependencias | `app/` | `npm install` |
| Generar `tokens.css` | `app/` | `npm run tokens` |
| Arrancar el proyecto | `app/` | `npm start` |
| Compilar | `app/` | `npm run build` |
| Tests de Angular | `app/` | `npm test -- --watch=false` |
| Test de contraste | raíz | `npm test` |

`npm start`, `npm run build` y `npm test` ejecutan antes `npm run tokens`, de modo que `tokens.css` siempre está actualizado.

## Del JSON a Tailwind

`app/scripts/genera-tokens.mjs` lee `docs/diseno/tokens.json` y genera `src/tokens.css`:

| Token | Variable de Tailwind | Utilidad |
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

El modo oscuro sobrescribe las mismas variables dentro de `.dark`. La aplicación lleva un botón de cambio de tema en la cabecera.

`tokens.css` no se edita nunca a mano. Si cambia un color o una medida, se cambia en el JSON y se vuelve a ejecutar `npm run tokens`.

## Componente botón

`app-boton` tiene tres propiedades:

| Propiedad | Tipo | Valor por defecto |
| --- | --- | --- |
| `variant` | `'primary' \| 'secondary'` | `'primary'` |
| `disabled` | `boolean` | `false` |
| `type` | `'button' \| 'submit' \| 'reset'` | `'button'` |

```html
<app-boton>Reservar</app-boton>
<app-boton variant="secondary">Ver calendario</app-boton>
<app-boton [disabled]="true">Clase completa</app-boton>
```

El componente mide 48 px de alto mínimo, tiene un borde de foco de 3 px y aplica la opacidad del 40 % cuando está desactivado. La página de Inicio lo utiliza tres veces.

## Pruebas

| Prueba | Resultado |
| --- | --- |
| Jest de contraste (raíz) | 32 tests en verde |
| Vitest de Angular (`app/`) | 9 tests en verde |
| Compilación de producción | Correcta (137,67 kB iniciales, 39,94 kB estimados de transferencia) |

### Prueba de teclado

Hecha con Chromium headless sobre la compilación de producción, pulsando `Tab` y comprobando el elemento activo y el estilo del foco.

| Orden | Control | Foco visible |
| --- | --- | --- |
| 1 | Enlace GymFlow, inicio | Sí, 3 px |
| 2 | Botón de modo oscuro | Sí, 3 px |
| 3 | Botón de ayuda | Sí, 3 px |
| 4 | Reservar | Sí, 3 px |
| 5 | Ver calendario | Sí, 3 px |
| 6 | Inicio | Sí, 3 px |
| 7 | Reservas | Sí, 3 px |
| 8 | Rutina | Sí, 3 px |
| 9 | Perfil | Sí, 3 px |
| — | Clase completa (desactivado) | No recibe el foco, como debe ser |

El color del foco es `primary` (#0B6E4F) y todas las áreas táctiles principales miden 48 × 48 px como mínimo. La captura está en [`prueba-teclado.png`](prueba-teclado.png).

## Pendiente

- Añadir el enlace de visualización del archivo de Figma al README.
- Hacer la prueba de usabilidad con una persona real y rellenar los resultados de [`04-prueba.md`](../diseno/04-prueba.md).
- El resto de componentes (tarjeta de clase y barra de navegación) llegan en la semana 13.
