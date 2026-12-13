# Guía de estilo de GymFlow

La guía de estilo recoge las decisiones visuales de GymFlow para que Recepción y Socio parezcan parte del mismo club. Los valores están guardados como design tokens en [`tokens.json`](tokens.json) y se comprueban con el test automático de contraste.

![Guía de estilo](wireframes/guia-estilo.png)

## Logotipo

- **Versión principal:** símbolo de cuatro barras sobre un cuadrado verde y el nombre **GymFlow** al lado.
- **Versión reducida:** solo el símbolo, para el icono de la aplicación y los espacios pequeños.
- **Tamaño mínimo:** 24 px de alto para la versión reducida y 32 px para la principal.
- **Prohibiciones:** no deformarlo, no girarlo, no cambiar sus colores y no colocarlo sobre imágenes sin una capa de contraste.

## Paleta de colores

Los colores se nombran por su **rol** y no por su nombre. Así, si el club cambia el verde por un azul, solo hay que tocar el token `primary`.

| Rol | Valor | Uso |
| --- | --- | --- |
| `primary` | `#0B6E4F` | Acción principal: reservar, guardar, entrar |
| `onPrimary` | `#FFFFFF` | Texto e iconos sobre `primary` |
| `secondary` | `#FF7A3D` | Acciones secundarias y chips de filtro |
| `onSecondary` | `#1C1B1F` | Texto sobre `secondary` |
| `surface` | `#FAFAF7` | Fondo de la aplicación |
| `onSurface` | `#1C1B1F` | Texto normal |
| `surfaceVariant` | `#E7E5DF` | Fondo de apoyo, tablas y tarjetas |
| `onSurfaceVariant` | `#44474A` | Texto secundario |
| `outline` | `#74777F` | Bordes, separadores y campos |
| `error` | `#B3261E` | Errores y acciones destructivas |
| `onError` | `#FFFFFF` | Texto sobre `error` |
| `success` | `#1B5E20` | Confirmaciones |
| `onSuccess` | `#FFFFFF` | Texto sobre `success` |

### Modo oscuro

La paleta oscura utiliza los mismos roles y vive en `tokens.colorDark`. El test de contraste comprueba las dos paletas.

| Rol | Valor claro | Valor oscuro |
| --- | --- | --- |
| `primary` | `#0B6E4F` | `#7ADBB6` |
| `onPrimary` | `#FFFFFF` | `#003828` |
| `secondary` | `#FF7A3D` | `#FFB59B` |
| `onSecondary` | `#1C1B1F` | `#3A1200` |
| `surface` | `#FAFAF7` | `#121412` |
| `onSurface` | `#1C1B1F` | `#E6E2DA` |
| `outline` | `#74777F` | `#8E918B` |
| `error` | `#B3261E` | `#FFB4AB` |

## Tipografía

- **Familia:** Inter, con `system-ui` y `sans-serif` como alternativa.
- **Peso:** 400 para el cuerpo, 600 para los títulos y 700 para las cabeceras y los botones.
- **Interlineado:** 1,5 para el cuerpo y 1,2–1,3 para los títulos.
- **Ancho de línea:** entre 45 y 75 caracteres.

| Nivel | Tamaño | Peso | Uso |
| --- | --- | --- | --- |
| `display` | 36 px | 700 | Pantallas de bienvenida |
| `headline` | 28 px | 700 | Título de página |
| `title` | 22 px | 600 | Título de tarjeta o sección |
| `body` | 16 px | 400 | Texto normal |
| `label` | 12 px | 600 | Etiquetas en mayúsculas |

## Espaciado

Todas las medidas son múltiplos de 4 px y la base principal es de 8 px.

| Token | Valor |
| --- | --- |
| `xs` | 4 px |
| `s` | 8 px |
| `m` | 16 px |
| `l` | 24 px |
| `xl` | 32 px |
| `2xl` | 48 px |

- **Móvil (Socio):** frame de 360 px, 4 columnas y 16 px de margen.
- **Escritorio (Recepción):** frame de 1440 px, 12 columnas y 24 px de margen.

## Iconos

- **Familia:** Material Symbols, estilo de contorno.
- **Tamaños:** 20 px para los textos, 24 px para los controles y 40 px para los estados vacíos.
- **Criterio:** siempre que un icono no sea obvio, lleva una etiqueta de texto. El color no puede ser el único indicador de un estado.

## Controles y estados

Los botones tienen 48 px de alto mínimo y esquinas completamente redondeadas. Los campos miden 48 px de alto y tienen un borde `outline`.

| Estado | Cómo se ve |
| --- | --- |
| Normal | Fondo `primary` y texto `onPrimary` |
| Hover | Fondo `primary` con un 10 % más de profundidad |
| Focus | Borde visible de 3 px alrededor del control |
| Pulsado | Fondo un poco más oscuro y escala del 98 % |
| Desactivado | Opacidad del 40 % y cursor no permitido |

El **foco visible** es obligatorio (WCAG 2.4.7). Los objetivos táctiles miden como mínimo 24 × 24 px y, siempre que se pueda, 48 × 48 px.

## Accesibilidad

| Criterio WCAG 2.2 AA | Decisión en GymFlow |
| --- | --- |
| 1.4.1 Uso del color | Las alertas llevan icono y texto, no solo color |
| 1.4.3 Contraste mínimo | Texto normal 4,5:1 y texto grande 3:1 |
| 1.4.11 Contraste sin texto | Bordes, iconos y estados de los controles 3:1 |
| 2.4.7 Foco visible | Borde de 3 px visible con el teclado |
| 2.5.8 Tamaño del objetivo | Mínimo 24 × 24 px; recomendado 48 × 48 px |

El test `tests/contrast.test.js` comprueba automáticamente las parejas de colores, la escala de espaciado y los tamaños mínimos.

## Wireframes

Los wireframes de baja fidelidad están hechos con la rejilla de 8 px y sin color, para que las decisiones de estructura se tomen antes que las de decoración.

### Recepción (escritorio)

- [Inicio de sesión](wireframes/recepcion-inicio-sesion.png)
- [Panel](wireframes/recepcion-panel.png)
- [Lista de socios](wireframes/recepcion-lista-socios.png)
- [Ficha de socio](wireframes/recepcion-ficha-socio.png)

### Socio (móvil)

- [Inicio](wireframes/socio-inicio.png)
- [Calendario de reservas](wireframes/socio-calendario.png)

Los wireframes reservan espacio para las funcionalidades futuras: el botón **Exportar PDF** en la ficha de socio, el icono de ayuda **?** en las cabeceras y el botón de **modo entrenamiento** en el inicio del socio.

## Design tokens

Los tokens se guardan en [`tokens.json`](tokens.json). En la semana 12 este archivo genera automáticamente las variables de Tailwind CSS, de modo que un cambio de color se hace en un solo lugar.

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
