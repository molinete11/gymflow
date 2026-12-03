# Prova d'usabilitat — Setmana 11

## Objectiu

Comprovar si una persona que no ha vist mai GymFlow pot **reservar la classe de Spinning de dimarts** sense ajuda, i detectar on es perd. La prova se centra en el flux Inici → Calendari → Confirmació → Reserva feta del prototip.

## Participants

| Camp | Valor |
| --- | --- |
| Perfil | Persona de 20 a 45 anys, amb habilitats digitals mitjanes, que faci servir el mòbil cada dia |
| Coneixement previ de GymFlow | Cap |
| Nombre de participants | 1 (prova creuada amb un company) |
| Data i lloc | _Pendent d'omplir_ |
| Consentiment | Sí, oral. La sessió no es grava; només s'anoten èxit, temps i comentaris |

## Protocol

1. Donar la benvinguda i explicar que **es prova el prototip, no la persona**.
2. Demanar que pensi en veu alta mentre navega.
3. Llegir la tasca un sol cop: «**Apunta't a la classe de Spinning de dimarts**».
4. Observar sense ajudar. Si la persona s'encalla més de 30 segons, anotar-ho i deixar-la continuar.
5. Cronometrar des que comença fins que apareix el missatge de reserva feta.
6. Passar el qüestionari SUS i anotar un problema amb la seva heurística de Nielsen.

## Tasca principal

| Camp | Resultat |
| --- | --- |
| Tasca | «Apunta't a la classe de Spinning de dimarts» |
| Èxit | _Pendent: sí / no_ |
| Temps | _Pendent: ____ segons_ |
| Errors | _Pendent: ____ clics erronis / dubtes_ |
| Ajuda rebuda | _Pendent: cap / ____ _ |
| Comentaris | _Pendent_ |

## Qüestionari SUS

L'usuari respon de l'1 (gens d'acord) al 5 (totalment d'acord).

| # | Afirmació | Resposta |
| --- | --- | --- |
| 1 | M'agradaria fer servir aquesta aplicació sovint. | _Pendent_ |
| 2 | La trobo innecessàriament complicada. | _Pendent_ |
| 3 | Penso que és fàcil de fer servir. | _Pendent_ |
| 4 | Crec que necessitaria ajuda tècnica per fer-la servir. | _Pendent_ |
| 5 | Les funcions estan ben integrades. | _Pendent_ |
| 6 | Hi ha massa inconsistències. | _Pendent_ |
| 7 | La majoria de la gent aprendria a fer-la servir molt de pressa. | _Pendent_ |
| 8 | La trobo molt incòmoda de fer servir. | _Pendent_ |
| 9 | Em sento segur fent-la servir. | _Pendent_ |
| 10 | He de aprendre moltes coses abans de poder-la fer servir. | _Pendent_ |

**Càlcul:** (suma de les respostes senars − 1) + (suma de 5 − respostes parells) × 2,5.

| Resultat | Valor |
| --- | --- |
| Suma senars | _Pendent_ |
| Suma parells | _Pendent_ |
| Puntuació SUS | _Pendent_ |

## Revisió heurística interna (feta)

Mentre es preparava el prototip s'ha fet una revisió de les 10 heurístiques de Nielsen. Aquests són els problemes que ja s'han corregit al prototip i els que queden per validar amb la persona participant.

| # | Observació | Heurística | Decisió |
| --- | --- | --- | --- |
| 1 | Després de reservar, un simple canvi de color no n'hi ha prou. | 1. Visibilitat de l'estat | S'ha afegit el missatge «Reserva feta: Spinning, dimarts a les 19:00» i l'estat «Reservada» a la targeta |
| 2 | Una classe plena ha de dir-ho abans de prémer el botó. | 5. Prevenció d'errors | La targeta mostra «Plena» amb icona, text i l'opció de llista d'espera; el botó de reserva no apareix |
| 3 | El botó «Reservar» de l'inici portava al calendari sense explicar què passaria. | 4. Consistència i estàndards | El prototip obre directament el diàleg de confirmació, igual que el botó de la targeta |
| 4 | Cancel·lar una reserva no tenia confirmació. | 3. Control i llibertat de l'usuari | El diàleg demana confirmació i el snackbar permet desfer |
| 5 | El color verd i el vermell no es poden fer servir com a únics indicadors (persona amb daltonisme). | 1. Visibilitat de l'estat / 1.4.1 | Tots els estats porten icona i text: «Reservada», «Plena», «Reserva feta» |
| 6 | El missatge de confirmació desapareixia massa de pressa. | 1. Visibilitat de l'estat | L'estat «Reservada» queda a la targeta encara que el snackbar desaparegui |
| 7 | El focus del teclat no es veia al diàleg. | 2.4.7 Focus visible | S'ha definit una vora de 3 px i el focus es mou al botó «Cancel·la» en obrir el diàleg |

## Resultats de la sessió

_Omplir després de la prova amb una persona real._

- **Èxit:** _pendent_
- **Temps:** _pendent_
- **SUS:** _pendent_
- **Problema més greu:** _pendent_
- **Heurística incomplerta:** _pendent_
- **Solució aplicada:** _pendent_

## Conclusió

El prototip cobreix el flux complet i dona resposta visible a cada acció. La sessió amb la persona participant ha de confirmar si la tasca es compleix en menys de 60 segons i si el SUS queda per sobre de 68. Si no és així, es prioritzarà el problema detectat i es tornarà a provar el flux.
