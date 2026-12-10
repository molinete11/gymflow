# GymFlow

Plataforma digital del Club Deportivo Turó para la gestión de socios, clases y reservas.

## Setmana 9 — Antes de abrir, conozcamos a los socios

Documentación de diseño en el directorio [docs/disseny](docs/disseny).

- [Análisis y entrevista](docs/disseny/00-analisi.md)
- [Briefing](docs/disseny/01-briefing.md)
- [Personas](docs/disseny/02-personas.md)
- [Mapa de navegación](docs/disseny/03-mapa-navegacio.png)
- [Esbozos](docs/disseny/esbossos)

## Setmana 10 — Els plànols de les sales

Wireframes de baixa fidelitat, guia d'estil i design tokens.

- [Guia d'estil](docs/disseny/guia-estil.md)
- [Tokens de disseny](docs/disseny/tokens.json)
- [Test de contrast WCAG 2.2 AA](tests/contrast.test.js)
- Wireframes de Recepció: [inici de sessió](docs/disseny/wireframes/recepcio-inici-sessio.png), [tauler](docs/disseny/wireframes/recepcio-tauler.png), [llista de socis](docs/disseny/wireframes/recepcio-llista-socis.png) i [fitxa de soci](docs/disseny/wireframes/recepcio-fitxa-soci.png)
- Wireframes de Soci: [inici](docs/disseny/wireframes/soci-inici.png) i [calendari de reserves](docs/disseny/wireframes/soci-calendari.png)

Els wireframes es generen amb `python3 docs/disseny/scripts/genera_wireframes.py` i el test de contrast s'executa amb `npm test`.

### Figma

Pendent d'afegir l'enllaç de visualització del fitxer de Figma amb les pàgines **Wireframes**, **Guia d'estil** i **Mockups**.

## Setmana 11 — Jornada de portes obertes

Mockups, prototip navegable i prova d'usabilitat del flux «reservar una classe».

- [Prototip navegable](docs/prototip/index.html) — Inici → Calendari → Confirmació → Reserva feta, amb mode fosc i navegació per teclat.
- [Informe de la prova d'usabilitat](docs/disseny/04-prova.md)
- Mockups: [Inici del soci](docs/disseny/mockups/soci-inici.png), [Calendari](docs/disseny/mockups/soci-calendari.png), [Confirmació](docs/disseny/mockups/soci-confirmacio.png), [Reserva feta](docs/disseny/mockups/soci-reserva-feta.png), [Missatges](docs/disseny/mockups/missatges.png) i [Tauler de Recepció](docs/disseny/mockups/recepcio-tauler.png)

Els mockups es generen amb `python3 docs/disseny/scripts/genera_mockups.py` i utilitzen els colors de `docs/disseny/tokens.json` (cap color escrit a mà).

Per obrir el prototip: `python3 -m http.server` des de l'arrel del repositori i visita `http://localhost:8000/docs/prototip/`.

## Setmana 12 — Del disseny al codi

Projecte Angular 22 amb Tailwind CSS 4 a [`app/`](app/), generat a partir dels design tokens.

- [Entorn de front-end](docs/front/01-entorn.md) — versions, estructura, comandes i prova de teclat
- [Prova de teclat](docs/front/prova-teclat.png)
- [Component botó](app/src/app/components/boto/boto.ts) amb variants `primary`, `secondary` i estat `disabled`
- [Pàgina d'Inici](app/src/app/app.html) amb el botó tres vegades
- [`tokens.css`](app/src/tokens.css) generat des de [`docs/disseny/tokens.json`](docs/disseny/tokens.json)

```bash
cd app
npm install
npm start        # http://localhost:4200
npm run build
npm test -- --watch=false
```

`npm start`, `npm run build` i `npm test` regeneren `tokens.css` abans d'executar-se, de manera que el codi sempre parteix del mateix JSON de disseny.
