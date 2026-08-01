# Scorecard de oferta

**Cuándo se usa:** para armar una oferta desde cero o auditar una que ya existe y no cierra.
**La produce:** el subcomando `armar-o-auditar-oferta` (carga `00` + `04` + `05`; si hace falta profundizar
un tramo puntual, `08` construcción / `09` garantía / `10` escasez-urgencia-bonos / `11` naming).

---

## Parte 1 · Value Equation — las 4 variables

Puntuar cada variable **0** (ausente o deficiente) o **1** (optimizada). No promediar: la que dé 0 es la
restricción — se trabaja esa sola antes de tocar las demás (`05` §6).

| Variable | [ ] Puntaje 0/1 | Criterio de puntuación | Señal de que está floja (lo que dice el cliente) |
|---|---|---|---|
| **Dream Outcome ↑** | [ ] | ¿El resultado está en términos de estatus/salud/riqueza, hiperespecífico, no un beneficio funcional vago? | Compara precio contra la competencia; tasa de respuesta casi nula aunque sea gratis o barato |
| **Perceived Likelihood ↑** | [ ] | ¿Hay prueba social de calce (cliente similar, no genérico), trayectoria observable o garantía con fórmula If/Then/Or? | "Suena lindo pero no creo que funcione en mi nicho", "ya lo intenté antes y me quemé"; alto CTR con baja conversión |
| **Time Delay ↓** | [ ] | ¿Hay una victoria temprana diseñada dentro de los primeros 7-14 días (Time to Value), no solo el resultado final lejano? | Pide cancelar/reembolsar en los primeros 14-30 días; "prefiero empezar en 3 meses"; firmó y no sabe el próximo paso |
| **Effort & Sacrifice ↓** | [ ] | ¿El modelo de entrega está lo más cerca posible de DFY, con fricción de compra e implementación mínima? | "Es demasiado complicado", "no tengo tiempo para todo ese trabajo"; bajo consumo/finalización entre clientes activos |

**→ Acción según el resultado de la Parte 1:**
- **4/4 →** la Value Equation no es la restricción; el problema (si lo hay) está en mercado, precio o escasez/urgencia — revisar Parte 2.
- **Una sola en 0 →** esa es la restricción única. Se trabaja **solo esa** con sus palancas (`05` §1-4) antes de tocar el resto.
- **Dos o más en 0 →** lista divergente completa de obstáculos (`04` paso 2) antes de intentar arreglar nada suelto — el error común es parchar una variable mientras las otras siguen rotas.
- **Denominador (Time Delay + Effort) es casi siempre la palanca más rentable de tocar primero** (`05` §5): comprimir el "cuánto cuesta empezar/esperar" antes de inflar el numerador con más promesa.

---

## Parte 2 · Componentes del Grand Slam Offer — los 7 criterios de calificación

Puntuar cada uno **Sí / No**. Esto es checklist de calificación, no puntaje ponderado — **un solo "No" en
los criterios 1, 2 o 6 basta para que la oferta no cierre**, sin importar cuánto puntaje sume el resto.

| # | Criterio | [ ] Sí/No | Qué se pregunta |
|---|---|---|---|
| 1 | **Incomparabilidad** | [ ] | ¿El cliente puede googlear y compararla ítem por ítem con 5 competidores locales? Si puede, es commodity |
| 2 | **La decisión es "tu producto vs. nada"** | [ ] | ¿Compite en categoría de uno, o el cliente todavía está comparando contra una alternativa nombrable? |
| 3 | **Value Equation optimizada** | [ ] | Resultado de la Parte 1 — ¿4/4, o al menos sin ceros sin trabajar? |
| 4 | **Price to Value Discrepancy masiva** | [ ] | ¿El valor percibido de los componentes está muy por encima del precio? (molde: USD 4.351 de valor por USD 599 de precio) |
| 5 | **Autofinancia la adquisición** | [ ] | ¿Recupera CAC + costos de entrega en los primeros 30 días? (Client Financed Acquisition, → `15`) |
| 6 | **Reversión total del riesgo** | [ ] | ¿Tiene garantía con dientes y el "or what" explícito, o dice "garantizado" sin fórmula condicional? |
| 7 | **Test de sentirse tonto** | [ ] | "Make people an offer so good they would feel stupid saying no" — ¿un tercero, al leerla, reacciona así? |

**→ Acción según el resultado de la Parte 2:**
- **7/7 →** la oferta califica como Grand Slam. Pasar a escasez/urgencia/bonos/naming si todavía no están armados (`04` fase 2).
- **Falla el 1 o el 2 →** el problema es de **mercado**, no de oferta: revisar `07` (Starving Crowd > Offer Strength > Persuasion Skills) antes de seguir tocando el stack.
- **Falla el 4 →** volver al Trim & Stack (`04` paso 5, `08`): filtrar por alto valor percibido / bajo costo marginal, no agregar volumen (el error #2 de los 7 errores comunes: más contenido sube el denominador y destruye valor).
- **Falla el 5 →** revisar money model y estructura de cobro (`15`) antes de bajar precio — casi nunca el arreglo es descontar.
- **Falla el 6 →** ir a `checklist-de-garantia.md` de este mismo set de plantillas.

---

## Parte 3 · Veredicto y siguiente paso

**Restricción identificada (una sola, la que manda):**
`[ ]` ______________________________________________

**Primer movimiento concreto:**
`[ ]` ______________________________________________

**Si la restricción es de mercado (falla criterio 1 o 2 de la Parte 2):** no seguir tocando el stack — es
`mercado-y-nicho`, no `armar-o-auditar-oferta`, el subcomando que corresponde a partir de acá.
