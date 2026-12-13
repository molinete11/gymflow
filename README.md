# GymFlow

Plataforma digital del Club Deportivo Turó para la gestión de socios, clases y reservas.

## Semana 9 — Antes de abrir, conozcamos a los socios

Documentación de diseño en el directorio [docs/diseno](docs/diseno).

- [Análisis y entrevista](docs/diseno/00-analisis.md)
- [Briefing](docs/diseno/01-briefing.md)
- [Personas](docs/diseno/02-personas.md)
- [Mapa de navegación](docs/diseno/03-mapa-navegacion.png)
- [Bocetos](docs/diseno/bocetos)

## Semana 10 — Los planos de las salas

Wireframes de baja fidelidad, guía de estilo y design tokens.

- [Guía de estilo](docs/diseno/guia-estilo.md)
- [Tokens de diseño](docs/diseno/tokens.json)
- [Test de contraste WCAG 2.2 AA](tests/contrast.test.js)
- Wireframes de Recepción: [inicio de sesión](docs/diseno/wireframes/recepcion-inicio-sesion.png), [panel](docs/diseno/wireframes/recepcion-panel.png), [lista de socios](docs/diseno/wireframes/recepcion-lista-socios.png) y [ficha de socio](docs/diseno/wireframes/recepcion-ficha-socio.png)
- Wireframes de Socio: [inicio](docs/diseno/wireframes/socio-inicio.png) y [calendario de reservas](docs/diseno/wireframes/socio-calendario.png)

Los wireframes se generan con `python3 docs/diseno/scripts/genera_wireframes.py` y el test de contraste se ejecuta con `npm test`.

### Figma

El archivo [docs/diseno/gymflow.fig](docs/diseno/gymflow.fig) contiene cinco páginas editables —**Portada**, **Wireframes**, **Guía de estilo**, **Mockups** y **Flujo de reserva**—, con variables de color Light/Dark y estilos de texto. Se genera con `python3 docs/diseno/scripts/genera_figma.py` usando [OpenPencil](https://github.com/open-pencil/open-pencil), una herramienta open-source compatible con el formato `.fig`.

Para abrirlo en Figma: **File → Import** y selecciona `gymflow.fig`. El enlace de visualización compartido requiere una cuenta de Figma; queda pendiente de añadirlo.

## Semana 11 — Jornada de puertas abiertas

Mockups, prototipo navegable y prueba de usabilidad del flujo «reservar una clase».

- [Prototipo navegable](docs/prototipo/index.html) — Inicio → Calendario → Confirmación → Reserva hecha, con modo oscuro y navegación por teclado.
- [Informe de la prueba de usabilidad](docs/diseno/04-prueba.md)
- Mockups: [Inicio del socio](docs/diseno/mockups/socio-inicio.png), [Calendario](docs/diseno/mockups/socio-calendario.png), [Confirmación](docs/diseno/mockups/socio-confirmacion.png), [Reserva hecha](docs/diseno/mockups/socio-reserva-hecha.png), [Mensajes](docs/diseno/mockups/mensajes.png) y [Panel de Recepción](docs/diseno/mockups/recepcion-panel.png)

Los mockups se generan con `python3 docs/diseno/scripts/genera_mockups.py` y utilizan los colores de `docs/diseno/tokens.json` (ningún color escrito a mano).

Para abrir el prototipo: `python3 -m http.server` desde la raíz del repositorio y visita `http://localhost:8000/docs/prototipo/`.

## Semana 12 — Del diseño al código

Proyecto Angular 22 con Tailwind CSS 4 en [`app/`](app/), generado a partir de los design tokens.

- [Entorno de front-end](docs/front/01-entorno.md) — versiones, estructura, comandos y prueba de teclado
- [Prueba de teclado](docs/front/prueba-teclado.png)
- [Componente botón](app/src/app/components/boton/boton.ts) con variantes `primary`, `secondary` y estado `disabled`
- [Página de Inicio](app/src/app/app.html) con el botón tres veces
- [`tokens.css`](app/src/tokens.css) generado desde [`docs/diseno/tokens.json`](docs/diseno/tokens.json)

```bash
cd app
npm install
npm start        # http://localhost:4200
npm run build
npm test -- --watch=false
```

`npm start`, `npm run build` y `npm test` regeneran `tokens.css` antes de ejecutarse, de modo que el código siempre parte del mismo JSON de diseño.
