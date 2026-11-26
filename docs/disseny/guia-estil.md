# Guia d'estil de GymFlow

La guia d'estil recull les decisions visuals de GymFlow perquè Recepció i Soci semblin part del mateix club. Els valors estan desats com a design tokens a [`tokens.json`](tokens.json) i es comproven amb el test automàtic de contrast.

![Guia d'estil](wireframes/guia-estil.png)

## Logotip

- **Versió principal:** símbol de quatre barres sobre un requadre verd i el nom **GymFlow** al costat.
- **Versió reduïda:** només el símbol, per a la icona de l'aplicació i els espais petits.
- **Mida mínima:** 24 px d'alçada per a la versió reduïda i 32 px per a la principal.
- **Prohibicions:** no deformar-lo, no girar-lo, no canviar-ne els colors i no posar-lo sobre imatges sense una capa de contrast.

## Paleta de colors

Els colors s'anomenen pel seu **rol** i no pel seu nom. Així, si el club canvia el verd per un blau, només cal tocar el token `primary`.

| Rol | Valor | Ús |
| --- | --- | --- |
| `primary` | `#0B6E4F` | Acció principal: reservar, desar, entrar |
| `onPrimary` | `#FFFFFF` | Text i icones sobre `primary` |
| `secondary` | `#FF7A3D` | Accions secundàries i xips de filtre |
| `onSecondary` | `#1C1B1F` | Text sobre `secondary` |
| `surface` | `#FAFAF7` | Fons de l'aplicació |
| `onSurface` | `#1C1B1F` | Text normal |
| `surfaceVariant` | `#E7E5DF` | Fons de suport, taules i targetes |
| `onSurfaceVariant` | `#44474A` | Text secundari |
| `outline` | `#74777F` | Vores, separadors i camps |
| `error` | `#B3261E` | Errors i accions destructives |
| `onError` | `#FFFFFF` | Text sobre `error` |
| `success` | `#1B5E20` | Confirmacions |
| `onSuccess` | `#FFFFFF` | Text sobre `success` |

### Mode fosc

La paleta fosca utilitza els mateixos rols i viu a `tokens.colorDark`. El test de contrast comprova les dues paletes.

| Rol | Valor clar | Valor fosc |
| --- | --- | --- |
| `primary` | `#0B6E4F` | `#7ADBB6` |
| `onPrimary` | `#FFFFFF` | `#003828` |
| `secondary` | `#FF7A3D` | `#FFB59B` |
| `onSecondary` | `#1C1B1F` | `#3A1200` |
| `surface` | `#FAFAF7` | `#121412` |
| `onSurface` | `#1C1B1F` | `#E6E2DA` |
| `outline` | `#74777F` | `#8E918B` |
| `error` | `#B3261E` | `#FFB4AB` |

## Tipografia

- **Família:** Inter, amb `system-ui` i `sans-serif` com a alternativa.
- **Pes:** 400 per al cos, 600 per als títols i 700 per a les capçaleres i els botons.
- **Interlineat:** 1,5 per al cos i 1,2–1,3 per als títols.
- **Amplada de línia:** entre 45 i 75 caràcters.

| Nivell | Mida | Pes | Ús |
| --- | --- | --- | --- |
| `display` | 36 px | 700 | Pantalles de benvinguda |
| `headline` | 28 px | 700 | Títol de pàgina |
| `title` | 22 px | 600 | Títol de targeta o secció |
| `body` | 16 px | 400 | Text normal |
| `label` | 12 px | 600 | Etiquetes en majúscules |

## Espaiat

Totes les mides són múltiples de 4 px i la base principal és de 8 px.

| Token | Valor |
| --- | --- |
| `xs` | 4 px |
| `s` | 8 px |
| `m` | 16 px |
| `l` | 24 px |
| `xl` | 32 px |
| `2xl` | 48 px |

- **Mòbil (Soci):** frame de 360 px, 4 columnes i 16 px de marge.
- **Escriptori (Recepció):** frame de 1440 px, 12 columnes i 24 px de marge.

## Icones

- **Família:** Material Symbols, estil de contorn.
- **Mides:** 20 px per als textos, 24 px per als controls i 40 px per als estats buits.
- **Criteri:** sempre que una icona no sigui òbvia, porta una etiqueta de text. El color no pot ser l'únic indicador d'un estat.

## Controls i estats

Els botons tenen 48 px d'alçada mínima i cantonades completament arrodonides. Els camps fan 48 px d'alçada i tenen una vora `outline`.

| Estat | Com es veu |
| --- | --- |
| Normal | Fons `primary` i text `onPrimary` |
| Hover | Fons `primary` amb un 10 % més de profunditat |
| Focus | Vora visible de 3 px al voltant del control |
| Premut | Fons una mica més fosc i escala del 98 % |
| Desactivat | Opacitat del 40 % i cursor no permès |

El **focus visible** és obligatori (WCAG 2.4.7). Els objectius tàctils fan com a mínim 24 × 24 px i, sempre que es pugui, 48 × 48 px.

## Accessibilitat

| Criteri WCAG 2.2 AA | Decisió a GymFlow |
| --- | --- |
| 1.4.1 Ús del color | Les alertes porten icona i text, no només color |
| 1.4.3 Contrast mínim | Text normal 4,5:1 i text gran 3:1 |
| 1.4.11 Contrast sense text | Vores, icones i estats dels controls 3:1 |
| 2.4.7 Focus visible | Vora de 3 px visible amb el teclat |
| 2.5.8 Mida de l'objectiu | Mínim 24 × 24 px; recomanat 48 × 48 px |

El test `tests/contrast.test.js` comprova automàticament les parelles de colors, l'escala d'espaiat i les mides mínimes.

## Wireframes

Els wireframes de baixa fidelitat estan fets amb la graella de 8 px i sense color, perquè les decisions de estructura es prenguin abans que les de decoració.

### Recepció (escriptori)

- [Inici de sessió](wireframes/recepcio-inici-sessio.png)
- [Tauler](wireframes/recepcio-tauler.png)
- [Llista de socis](wireframes/recepcio-llista-socis.png)
- [Fitxa de soci](wireframes/recepcio-fitxa-soci.png)

### Soci (mòbil)

- [Inici](wireframes/soci-inici.png)
- [Calendari de reserves](wireframes/soci-calendari.png)

Els wireframes reserven espai per a les funcionalitats futures: el botó **Exporta PDF** a la fitxa de soci, la icona d'ajuda **?** a les capçaleres i el botó de **mode entrenament** a l'inici del soci.

## Design tokens

Els tokens es guarden a [`tokens.json`](tokens.json). A la setmana 12 aquest fitxer genera automàticament les variables de Tailwind CSS, de manera que un canvi de color es fa en un sol lloc.

```json
{
  "color": {
    "primary": "#0B6E4F",
    "onPrimary": "#FFFFFF",
    "surface": "#FAFAF7"
  },
  "space": { "s": 8, "m": 16, "l": 24 },
  "radius": { "s": 8, "m": 12, "full": 999 }
}
```
