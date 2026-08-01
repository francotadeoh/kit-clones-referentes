# 00 · Umbrales canónicos — fuente única de verdad numérica

**Capa 0 · Se carga SIEMPRE, en todos los subcomandos.** Escrito 2026-07-30 a partir de la reconciliación de
las 16 contradicciones numéricas que encontró la auditoría transversal de F1
(`_build/audit-log.md` §3, C-1 a C-16, + `_build/reconciliacion/`).
**Cerrado el 2026-07-30 con las consultas 34a / 34b / 35 a la fuente — ver §9 y el cierre final.**
**Auditado adversarialmente el mismo día contra los tres raws (§9 A-18): cinco cierres de más revertidos.**

**Por qué existe.** La auditoría encontró **los mismos umbrales con valores distintos en distintos extracts**:
el LTV:CAC de servicios aparecía con cuatro valores en cuatro archivos, Gym Launch con tres LTV y dos ratios,
el Delivery Cube con cinco y con seis dimensiones. Con eso el clon decía "escalá" y "frená" para el mismo
negocio según qué archivo cargara.

> **Ante cualquier discrepancia entre este archivo y otro extract, manda este archivo.**
> Si un extract da otro número, el extract está desactualizado: se cita el valor de acá y, si hace falta,
> se dice de dónde sale la discrepancia. Nunca se promedia, nunca se elige el más favorable.

**Grados de evidencia** (se usan en §9 y en las notas al pie de cada tabla):

- **[Q]** — cerrado **con cita textual** de la fuente. Es el grado fuerte: se puede usar como pase/no-pase.
- **[T]** — cerrado con **tabulación de la fuente sin cita textual** (NotebookLM devolvió el dato con
  atribución de pasaje pero sin la frase). Se usa como orientación y como objetivo de diseño; **nunca solo
  como pase/no-pase**.
- **[∅]** — **vacío declarado**: se preguntó a la fuente y la fuente no lo devuelve. No se completa.

---

## 1 · Tabla maestra — agrupada por decisión

### ¿Puedo escalar publicidad?

| Umbral | Para qué negocio | Decisión que dispara | De dónde sale |
|---|---|---|---|
| **Payback ≤ 30 días** (caja cobrada > CAC + COGS) | todos | habilita Client Financed Acquisition: es la condición 1 de 4 del gate | `16` §6 · `15` |
| Payback ≤ 7 días o ≤ 1 día | todos | el mismo capital publicitario rota **4 a 30 veces en el mes** → crecimiento exponencial | `16` §3 |
| **Payback > 30 días sin caja ni línea de crédito** | todos | **frenar**: acelerar pauta termina en quiebra por flujo de caja | `16` §6 |
| **LTV:CAC < 3:1** (o LTGP < CAC) | todos | **frenar**: cada cliente destruye capital | `16` · `26` · `22` · `35` |
| **CAC sube más rápido que los CPM** | todos | señal fina de **boca a boca negativo**: no es que el mercado esté caro, es que tu producto tiene mala fama → frenar y arreglar producto | `16` §6 |
| Colapso de capacidad (baja el tiempo de entrega o la satisfacción con más clientes) | todos | frenar: la restricción es de oferta, no de demanda | `16` · `21` |
| **Las 4 condiciones simultáneas cumplidas** | todos | **volcar todo el capital disponible** y subir presupuesto sin límite hasta chocar con la restricción operativa | `16` §6 |

### ¿Estoy cobrando bien?

| Umbral | Para qué negocio | Decisión que dispara | De dónde sale |
|---|---|---|---|
| **Close rate > 80%** | todos | **subir el precio 3× a 4×** | `16` · `22` |
| **+20% de precio cada 5 ventas** (regla 5-a-5-a-5) | todos, después del caso de estudio inicial de 10-20 personas | seguir subiendo hasta que **conversión × precio** empiece a caer | `06` · `26` |
| **Margen bruto de servicio ≥ 80%** | servicios | piso no negociable; es la condición 4 de 4 del gate. Ideal 85-90%+ | `06` · `16` · `22` |
| Margen bruto **30-40%** | producto físico / e-commerce | estándar de la categoría, no comparar contra el 80% de servicios | `16` |
| **Margen neto 20-30%+** | todos | negocio altamente rentable y vendible. **Es banda, no corte**: `06` da 20-40%+ para servicios optimizados y ninguna consulta lo auditó — ver §6 | `16` §3 · `06` |
| **Tier nuevo a 5×-10×** del actual | escalera de valor / upsells | crear el nivel de arriba y esperar que lo tome el **20%** | `15` · `26` |
| Prepago anual (*"pagá 10 y llevate 12"*) | recurrencia | esperar **15-20% de adopción** (1 de cada 5-7) | `26` |

### ¿Mi retención es sana?

| Umbral | Para qué negocio | Decisión que dispara | De dónde sale |
|---|---|---|---|
| **Churn mensual < 5%** | suscripción / recurrencia | clase mundial (20 meses de permanencia). Cumple la condición 3 del gate | `16` · `24` |
| **Churn mensual 5-10%** | suscripción / recurrencia | retención saludable. Cumple la condición 3 del gate | `16` · `24` |
| **Churn mensual 10-18%** | suscripción / recurrencia | **zona sin criterio en el material** — ver §6. No dispara el freno **y no habilita escalar** | — |
| Churn mensual 18-20% | comunidades y suscripciones de consumo | **benchmark, no decisión** (Skool promedia 20% churn / 80% retención) | `16` · `24` · `26` |
| **Churn mensual > 20%** ("balde roto") | todos | **pausar la expansión de pauta** y arreglar el producto antes de meter tráfico frío | `22` · `24` · `16` §6 |
| **Churn mensual > 30%** | todos | *churn factory*: el producto es deficiente → **parar la pauta ya + rediseñar el producto** | `16` §3 · `26` |
| Curva por cohorte: **>20% en meses 1-3 · ≈10% al día 90 · ≈2% desde el mes 6** | suscripción | lectura **diagnóstica**, no umbral: un churn agregado en 10-18% suele ser agujero de entrada (onboarding), no de base | `24` |

### ¿Este canal me cierra?

| Umbral | Para qué negocio | Decisión que dispara | De dónde sale |
|---|---|---|---|
| **Rule of 100: 100 contactos / 100 minutos de contenido / USD 100 por día, 100 días** | todos | **no medir resultados antes de los 100 días.** Es compromiso, no experimento | `19` · `26` |
| Cold email: **30% open · 10% reply · 3% engaged** | outbound en frío a lista relevante | piso operativo = **3% de leads enganchados sobre el total enviado** | `26` |
| Opt-in de lead magnet: **20-50%, a veces 60%** | tráfico calificado a landing | **debajo de 20-30% → rediseñar titular y propuesta de valor**, no comprar más tráfico | `26` |
| Warm outreach: **100 → 20 → 4 → 1** | contactos cálidos | **1 cliente cada 100 contactos**; con eso se dimensiona la lista antes de empezar | `12` · `26` |
| Creativos: **50 hooks por lote = 40 probados + 10 experimentales** · 80% del tiempo en los hooks | pauta y video corto | pico de CPA/CAC al duplicar presupuesto = **saturación de creativos**, no canal muerto | `19` · `26` |
| **Volantes: piso de prueba = 5.000 piezas** · ritmo sostenido del **mentor** = **5.000/día = 150.000/mes** | canal offline | **[Q]** con 300 no se aprende nada: *"you're not gonna know anything with 300… we test with 5,000 and then we do 5,000 a day"*. **Se citan los volúmenes, no un múltiplo** — el múltiplo no está cerrado (§3 y A-18) | `19` · `34b` |

⚠ **El 3% de cold email y el 3:1 de LTGP:CAC no son lo mismo** y el material los renderiza en la misma línea:
uno es tasa de canal, el otro es ratio de economía unitaria. Nunca mezclarlos.
⚠ **El material no da costos publicitarios absolutos** — ni CPM, ni CPC, ni CPL, ni presupuesto mínimo por
plataforma. El único monto absoluto es el **USD 100/día** de la Rule of 100. Si alguien pide "cuánto sale un
lead", se dice que no hay dato y se trabaja con tasas.

### ¿Cuánto le pago a un afiliado?

| Umbral | Para qué negocio | Decisión que dispara | De dónde sale |
|---|---|---|---|
| **Payout máximo = CAC máximo permitido = margen bruto ÷ ratio objetivo** | cualquier programa de afiliados | es **la fórmula**, no un número: primero se fija el ratio objetivo **por cantidad de humanos en el flujo** (§2), después sale el techo de pago | `13` · `35` |
| Escala de pago en efectivo en 3 niveles: **25% del CAC** al firmar · **50%** en la primera activación · **100%** al sostener **5 ventas mensuales** | afiliados | pagar por hito, nunca todo por adelantado | `13` |
| **"Sell 3 Get It Free"** — sostener 3 → beneficio gratis | clientes (boca a boca) **o** afiliados (ver §5) | son **dos incentivos distintos**: hay que decir cuál se está usando | `13` · `20` · `35` |

⚠ **La aritmética del ejemplo de `13` no cierra:** producto de USD 200 con USD 40 de costo = USD 160 de margen
bruto; el texto dice "a 3:1 el CAC máximo es USD 40", pero **160/40 = 4:1**. Usar la **fórmula**, no el
ejemplo. Y el 3:1 de ese pasaje **no es un umbral de producto físico**: es el ratio de entrega 100%
automatizada aplicado sin declararlo.

### ¿En qué etapa está este negocio?

Ver §5 — **el Roadmap tiene dos ejes** (facturación y tamaño de equipo) y hay que preguntar los dos.

---

## 2 · La escala de LTV:CAC (LTGP:CAC) — bien construida

No son valores en conflicto: es **una escala monótona donde cada nivel responde a una decisión distinta**, y
los extracts `06`/`12`/`15` la recortaron en puntos distintos.

**El criterio que ordena la escala no es el rubro, es cuántas personas tocan el flujo.** Raw `35` §5 lo dice
con la escala completa: el umbral sube con la cantidad de **humanos en el flujo** — las tres funciones son
**atraer (pauta) → convertir (venta) → entregar (servicio)**, y cada una que hace una persona en vez de un
sistema empuja el ratio un escalón. "Servicios" no es una categoría con un número: es un negocio con dos o
tres humanos adentro.

| LTGP:CAC | Qué es (humanos en el flujo) | Decisión que dispara |
|---|---|---|
| **< 1:1** | pierde plata con cada cliente nuevo | el modelo está roto; no hay decisión de pauta que discutir |
| **< 3:1** | negocio frágil, cualquiera sea su forma. **El 100% de las empresas que llegan a Acquisition.com y no pueden escalar están acá** | **frenar la pauta y arreglar el modelo.** No hay margen para absorber ineficiencias ni suba de CAC |
| **3:1** | **cero humanos**: atracción, conversión y entrega 100% automatizadas (SaaS, digital, e-commerce automatizado) | mínimo para validar y empezar a escalar. **La regla de 3:1 de Silicon Valley solo vale si no hay humanos en la entrega ni en la venta** |
| **6:1** | **un humano** en una de las tres funciones | piso para amortiguar la ineficiencia de un empleado. Es el "punto dulce básico" |
| **9:1** | **dos humanos** (ej. vendedor + entrega humana) | colchón para rotación de personal y llamadas perdidas |
| **12:1 a 15:1** | **tres humanos** (setter + closer + entrega/coaching): el servicio intensivo en mano de obra típico — agencias, clínicas, consultoría | **piso para escalar un servicio sin quedarse sin caja.** Absorbe la caída de efectividad al meter gente nueva |
| **20:1 a 30:1+** | agencias y consultoras con equipo comercial propio, ya escalando | zona para **escalar agresivo**: aguanta audiencias frías donde el CAC sube |
| **30:1 a 100:1+** | *"infinite money glitch"* / arbitraje masivo (oferta Grand Slam + cobro ≤30 días + boca a boca alto) | volcar todo el capital disponible a pauta |

**Grado de evidencia de esta escala.** El **único** extremo **[Q]** es el piso: **<3:1 / 3:1**, con cita
textual en `26`:370 (*"rule of thumb is that you want have at least 3 to one on LTV to CAC"*) y tabulación
concordante en `16`:157-161.
**El tramo 30:1-100:1+ pasa a [T]** (corregido en la auditoría adversarial del 2026-07-30, A-18): la única
frase que se le atribuía — *"…above 30 to 1"*, raw `26`:400 — **no enuncia ningún umbral general**. Es la cola
truncada del relato de Gym Launch, y `34a` mostró que ese pasaje dice *"It didn't stay 100 to 1… somewhere in
the area of 30-ish to 1"*: describe el ratio de **una** empresa en **un** momento — justo el que este archivo
prohíbe usar como benchmark (§4). En raw `35` esa fila llega **tabulada**, igual que los peldaños intermedios.
Los peldaños intermedios — **6:1, 9:1, 12:1-15:1, 20:1-30:1** — son también **[T]**: raw `35` los devuelve
tabulados con atribución de pasaje por peldaño
(*"How I Would Build a Business in 2026"*, *"The Mathematics of Business, Explained"*, *"I Just Learned This
After 14 Years"*) pero **sin la frase textual**, aunque la pregunta la pedía. Corrobora la **forma** de escala
la cita elidida de raw `26`:389 — *"I want to now have six to one… 20 to 1 or more"* — cuyos puntos
suspensivos se explican exactamente si lo que había en el medio era una enumeración de peldaños.
**Consecuencia operativa:** los peldaños intermedios **y el tramo 30:1-100:1+** se usan como **objetivo de
diseño y como disparador de alerta**, no como pase/no-pase suelto. El único corte duro sigue siendo
**< 3:1 = frenar**.

**Correcciones que salen de esta escala:**

- **30:1+ NO es un mínimo para servicios.** `06` lo redacta como "exige un ratio mínimo de 10:1, 20:1 o 30:1+":
  eso es la escala leída como tres mínimos alternativos. Ganan `16` + `26` + `35`, que separan los peldaños del
  arbitraje.
- **El "infinite money glitch" arranca en 30:1, no en 10:1.** `22` lo pone en "10:1 a 30:1+" porque comprime la
  escala en una tabla de tres filas de checklist de auditoría; `16`:173, `26`:392 y `35` le dan **fila propia**
  — los tres **tabulados, sin cita textual del umbral** (por eso el tramo es **[T]**, no [Q]: ver el bloque de
  grados de evidencia de arriba y A-18). Consecuencia práctica: **con 12:1 un servicio con tres humanos está recién en su
  piso, no en "volcá todo el capital"**. Prohibido usar la banda de `22`.
- **10:1 no es un peldaño de la escala.** Raw `35` enumera 3 · 6 · 9 · 12-15 · 20-30 · 30-100 y **el 10:1 no
  aparece en ninguna fila**. Precisión necesaria: **el 10:1 sí aparece en otros renders** — `16`:161 y `26`:389
  traen una fila "10:1 a 20:1+ requerido para servicios B2B", y `22` una banda "10:1 a 30:1+". Lo que dice este
  archivo es que **esas filas son compresiones de la escala**, no un peldaño propio, y que manda la enumeración
  de `35`. Si un extract muestra 10:1, es eso.
  El viejo debate "¿el piso de servicios es 6:1 o 10:1?" estaba mal planteado: el
  6:1 es el peldaño de **un** humano, y un servicio con tres humanos no tiene piso en 6 ni en 10, sino en
  **12:1-15:1**.
- **El 100:1 de Gym Launch no es un benchmark replicable** — ver §3 y §9 A-1: Hormozi lo llama "LTV:CAC" en
  primera persona, pero la cuenta que da al lado es agregada a nivel empresa y él mismo la atribuye al boca a
  boca. El número estabilizado de esa empresa es **~30:1**.
- **El 3:1 de `13` (afiliados) no es un umbral**: es aritmética ilustrativa del techo de pago.

### El ratio solo NUNCA decide

> **El gate de escalar son 4 condiciones SIMULTÁNEAS.** Si falla una, la respuesta es arreglar, no escalar.

1. **CFA cumplido:** caja cobrada en ≤30 días **>** CAC + COGS.
2. **LTGP:CAC ≥ el peldaño que le corresponde por humanos en el flujo:** 3:1 (cero) · 6:1 (uno) · 9:1 (dos) ·
   12:1-15:1 (tres). Contar los humanos **antes** de mirar el número.
   ⚠ **Los peldaños arriba de 3:1 son [T]** (tabulados, sin cita): quedar por debajo de uno es **alerta de
   diseño con nombre y palanca**, no una reprobación automática. **El único de los cuatro que reprueba solo es
   el <3:1.** Con 7:1 y dos humanos se dice "estás abajo de tu peldaño de 9:1 y estas son las dos palancas",
   no "no escales".
3. **Churn mensual < 5-10%**, con buena retención al mes 12.
4. **Margen bruto de servicio ≥ 80%.**

Ejemplo de uso obligado: **un negocio a 7:1 no está aprobado ni reprobado hasta saber cuántas personas tocan
el flujo.** Con un solo humano (entrega personal, todo lo demás automatizado) está por encima de su peldaño de
6:1 y puede escalar si cumple las otras tres. Con dos humanos (vendedor + entrega) está **por debajo** de 9:1.
Con tres, está a la mitad de su piso de 12:1. **El mismo 7:1 es tres diagnósticos distintos.** Y de ahí salen
las dos únicas palancas: **subir el LTGP o sacar un humano del flujo** — no "conseguir leads más baratos".

---

## 3 · Cifras canónicas de los casos de referencia

### Gym Launch — la serie mensual (autoridad: raw `34a`, tabla de procesador mes a mes)

La fuente tiene **una serie de 13 filas mensuales con centavos**, del arranque a la primera vez que cruza el
millón y medio. Es la evidencia más dura que hay sobre esta empresa y **manda sobre cualquier recuerdo
narrativo**.

| Fila | Cifra mensual | Nota |
|---|---|---|
| **1** | **USD 100.117,31** | *"collected $100,117"* — cubrió la deuda de la tarjeta publicitaria |
| **2** | USD 177.399,73 | |
| **3** | USD 164.122,08 | **baja respecto de la fila 2**: la serie no es monótona |
| **4** | USD 187.421,25 | |
| **5** | USD 242.973,00 | |
| **6** | USD 215.962,00 | **segunda baja** |
| **7** | USD 293.467,98 | |
| **8** | USD 360.371,63 | |
| **9** | **USD 476.584,29** | **acá están los "USD 476.000"** — ver §9 A-2 |
| **10** | USD 773.024,31 | |
| **11** | USD 1.060.023,31 | primer mes arriba del millón |
| **12** | USD 1.264.561,31 | |
| **13** | **USD 1.504.802,81** | *"Classic Upsell + Continuity Bonus + Payment Plan Downsell took me to ~$1,500,000 per month"* — el Classic Upsell es el que `15`/`25` llaman **"Gym Lords"** |
| **Suma de las 13 filas** | **USD 6.820.831,01** | **= exactamente** el total declarado del primer año (*"We finished that first year at $6,820,000 in revenue"*) |

**Control aritmético (obligatorio de conocer):** las 13 filas suman **al centavo** el total del "primer año".
Doce filas suman USD 5.316.028,20. Es decir: **el "primer año" declarado incluye trece meses**, o las
etiquetas de mes calendario que trae el raw (Ene 2017 → Ene 2018) están corridas en uno. **Por eso la serie se
cita por número ordinal de mes y nunca con el nombre del mes calendario.**
Corolario del mismo control: la fila 6 pertenece a la serie de **facturación**, aunque el raw le pegue al lado
la frase *"we made $215,000 in profit"* — si fuera utilidad, la suma no cerraría. **No citar la fila 6 como
utilidad.**

**Hitos posteriores, sobre el mismo eje de meses:**

| Momento | Cifra |
|---|---|
| **Mes 14** | **USD 2.300.000/mes** — *"Menu Upsells + Feature Downsells took me to $2,300,000 per month. All within 14 months."* (×12 = ritmo anualizado de USD 27,6 M) |
| **Mes 18** | **USD 28.000.000/año** de ritmo — *"In my first 18 months in business, we went from $500k/year to $28,000,000/yr off of less than $1M in ad spend."* |
| **Mes 20** | **USD 4.400.000/mes** integrando Prestige Labs |
| **Año 2 calendario** | **USD 25.900.000** de facturación con **USD 17.000.000** de utilidad neta |

**Los tres marcadores (14, 18, 20) son puntos del mismo eje, no ventanas rivales.** El "14 meses" y el
"18 meses" no se contradicen: uno marca cuándo llegó a 2,3 M/mes y el otro cuándo el ritmo anual llegó a 28 M.
Del año 2 hay dos renders: el preciso (**25,9 M de facturación / 17 M de utilidad**) y el informal del video
(*"around 16 million in ebitda… 26 million topline"*). **Se cita el preciso.**

### Gym Launch — economía unitaria

| Dato | Cifra canónica | Grado |
|---|---|---|
| LTV (LTGP por cliente) **antes** de forzar la primera victoria en 7 días | **USD 17.000** | **[Q]** |
| LTV **después** (*"their LTGP tripled"*) | **USD 50.000** | **[Q]** |
| Disparador del salto | **el gimnasio corrió pauta y consiguió una venta dentro de los primeros 7 días** — *"If a gym owner ran paid ads and made a sale in the first seven days, their LTGP tripled"* | **[Q]** |
| Cifra que se usa para el ratio | **> USD 45.000** — *"Our LTV is north of $45,000."* | **[Q]** |
| LTV de los competidores | **USD 6.000 a 8.000** — *"The average Gym Launch competitor has an LTV of around $6000-$8000."* | **[Q]** — corrige el "USD 6.000" pelado del canónico previo |
| CAC | **USD 1.200 a 1.500** | **[∅ parcial]** — **una sola fuente** (`06`:98, sin cita textual). Raw `34a`, preguntado de frente por el CAC, **no devolvió ninguna cifra de CAC**: solo pauta agregada (USD 100.000 el primer año, menos de USD 1 M en 18 meses). Usar con la aclaración de que es aproximado |
| **Ratio estabilizado** | **~30:1** — *"It didn't stay 100 to 1… over time it ended up being somewhere in the area of 30-ish to 1"* | **[Q]** — ahora es cita directa, ya no una división nuestra |
| **Ratio del primer año / primeros 18 meses** | **100:1**, con las tres capas: él lo llama LTV:CAC, la cuenta es **USD 100.000 de pauta → USD 10 M de ventas** a nivel empresa, y él mismo aclara *"a lot of that was from word of mouth"* | **[Q]** — ver §9 A-1 |

Frase segura para el clon: *"Gym Launch se estabilizó cerca de 30:1 — un LTV arriba de USD 45.000 contra un
CAC del orden de USD 1.200-1.500, cuando sus competidores tenían un LTV de 6.000 a 8.000. Ese LTV no fue
siempre así: era de USD 17.000 hasta que forzaron la primera venta del cliente dentro de los 7 días. El primer
año el retorno fue 100:1, pero él mismo aclara que buena parte venía del boca a boca y que no se sostuvo."*

### 6-Week Challenge — un solo producto, **seis** renders de precio

| Precio | Qué es | Cuándo citarlo |
|---|---|---|
| **USD 39** | promoción en un **sitio de descuentos** cuando arrancaba su primer gimnasio y estaba al borde de quebrar — *"I have a $39 six-week special on a discount site."* | el momento cero absoluto; sirve para mostrar de dónde partió el precio |
| **USD 299** | precio del **primer anuncio pagado** del gimnasio de Sam — *"I sold 19 people at $299 each."* (USD 1.000 de pauta → 19 × 299 = **USD 5.681**, que la fuente redondea a **≈5.700**, ROAS 5,7:1 — `12`:475; **no lo devolvió `34b`**) | **solo dentro de ese caso** |
| **USD 500** | el **depósito reembolsable estándar** (Win Your Money Back) en United Fitness y Gym Launch — *"They only had to put down $500 to 'reserve' their date, which I made refundable"* · *"I'd have 15 people… i'd sell them for five or 600 bucks… let's just use 500 as simple math"* | cuando se explica la mecánica del depósito o se hace la cuenta simple |
| **USD 600** | la **variante de mayor valor** del mismo desafío reembolsable — *"A $600 fitness program where members could win their money back—if they hit a goal"* · *"we would get $600 upfront day one"*. En contexto de money model: 600 devueltos como crédito de USD 50/mes × 12, y fee de cancelación de exactamente USD 600 | mecánica de oferta y de continuidad |
| **USD 599** | el mismo precio estándar en contexto de **stack de valor** (pila de USD 4.351 por USD 599) | discrepancia valor/precio. **No corroborado por `34b`** (ver §9 A-14) |
| **USD 2.400 a 5.200** | la misma pila comercializada en los **gimnasios licenciados** ya optimizados | no es el precio del challenge base. **No corroborado por `34b`** |

**El precio estándar es una banda, no un número: USD 500-600.** Él mismo dice *"five or 600 bucks"* y redondea
a 500 para hacer la cuenta. Si hace falta **un** precio: **USD 600** como variante de mayor valor, o **USD 500**
si se está haciendo aritmética. Ojo: los licenciados cobraban **más**, no menos.

### Otros casos

| Caso | Cifra canónica | Nota |
|---|---|---|
| Lanzamiento de libro (récord mundial) | **USD 106 millones en 72 horas** — *"Nine weeks ago just did $106 million in sales alone making the Guinness fastest selling non-fiction book of all time. We doubled the formal record."* | **[Q]**. Convive con *"generated over $105 million in book sales within 72 hours"* (raw `25`): son **dos renders del propio autor**, no un error de transcripción. Blindaje para hablar sin precisión: "más de USD 105 M". **De qué libro fue: sigue sin cerrar** (ver §9 A-13) |
| El socio de las empresas | **55 empresas, cerró 54, el negocio se multiplicó por 5** | cuando el conteo no es el punto: "un socio con más de 50 empresas: cerró todas menos una" |
| Volantes | **300 volantes EN TOTAL**, cero clientes (el "cero clientes" sale de `19`:162, no de `34b`). El mentor **testea con 5.000** y después reparte **5.000/día = 150.000/mes** | **[Q]** para los tres volúmenes (300 · 5.000 · 5.000/día), confirmados por `34b`. El 5.000 de prueba es dato nuevo y es el que convierte el caso en umbral usable. **El múltiplo NO está cerrado [∅]:** `19`:165 lo rinde como **1/1500**, la división directa contra 150.000/mes da **1/500**, y ninguna de las tres consultas nuevas devolvió múltiplo alguno → **no se cita un múltiplo** (A-18) |
| Máquina de contenido de Acquisition.com | **35.000 piezas en 40 meses** con **USD 4 M invertidos** → **7,8 M de seguidores**, **+2.000 M de impresiones orgánicas** y **+30.000 solicitudes de negocios calificados** | los USD 4 M son el **input** y las 30.000 solicitudes el **output** del mismo caso: siempre la cadena completa |
| Liposucción vs. bootcamp | **USD 25.000** (lipo con abdominoplastia) contra **USD 100/mes** (bootcamp), mismo Dream Outcome. El múltiplo que da el material es **10× a 100×** — *"you have to spend an hour arm-wrestling a client to give over 1/10th to 1/100th of the amount of money they pay for surgery"* | **[Q]**. **Se cita la banda del material, no nuestra división** (ver §9 A-12) |
| Garantía agresiva | **130% de ventas con reembolsos de 5% → 10%** = **1,23× la plata** | +23% directo al resultado: mantener la agresiva |
| Feature downsell de la garantía | **el material NO da el monto de la rebaja.** Lo que sí da es el efecto: de 100 llamadas compraban 25; con el downsell **35 compran lo principal y 40 toman el downsell** (75 de 100) — *"if 100 people got on a call, 25 bought. Now, 35 people buy the main thing and 40 take the downsell"* | **[Q]** confirmado por `34b`: se cita el caso **por su efecto en conversión**, nunca por una cifra de rebaja |

### NO CITAR de estos casos

| Cifra descartada | Motivo |
|---|---|
| "Gym Launch sostuvo **100:1**" | fue el pico del primer año / primeros 18 meses, con boca a boca haciendo el trabajo. Él mismo dice que **no se sostuvo**: quedó en ~30:1. Nunca como benchmark replicable |
| **"476.000/mes en el mes 3"** | **falso**: los 476.584,29 son la **fila 9** de la serie. El "in three months" del material se cuenta desde el lanzamiento de la Decoy Offer, cuyo cero el material no fija (§9 A-2) |
| "**USD 476.000/mes → 2,3 M/mes en 14 meses**" como una ventana de 14 meses | los 476.000 son la fila 9 y los 2,3 M el mes 14: la ventana real entre esos dos puntos es de **5 meses**, no 14 |
| **USD 500.000/año** metido en la misma serie que las filas mensuales | la fila 1 ya factura USD 100.117 (≈1,2 M anualizado): **el 500 k/año no puede ser el mes cero de esa serie**. Citable solo como la frase del material con su marco ("de 500 k/año a 28 M/año en 18 meses, con menos de USD 1 M de pauta"), **nunca en aritmética con las filas mensuales** |
| **56 empresas** | render sin conteo de cierres ni resultado. Si se cita el video que lo dice, aclarar que ahí lo redondea |
| **300 volantes en un día** | el material dice **300 en total**, y "en un día" borra el contraste de volumen contra los 5.000 de prueba |
| **250×** en la comparación de liposucción | es **nuestra** división (25.000 ÷ 100 de un mes) y **excede la banda que declara el propio material** (10×-100×). Se cita la banda o el par de precios |
| "**≈350 piezas por semana**" presentado como promedio | 35.000 en 40 meses da ≈875/mes ≈ 200/semana. El 350 es ritmo de publicación declarado, no promedio derivable |
| **USD 2.000** o **USD 400** de rebaja en el feature downsell de la garantía | **el material no tiene esa cifra**: preguntado de frente, devuelve el mecanismo y las tasas de conversión, y dice explícitamente que omite el monto (§9 A-11) |
| La fila 6 de la serie (**USD 215.962**) presentada como **utilidad** | el control de la suma la ubica en la serie de facturación |
| Los nombres de mes calendario pegados a la serie (Ene 2017 → Ene 2018) | 13 filas no entran en un año calendario: las etiquetas están corridas. Usar número ordinal de mes |

---

## 4 · Números NO citables — lista negra con la alternativa

| Prohibido | Por qué | Qué se dice en su lugar |
|---|---|---|
| "el mínimo de LTV:CAC para servicios es **10:1**" | **10:1 no es un peldaño de la escala**: raw `35` enumera 3 · 6 · 9 · 12-15 · 20-30 · 30-100 | el peldaño **por humanos en el flujo**: 12:1-15:1 para el servicio típico de tres humanos |
| "el mínimo para servicios es **6:1**" | 6:1 es el peldaño de **un** humano, no el de un servicio con equipo | idem |
| "el piso de servicios es la banda **6:1-10:1**" | era la formulación provisoria mientras la fuente estaba elidida; **queda derogada** | 12:1-15:1 (tres humanos) · 9:1 (dos) · 6:1 (uno) |
| *infinite money glitch* **desde 10:1** | banda comprimida de `22`; contradice a `16` + `26` + `35` | **30:1 a 100:1+** |
| "servicios exigen **30:1+**" | es la escala leída como tres mínimos alternativos | 12:1-15:1 de piso; 20:1-30:1 para escalar agresivo |
| **3:1** como umbral de producto físico (payout de afiliados) | es el ratio de entrega 100% automatizada aplicado sin declararlo, y la cuenta da 4:1 | la **fórmula**: payout máximo = margen bruto ÷ ratio objetivo por humanos en el flujo |
| **USD 2.000 / USD 400** de rebaja por quitar la garantía | **el material no da el monto** (confirmado preguntando de frente) | el caso **por su efecto**: de 25 compradores cada 100 llamadas a **35 + 40 = 75**, sin descontar el producto principal. Y el cierre: al entender qué perdían, la mayoría prefería pagar completo con garantía |
| **250×** liposucción | excede la banda del propio material | **10× a 100×** (textual), o el par 25.000 vs. 100/mes con la base explícita |
| **56** empresas | sin aritmética ni resultado | **55, cerró 54, ×5** |
| **300 volantes en un día** | el material dice 300 **en total** | **300 en total**, contra un piso de prueba de **5.000** |
| **"1/500 del volumen"** (o **"1/1500"**) como múltiplo cerrado | el 1/500 es **nuestra** división y el propio `19`:165 rinde **1/1500**: dos múltiplos incompatibles y ninguna consulta nueva devolvió uno | los **volúmenes** desnudos: 300 repartidos contra 5.000 de prueba y 5.000/día (150.000/mes) |
| "**orden estricto** MORE → BETTER → NEW" | el material lo presenta como **ciclo**, no como fila india | ver §5 |
| "el Delivery Cube tiene **5 dimensiones** (más un test)" | la sexta ES una dimensión, dibujada dentro del cubo y numerada como ítem 6 | **seis dimensiones** |
| "el peor caso de la oferta es **crédito, no devolución**" | falso en las tres variantes | en las variantes con garantía, el peor caso es **reembolso en efectivo** + te quedás con lo entregado. Existe una tercera variante **sin garantía monetaria** (§5) |
| **USD 10 M / USD 20 M** del diagrama Current State → Desired State | placeholders ilustrativos | no citarlos |
| **USD 540.000** (caso de auditoría) | cifra ilegible en el raw | no citarla |
| Cualquier **CPM / CPC / CPL / presupuesto mínimo** | el material no los da | trabajar con tasas + el USD 100/día de la Rule of 100 |

**Prohibiciones LEVANTADAS el 2026-07-30** (estaban acá y salieron con evidencia; ver §9):
**USD 106 M del lanzamiento** (A-13) y **100× de liposucción** (A-12). El motivo por el que estaban
prohibidas era, en los dos casos, **incorrecto**.

---

## 5 · Definiciones canónicas de los frameworks que tenían dos versiones

### Delivery Cube — **SEIS dimensiones** (cerrado con cita, raw `35`)

También llamado *Product Delivery Cheat Codes*, en *$100M Offers* cap. 10 (Trim & Stack). La sexta **está
dibujada dentro del diagrama del cubo** (el recuadro inferior derecho) y **figura numerada como ítem 6** en la
lista de cheat codes. No es un test posterior.

| # | Nombre en inglés | Qué recorre |
|---|---|---|
| 1 | **Level of personal attention** (1-1, Sm Gr, 1-Many) | 1-a-1 / grupo chico / 1-a-muchos |
| 2 | **Level of effort expected** (DIY, DWY, DFY) | lo hace él / lo hacen juntos / se lo hacés |
| 3 | **Support** — environment or medium for live support | en persona / teléfono / email / SMS / Zoom / chat |
| 4 | **Consumption** — format for recorded content | audio / video / escrito / en vivo |
| 5 | **Speed & Convenience** — response speed & availability | 24/7 · 9 a 5 · lunes a viernes · respuesta en 5 min, 1 h o 24 h |
| 6 | **10x & 1/10th Test** (stretch test) | *"If my customers paid me 10x my price (or $100,000) what would I provide? If they paid me 1/10th the price and I had to make my product more valuable than it already is, how would I do that?… Stretch your mind in either direction and you'll come up with widely different solutions."* |

**Prohibido decir "cinco dimensiones más un test".**

### More / Better / New — **es un CICLO, y NEW va último SIEMPRE**

La fuente (raw `35`, corroborando a `19`) lo presenta así:

1. **MORE hasta que aparezca la restricción.** Se empuja volumen de lo que ya funciona hasta que el canal "se
   rompe" o aparece un cuello de botella.
2. **Se congela el volumen y se hace BETTER** sobre esa restricción.
3. **Se vuelve a MORE.** More y Better se retroalimentan; no son dos etapas que se recorren una sola vez.
4. **NEW recién cuando los dos se agotaron.** Esto no se invierte nunca.

**Cuándo se sale de MORE — el criterio operativo:** cuando el **retorno sobre el esfuerzo de optimizar
(Better) supera el retorno de agregar una unidad incremental de volumen (More)**. En números del negocio:
1→2 vendedores = +100% de capacidad → gana MORE; 10→11 vendedores = +10% contra +20-25% de productividad de
todo el equipo → gana BETTER. **Señales de agotamiento de MORE:** pico de CPA/CAC al duplicar presupuesto
(saturación de creativos) y tope algorítmico del feed.

**Cuándo se invierte a BETTER → MORE → NEW:** cuando el negocio **está escalando ineficiencias o tiene
procesos rotos** — arreglar lo existente es menos riesgoso que inyectar volumen sobre algo que pierde plata.
Es un criterio **cualitativo, de estado del negocio**, no un corte de facturación.

| Situación | Orden |
|---|---|
| Negocio sano, canal sin saturar | **MORE → BETTER → NEW** (y volver a MORE) |
| Negocio con procesos rotos o ineficiencias que se multiplicarían con volumen | **BETTER → MORE → NEW** |
| Beneficio anual **> USD 1.000.000** | mnemotecnia de "negocio más grande" para el mismo caso de arriba — **[∅] no confirmado**: preguntado de frente si hay un umbral numérico para invertir el orden, raw `35` **no devolvió el millón**, devolvió el criterio cualitativo. Se puede usar como regla de dedo, **nunca como número medido** |

### "Sell 3 Get It Free" — **dos incentivos distintos; el clon dice cuál usa**

| Versión | Quién | Qué gana | Disparador | Grado |
|---|---|---|---|---|
| **(A) Cliente / boca a boca** (lead getter 1) | el cliente | **su propio servicio 100% gratis** | **traer y MANTENER 3 referidos activos pagando** — *"bring in 3 friends who stay active, and as long as they're active, your membership is on us"* | **[Q]** cerrado por raw `35` |
| **(B) Afiliado / colaborador** (lead getter 4, caso Prestige Labs) | el afiliado | **USD 200 en producto gratis a elección** | **sostener 3** — el material lo renderiza como "vender al menos 3 paquetes al mes" **y** como "mantener 3 clientes activos" | **[∅]** sigue abierto: raw `35` responde por la versión (A) y no toca Prestige Labs |

- **La duración quedó cerrada:** el beneficio dura **mientras se sostenga la condición**. Si uno de los tres
  cancela, el cliente baja a dos y **vuelve a pagar su cuota** hasta reemplazarlo. La mecánica genérica del
  material es *"you credit or waive fees as long as they sustain a level of performance"*.
- **"De por vida" y "de forma continua" no se contradicen:** "vitalicio" describe la duración del **beneficio**,
  "de forma continua" describe la **condición de elegibilidad**. Fórmula segura: *"el beneficio se sostiene
  mientras se sostenga la condición"*; "vitalicio" solo con atribución explícita a Prestige Labs.
- En (B) se sigue diciendo **"sostener 3 (ventas mensuales o clientes activos, según la versión del
  material)"** y nunca se fija una sola de las dos como la letra del incentivo.
- **El nivel 3 de la escala de pago en efectivo se gatilla con 5 ventas mensuales, no con 3.** Cinco es la
  escala de cash; tres es el bono en producto. No mezclarlos.
- Resultado del caso (B): activó **más de 5.000 afiliados** y convirtió a cada dueño de gimnasio en "atleta
  patrocinado", sin desembolso de caja.

### Cierre best-case / worst-case — **TRES variantes, no dos**

| Variante | Best case | Worst case | Grado |
|---|---|---|---|
| **(A) Fitness / 6-Week Challenge** (*$100M Offers* cap. 15, archivo `09`) | conseguís el resultado **y te acreditamos toda tu plata** para seguir hacia el objetivo de largo plazo (el crédito está en el MEJOR caso: es el rollover a continuidad) | me decís que soy un desastre, **te firmo un cheque** y te quedás con seis semanas de entrenamiento gratis | **[Q]** |
| **(A′) Fitness, render de video** (*How to Start a Business From Nothing*, raw `35`) | **cambiás tu vida para siempre**, te ponés en forma, encontrás una comunidad y te quedás con eso de por vida — **sin mención de crédito** | entrenás 6 semanas prácticamente gratis, me decís que apesto y **te devuelvo tu dinero** | **[T]** (raw `35` prometió el guion textual en inglés y devolvió solo la traducción) |
| **(B) B2B / coaching de negocios** (archivo `18` §6 D · *The Ultimate Sales Training*, raw `35`) | seguís el sistema, llegás al objetivo y **transformás tu negocio en 12 meses** | lo probás, lo odiás, **te devolvemos el 100% de tu dinero** y te quedaste con todo el coaching gratis del camino | **[T]** |
| **(C) Sin garantía monetaria** (*Sales Was Hard Until I Understood These 9 Concepts*, raw `35`) | **cambiás tu vida para siempre** | **seguís exactamente en la posición en la que estabas, que ya te resultaba aceptable.** Cierra con: *"¿sentís que es una apuesta que estás dispuesto a hacer?"* | **[T]** |

Estructura común: dos escenarios + ninguno de los dos te deja peor + **el único riesgo es no hacer nada**.
**Corrección al canónico previo:** el peor caso **no es siempre** reembolso en efectivo — la variante (C) no
tiene devolución porque no tiene garantía; su peor caso es el statu quo. Lo que **sí** es siempre cierto:
**cuando hay garantía, el peor caso es plata de vuelta en efectivo**, nunca crédito. El store credit existe
como otra opción de garantía condicional, pero **en el guion del best/worst case se promete la devolución**
(*"I give you your money back"*). Nunca presentar (A) como "no devolvemos plata, damos crédito".
La acreditación del mejor caso aparece **solo en el render del libro (A)**; el render de video (A′) no la trae.

### $100M Scaling Roadmap — **un mapa, DOS ejes**

`22` lo indexa por **facturación**, `21` por **tamaño de equipo**. No son dos mapas rivales: son dos ejes del
mismo mapa, y las etapas nombradas y numeradas salen de `21`. **Ninguna de las tres consultas nuevas tocó el
Roadmap: esta sección queda como estaba.**

| Etapa | Equipo (`21`) | Facturación (`22`) | Restricción dominante |
|---|---|---|---|
| **1 · Treadmill** | 0-1 (solopreneur) | USD 0-100k | tiempo del fundador + falta de prospección/promoción |
| **2 · (sin nombre)** | — | — | **hueco declarado**: el material la numera pero no la nombra |
| **3 · Stabilize** | 1-4 empleados | (cae en la banda USD 100k-1M: **validar un canal de adquisición confiable**) | ciclo de conversión de caja + tiempo perdido con leads no calificados |
| **4 · Prioritize** | 5-9 empleados | USD 1M-3M | avatar y producto: vender a demasiados tipos de cliente |
| **5 · Productize** | 10-19 empleados | (banda USD 3M-10M) | LTV bajo / falsa continuidad: se van por falta de oferta trasera |
| **6 · Specialize** | 20-49 empleados | (banda USD 3M-10M) | caída de eficiencia de ventas + límite de la red personal para contratar |
| **7 · Optimize/Scale** | 50+ empleados | (arriba de USD 10M, sin banda numerada) | talento ejecutivo (C-suite) y función financiera avanzada |

**Reglas de uso:**
- **Productize y Specialize son etapas SEPARADAS.** `22` las fusiona solo porque la banda de facturación
  USD 3M-10M abarca las dos; `21` les da headcount y restricción distintos. Gana `21`.
- **El único punto donde los dos ejes coinciden explícitamente es Prioritize (5-9 empleados = USD 1M-3M).**
- **Preguntar facturación Y headcount.** Si dan etapas distintas, **decirlo en vez de forzar la etapa**: la
  discrepancia es en sí un diagnóstico (mucha facturación con equipo chico = productizado; mucho equipo con
  poca facturación = sobreexpansión o subprecio).
- El material lo llama "mapa de **10 etapas**" pero solo documenta estas 7, con la 2 vacía: **no inventar las
  faltantes**.
- Era **falso** el vacío que declaraba `22` ("arriba de USD 10M no hay etapas documentadas"): `21` las tiene,
  por headcount.

---

## 6 · Zonas sin criterio — declaradas como tales

El material **no dice qué hacer** en estos rangos. El clon las nombra como vacío en vez de inventarles umbral.

| Zona | Qué se puede decir sin inventar |
|---|---|
| **Churn mensual 10-18%** | no dispara ningún freno documentado **y** no cumple la condición 3 del gate (que exige <5-10%) → **no se escala, pero tampoco se declara emergencia**. El instrumento para esa banda no es un umbral: es la **curva por cohorte** (`24`), que suele mostrar que el agujero está en la entrada (onboarding), no en la base |
| **Los peldaños intermedios de LTV:CAC (6:1, 9:1, 12:1-15:1, 20:1-30:1) y el tramo 30:1-100:1+** | existen y ordenan la escala (§2), pero llegan **[T]**, tabulados sin cita textual. El "…above 30 to 1" de `26`:400 **no sirve como cita del tramo**: es el relato de Gym Launch (A-18). Se usan como objetivo de diseño y alerta; el único corte duro es **< 3:1** |
| **El "en cuántos humanos" de un negocio mixto** | el material da tres funciones (atraer / convertir / entregar) pero **no dice qué hacer con medios humanos** (un vendedor part-time, un bot que atiende el 80%). Preguntar y redondear hacia arriba |
| **Etapa 2 del Scaling Roadmap** | numerada y sin nombre en el material |
| **Etapas del Roadmap por facturación arriba de USD 10M** | existen por headcount (`21`), no por facturación |
| **Costos publicitarios absolutos** (CPM/CPC/CPL) | el material no los da en ninguna parte |
| **Retención de producto de bajo ticket** | los benchmarks de churn disponibles son de plataforma general (Skool 18-20%), no de categoría |
| **Margen neto de servicios** | `16` dice 20-30%+ y `06` dice 20-40%+ para servicios optimizados; sin auditar contra raws. **Dar la banda, no un corte** |
| **CAC por cliente de Gym Launch** | `06` da USD 1.200-1.500 sin cita; raw `34a`, preguntado de frente, **no devolvió CAC** |
| **Disparador de "Sell 3 Get It Free" versión afiliado (Prestige Labs)** | el material no fija si es "vender 3 paquetes al mes" o "mantener 3 clientes activos": se dice **"sostener 3 (ventas mensuales o clientes activos, según la versión del material)"**, nunca una sola letra |
| **Qué libro fue el lanzamiento de USD 105-106 M** | ninguna cita nombra el título (`19`/`27` dicen *$100M Money Models*, el audit-log dice *$100M Leads*): se dice **"el lanzamiento en vivo de sus libros"**, sin pinchar cuál |
| **La entidad y el momento exacto del punto de partida de USD 500.000/año** | la ventana (18 meses) y el destino (28 M/año) están cerrados con cita, pero no la entidad — y por aritmética **no puede ser el mes cero de la serie mensual de Gym Launch** (la fila 1 ya factura USD 100.117). Se cita la frase entera, nunca en cuenta con la serie |
| **El mes cero de "USD 476.000/mes en tres meses"** | el material no dice en qué mes se lanzó la Decoy Offer: se dice **"tres meses después de meter la Decoy Offer"**, sin anclarlo al eje absoluto de la serie |
| **La letra textual en inglés de los guiones (A′), (B) y (C) del best/worst case** | `35` anunció cita textual y devolvió solo la traducción: esas tres variantes quedan **[T]**, no se citan como palabra textual de Hormozi |
| **El umbral de facturación para invertir MORE→BETTER→NEW a BETTER→MORE→NEW** | preguntado de frente, el material no devolvió el millón: da un criterio cualitativo (negocio que escala ineficiencias o tiene procesos rotos). El millón queda como mnemotecnia **no confirmada**, nunca como número medido |
| **El USD 599 del stack de valor y la banda USD 2.400-5.200 de los gimnasios licenciados** | la consulta que pedía todos los precios del 6-Week Challenge no los devolvió: quedan marcados **no corroborados**, no se borran ni se citan como cerrados |
| **El múltiplo del caso de los volantes** | `19`:165 rinde 1/1500 y la división directa da 1/500: dos múltiplos incompatibles y ninguna consulta cerró uno. Se citan los **volúmenes** (300 en total · 5.000 de prueba · 5.000/día), nunca un múltiplo |
| **El saldo exacto tras la estafa del socio (§8.5)** | el material da 300 en un raw y 1.000 en otro: se dice **"quedó con menos de USD 1.000 en el banco"**, verdadero en las dos versiones |
| **Las etapas del Scaling Roadmap más allá de la 7** | el material lo llama "mapa de 10 etapas" pero solo documenta 7 (con la 2 sin nombre): las etapas 8, 9 y 10 no están en el material — no inventarlas |

---

## 7 · Consultas 34/35 al notebook — cerradas

Las consultas `34a`, `34b` y `35` se hicieron y se cerraron el **2026-07-30**. Cerraron la escala de LTV:CAC
por humanos en el flujo, la serie mensual de Gym Launch con su LTV/CAC, el Delivery Cube (seis dimensiones),
el feature downsell sin cifra, la banda de liposucción y el USD 106 M del lanzamiento del libro — dejando los
puntos que siguieron abiertos ya listados en §6. El rastro completo, con la evidencia y las citas de cada
arbitraje, está en `_build/arbitraje-00-desambiguacion-34-35.md`.

---

## 8 · Segunda ronda de arbitrajes (2026-07-30)

Colisiones que aparecieron al escribir los extracts `26` a `29` y que los verificadores escalaron por no poder
editar archivos ajenos. Resueltas contra los raws.

### 8.1 · Speed to lead: 4× o 4,91% — **se cita una, nunca las dos**
`05` dice que responder en los primeros 60 segundos **multiplica por 4** la conversión; el raw `26`:281 dice
**"391% increase in sales"** (= 4,91×). Es **el mismo estudio con dos truncaciones**.
**Canónico:** *"responder dentro del primer minuto multiplica la conversión por 4 o más"*. Nunca dar las dos
cifras juntas ni promediarlas.

### 8.2 · Payback: 1× no contradice a 2× — es una escala
El umbral de **CFA** es recuperar **1×** (caja cobrada en 30 días > CAC + COGS). El raw `26`:422 dice
*"make two times as much as it cost you"* = **2×**.
**Canónico:** **1× es el umbral que habilita** (la caja deja de ser restricción y se puede usar crédito a tasa
cero); **2× es el nivel donde el crecimiento se autofinancia con holgura** y se puede escalar sin apretar la
caja. No son dos versiones del mismo umbral: son dos puntos de la misma escala.

### 8.3 · Waived fee: la regla es 3×-5× la cuota mensual
`29` traía **USD 500** de matrícula; `15` y `24` fijan **3× a 5× la cuota mensual** (ejemplo: USD 5.000),
condonada al 100% contra 12 meses de compromiso.
**Canónico:** manda **3×-5× la cuota mensual**. El USD 500 es ejemplo narrativo de un caso puntual, **nunca un
umbral**.

### 8.4 · Los 2.000 M de impresiones: NO es una contradicción, es la doctrina
`27` los presenta como métrica de un **pivote fallido** (16 semanas de contenido amplio en 2024: las
impresiones subieron y **las solicitudes de dueños de empresa cayeron**, junto con los CPM y las descargas de
libros). `12`, `19`, `26` y `31` los presentan como **output positivo** de la máquina de contenido
(35.000 piezas / 40 meses / USD 4 M → 7,8 M seguidores → +2.000 M impresiones → **+30.000 solicitudes
calificadas**).
**Son dos períodos distintos con resultados distintos, y el contraste es exactamente el punto:**
> **La impresión no es la métrica. El mismo volumen de impresiones acompañó 30.000 solicitudes calificadas en
> un caso y una caída de solicitudes en el otro. Lo que decide es a quién atrae el contenido, no cuánta gente
> lo ve.**
**El clon puede y debe usar los dos casos juntos** — es la munición más fuerte contra las vistas de vanidad.
Queda **levantada** la instrucción previa de "citar el pivote sin la cifra".

### 8.5 · Saldo tras la estafa del socio: 300 o 1.000 — **material inconsistente**
Raw `27`:48 dice que el socio vació la cuenta **dejándolo con USD 300**, perdiendo entre **USD 45.700 y
46.000** de caja neta, con **USD 22.000** adeudados a su vendedor y **USD 3.300/día** de costo de tarjetas
publicitarias. El extract `25` (desde el raw `25`) dice **USD 1.000**.
**Canónico:** **no se cita el saldo exacto.** Se dice **"quedó con menos de USD 1.000 en el banco"**, que es
verdadero en las dos versiones. Las cifras que **sí** son citables porque solo aparecen en una fuente y con
detalle: **45.700-46.000 de pérdida neta · 22.000 de deuda con el vendedor · 3.300/día de costo publicitario**.

### 8.6 · "El error más barato es de USD 37.000" — **falso, corregir en `27`**
Los **USD 37.000** son el **costo de instalar United Fitness**, su **primer** gimnasio (en un depósito detrás
de un taller mecánico) — **un acierto**, y el término de comparación contra el segundo gimnasio premium.
**No es un error ni una pérdida.**
**Canónico:** la pérdida propia documentada más chica es la **estafa del socio: USD 45.700-46.000**.

### 8.7 · "Gym Launch dejó de crecer con Prestige" — dicho, no dato
`27` cita que al lanzar Prestige Labs, Gym Launch dejó de crecer y las dos se estancaron. La serie canónica de
§3 muestra lo contrario: **mes 20 = USD 4,4 M/mes integrando Prestige**, y **año 2 = USD 25,9 M** con USD 17 M
de utilidad.
**Canónico:** se cita como **afirmación cualitativa de Hormozi sobre el costo de atención de abrir un segundo
frente**, nunca como dato de facturación. Para la serie manda §3.

---

## 9 · Rastro de arbitraje de las consultas 34/35 → `../../_build/arbitraje-00-desambiguacion-34-35.md`

Ahí está el *por qué* se cerraron las cifras de este archivo (tercera ronda de arbitrajes 34a/34b/35 + cierre
de desambiguación del 2026-07-30): qué decía cada canónico previo, qué devolvió la fuente, y por qué ganó una
versión sobre otra. Las cifras que ese rastro cierra ya están reflejadas en §1-§8 de este mismo archivo.

---

## Lo que este archivo aporta al clon

- **Un solo número por decisión.** Antes, el mismo negocio a 7:1 pasaba el gate de un extract y lo reprobaba
  otro. Ahora hay una escala única, con un criterio que se puede preguntar en voz alta (¿cuántas personas
  tocan el flujo?), y una regla de precedencia: manda este archivo.
- **La tabla ordenada por la pregunta que hace el usuario**, no por métrica: "¿puedo escalar?", "¿cobro bien?",
  "¿mi retención es sana?", "¿este canal cierra?", "¿cuánto le pago a un afiliado?", "¿en qué etapa estoy?".
  Se lee en medio de una consulta, no se estudia.
- **El gate de 4 condiciones simultáneas**, que impide que el clon apruebe o repruebe un negocio con un ratio
  suelto — el error más caro que podía cometer.
- **Los casos de referencia con un solo número y su unidad temporal**: la serie mensual de Gym Launch
  verificada por suma, el LTV antes y después, el 100:1 con su momento y su asterisco. Y la lista de variantes
  descartadas con el motivo, para que ninguna vuelva a entrar por otro archivo.
- **Las definiciones cerradas de los frameworks que tenían dos versiones**, incluida la que más se nota en
  vivo: el Delivery Cube se enumera con **seis** dimensiones.
- **El Roadmap con sus dos ejes**, que convierte una contradicción (facturación vs. headcount) en una pregunta
  de diagnóstico mejor: cuando los dos ejes no coinciden, eso mismo es el hallazgo.
- **Los grados de evidencia [Q] / [T] / [∅]**, para que el clon sepa qué puede usar como pase/no-pase y qué
  solo como orientación.
- **Las zonas sin criterio declaradas**, para que el clon diga "el material no dice" en vez de inventar un
  umbral verosímil — que es exactamente el modo en que un clon pierde credibilidad. **Y las tres cifras donde
  la fuente nueva contradijo a este mismo archivo (476.000, 100× de liposucción, 106 M), escritas con las dos
  versiones a la vista** — porque una contradicción visible vale más que una tapada.
