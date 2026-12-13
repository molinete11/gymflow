# Prueba de usabilidad — Semana 11

## Objetivo

Comprobar si una persona que no ha visto nunca GymFlow puede **reservar la clase de Spinning del martes** sin ayuda, y detectar dónde se pierde. La prueba se centra en el flujo Inicio → Calendario → Confirmación → Reserva hecha del prototipo.

## Participantes

| Campo | Valor |
| --- | --- |
| Perfil | Persona de 20 a 45 años, con habilidades digitales medias, que use el móvil cada día |
| Conocimiento previo de GymFlow | Ninguno |
| Número de participantes | 1 (prueba cruzada con un compañero) |
| Fecha y lugar | _Pendiente de rellenar_ |
| Consentimiento | Sí, oral. La sesión no se graba; solo se anotan éxito, tiempo y comentarios |

## Protocolo

1. Dar la bienvenida y explicar que **se prueba el prototipo, no a la persona**.
2. Pedir que piense en voz alta mientras navega.
3. Leer la tarea una sola vez: «**Apúntate a la clase de Spinning del martes**».
4. Observar sin ayudar. Si la persona se atasca más de 30 segundos, anotarlo y dejarla continuar.
5. Cronometrar desde que empieza hasta que aparece el mensaje de reserva hecha.
6. Pasar el cuestionario SUS y anotar un problema con su heurística de Nielsen.

## Tarea principal

| Campo | Resultado |
| --- | --- |
| Tarea | «Apúntate a la clase de Spinning del martes» |
| Éxito | _Pendiente: sí / no_ |
| Tiempo | _Pendiente: ____ segundos_ |
| Errores | _Pendiente: ____ clics erróneos / dudas_ |
| Ayuda recibida | _Pendiente: ninguna / ____ _ |
| Comentarios | _Pendiente_ |

## Cuestionario SUS

El usuario responde del 1 (nada de acuerdo) al 5 (totalmente de acuerdo).

| # | Afirmación | Respuesta |
| --- | --- | --- |
| 1 | Me gustaría usar esta aplicación con frecuencia. | _Pendiente_ |
| 2 | La encuentro innecesariamente complicada. | _Pendiente_ |
| 3 | Pienso que es fácil de usar. | _Pendiente_ |
| 4 | Creo que necesitaría ayuda técnica para usarla. | _Pendiente_ |
| 5 | Las funciones están bien integradas. | _Pendiente_ |
| 6 | Hay demasiadas inconsistencias. | _Pendiente_ |
| 7 | La mayoría de la gente aprendería a usarla muy rápido. | _Pendiente_ |
| 8 | La encuentro muy incómoda de usar. | _Pendiente_ |
| 9 | Me siento seguro usándola. | _Pendiente_ |
| 10 | Tengo que aprender muchas cosas antes de poder usarla. | _Pendiente_ |

**Cálculo:** (suma de las respuestas impares − 1) + (suma de 5 − respuestas pares) × 2,5.

| Resultado | Valor |
| --- | --- |
| Suma impares | _Pendiente_ |
| Suma pares | _Pendiente_ |
| Puntuación SUS | _Pendiente_ |

## Revisión heurística interna (hecha)

Mientras se preparaba el prototipo se ha hecho una revisión de las 10 heurísticas de Nielsen. Estos son los problemas que ya se han corregido en el prototipo y los que quedan por validar con la persona participante.

| # | Observación | Heurística | Decisión |
| --- | --- | --- | --- |
| 1 | Después de reservar, un simple cambio de color no es suficiente. | 1. Visibilidad del estado | Se ha añadido el mensaje «Reserva hecha: Spinning, martes a las 19:00» y el estado «Reservada» en la tarjeta |
| 2 | Una clase completa debe decirlo antes de pulsar el botón. | 5. Prevención de errores | La tarjeta muestra «Completa» con icono, texto y la opción de lista de espera; el botón de reserva no aparece |
| 3 | El botón «Reservar» del inicio llevaba al calendario sin explicar qué pasaría. | 4. Consistencia y estándares | El prototipo abre directamente el diálogo de confirmación, igual que el botón de la tarjeta |
| 4 | Cancelar una reserva no tenía confirmación. | 3. Control y libertad del usuario | El diálogo pide confirmación y el snackbar permite deshacer |
| 5 | El verde y el rojo no se pueden usar como únicos indicadores (persona con daltonismo). | 1. Visibilidad del estado / 1.4.1 | Todos los estados llevan icono y texto: «Reservada», «Completa», «Reserva hecha» |
| 6 | El mensaje de confirmación desaparecía demasiado rápido. | 1. Visibilidad del estado | El estado «Reservada» queda en la tarjeta aunque el snackbar desaparezca |
| 7 | El foco del teclado no se veía en el diálogo. | 2.4.7 Foco visible | Se ha definido un borde de 3 px y el foco se mueve al botón «Cancelar» al abrir el diálogo |

## Resultados de la sesión

_Rellenar después de la prueba con una persona real._

- **Éxito:** _pendiente_
- **Tiempo:** _pendiente_
- **SUS:** _pendiente_
- **Problema más grave:** _pendiente_
- **Heurística incumplida:** _pendiente_
- **Solución aplicada:** _pendiente_

## Conclusión

El prototipo cubre el flujo completo y da respuesta visible a cada acción. La sesión con la persona participante debe confirmar si la tarea se cumple en menos de 60 segundos y si el SUS queda por encima de 68. Si no es así, se priorizará el problema detectado y se volverá a probar el flujo.
