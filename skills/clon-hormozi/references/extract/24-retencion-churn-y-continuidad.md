# 24 · Retención, churn y continuidad: el balde agujereado

**Capa 3 · Diagnóstico** · extraído 2026-07-29 · fuente: *$100M Offers*, *$100M Leads*, *$100M Money Models*,
*The Lost Chapter*, masterclasses de economía unitaria, análisis de Chick-fil-A
(*"7 Secrets Behind Chick-fil-A's $50B Empire"*, *"13 Years Of Brutally Honest Business Advice"*)

Instrumental de diagnóstico: qué se mide antes de tocar la pauta, en qué orden, contra qué se compara y qué
decisión dispara cada número. Complementa `16` (umbrales LTV:CAC), `15` (cadencia de cobro), `05` (TTV),
`13` (referidos − churn), `17` (la R de CLOSER).

**Umbrales canónicos:** ver `00-umbrales-canonicos.md` — ante discrepancia, manda ese archivo.

---

## 1 · Los 3 tests del balde agujereado

Meter pauta en un negocio que la gente abandona es **verter agua en un balde perforado**: no se llena, solo se
gasta más rápido. La publicidad **no arregla el producto, lo expone** — "advertising is just gasoline".
*(La misma imagen aparece en `13` §1 —referidos menos churn— y en `16`, y como analogía "Leaky Bucket" en
`21` §6. **El desarrollo completo del instrumento está acá**; esos tres la usan de paso.)*

**El costo del boca a boca negativo:** el cliente satisfecho le cuenta a **unas 5 personas**; el frustrado, a
**10 veces más gente**. Ratio de reparación (estudio de Disney): **37 momentos mágicos para reparar 1 momento
trágico**.

| # | Test | Cálculo | Umbral / lectura | Decisión |
|---|---|---|---|---|
| 1 | **Crecimiento del MRR** | *joins* vs. *cancels* del mes | > crece · = plano · **< → agujero grave** | si es plano o negativo, más pauta no cambia nada |
| 2 | **Churn mensual** | cancelaciones del mes / clientes al inicio del mes × 100 | **> 20% → "balde roto"** · **> 30% → *churn factory*** | **>20%: pausar la expansión publicitaria** y arreglar el producto antes de meter tráfico frío · **>30%: parar la pauta ya + rediseñar el producto** |
| 3 | **Boca a boca negativo oculto** | suba del CAC vs. suba del CPM | CPM +10% pero el CAC **se duplicó o triplicó** | frenar: el problema es la reputación, no el mercado |

El test 3 es el que nadie corre: distingue *"la pauta está más cara"* de *"tu producto tiene mala fama"*.
Escala de decisión completa → `00` §1 y `16`.

> **Nota sobre el corte del test 2, para que nadie lo revierta.** Antes decía **">20-30%"**: una sola banda
> para dos decisiones distintas. **Los valores correctos son >20% (pausar la expansión de pauta) y >30%
> (rediseñar el producto).** Y la escala completa que decide, en orden: **<5%** clase mundial · **5-10%**
> saludable —los dos cumplen la condición 3 del gate de escalar— · **10-18% zona sin criterio en el
> material**: no frena y tampoco habilita escalar · **18-20% benchmark, no decisión** · **>20%** · **>30%**.

⚠ **Y ningún corte de churn decide solo.** Escalar exige **4 condiciones simultáneas** (→ `00` §2): payback
≤30 días · LTV:CAC · churn <5-10% · margen bruto ≥80%. Este archivo cubre la tercera.

---

## 2 · Contra qué se compara un churn

| Referencia | Número |
|---|---|
| **Skool — promedio general** | **18-20% mensual** (retención 80-82%) |
| **Skool — *good groups*** | **< 10% mensual** (retención ≥ 90%) |
| **Skool — *not good groups*** | **> 30% mensual** (retención < 70%) |
| **Servicios B2B / enterprise** | retención anual (M12) del **80% a 90%+** |
| **Shopify** (oro prosumidor) | **60% de renovación anual / 40% de churn en el año 1**; el que pasa el año 1 se queda permanentemente |
| **ButcherBox** | **3% mensual** (≈30% anual) sobre **430.000 miembros** → **12.000-13.000 altas/mes (≈400/día) solo para no encoger** |
| **Planet Fitness** | **~5% mensual**, con **92% de los miembros que no asisten** |

*Aritmética:* 430.000 × 3% = **12.900/mes ≈ 430/día**; el "≈400/día" del raw es el redondeo del extremo bajo.

⚠ **Toda esta tabla es benchmark, no umbral de decisión.** En particular el **18-20% de Skool**: es el
promedio de una **plataforma de comunidades de creadores en EE. UU.**, no un corte que dispare una acción, y
no hay benchmark de categoría para retención de producto de ticket bajo (→ `00` §6). El **churn de Shopify**
(60% de renovación anual / 40% de churn en el año 1) es el mismo dato que sostiene la tensión con el negocio
chico de LATAM en `07`; **ButcherBox y Planet Fitness** tienen su ficha de caso en `25` #11 y §5 (sin CAC, sin LTV,
sin margen: solo tamaño, churn y precio).

---

## 3 · La curva de churn por antigüedad: dónde está el agujero

El churn **no es un número, es una curva**.

| Cohorte | Churn mensual | Lectura |
|---|---|---|
| **Meses 1 a 3** | **> 20%** | máximo riesgo; en membresías tipo Skool el **Mes 1 solo ya supera el 20%** |
| **Día 90 / Mes 3** | **≈ 10%** | llegar al día 90 **corta el churn a la mitad** |
| **Mes 6 en adelante** | **≈ 2%** (98% mes a mes) | nivel estructural, sostenido por comunidad y resultados |

**Consecuencia operativa:** el gasto de retención no se reparte parejo — se concentra en los primeros 90 días.

⚠ **La curva es lectura DIAGNÓSTICA, no umbral** (→ `00` §1). Nadie frena la pauta por tener >20% en el mes 1:
eso es lo normal de la cohorte de entrada. Su uso es el contrario — **un churn agregado en la zona 10-18%
suele ser agujero de entrada (onboarding), no de base**, y esta curva es el instrumento que lo prueba.

**Permanencia = 1 / churn mensual** (→ `16`): 10% → 10 meses · 5% → 20 · 2% → 50 · 1% → 100.

**Impacto en el LTV** (ejemplo del material, suscripción de **USD 100/mes**): churn 10% → **USD 1.000** ·
**10% → 5% = USD 2.000 (2×)** · **10% → 2% = USD 5.000 (5×)**. ⚠ Calculado sobre **ingreso**, no sobre margen
bruto; el LTV que decide el CAC es **LTGP** → `16`. Usarlas como ilustración de la palanca, no como LTGP.

**El caso propio:** en **Gym Launch**, las 7 tácticas de retención bajaron el churn de **11% a 6% mensual**.

La **cadencia de cobro** mueve el churn tanto como el producto (Profitwell, 14.000 empresas: mensual 10,7% ·
trimestral 5,0% · anual 2,0%) → `15`.

---

## 4 · El orden del interrogatorio y el árbol síntoma → causa → movimiento

Este es el interrogatorio **dentro** de la retención; la auditoría general del negocio está en `22` y el árbol
por frase del dueño en `23`.

**Declaración de vacío:** el raw **no trae preguntas textuales** de diagnóstico ni un cuestionario de *exit
interview* palabra por palabra. Trae **mediciones obligatorias en orden**; la secuencia es ese orden, no una
redacción atribuible.

```
1. joins vs cancels del mes             → ¿el balde se llena o se vacía?
2. churn mensual %                      → >20%: pausar expansión · >30%: parar pauta + rediseñar producto
3. churn por cohorte (M1-3 / D90 / M6+) → ¿el agujero es de entrada o de fondo?
4. consumo / asistencia por cliente     → indicador LÍDER, antes de la cancelación
5. motivo declarado en la salida        → ¿precio, u overwhelm?
6. CAC vs CPM                           → ¿hay detractores acumulados?
7. recién acá: LTGP, LTV:CAC, payback   → `16`
```

| Síntoma | Causa | Primer movimiento |
|---|---|---|
| Cancelan en el **Mes 1** | nunca llegó al **punto de activación** | rediseñar los primeros 7 días alrededor de **una victoria medible** |
| *"es mucho"*, *"no llego"* | **overwhelm** — razón nº 1 fuera del precio | **eliminar** componentes, no agregar módulos |
| El consumo cae antes de la baja | no se mira el **indicador líder** | contacto escalado (§6.2) |
| Churn alto y parejo en toda la base | balde roto (> 20%) · producto deficiente (> 30%) | **>20%: pausar la expansión de pauta** · **>30%: parar la pauta y rediseñar el producto**; no es marketing |
| Churn bajo pero **caja apretada** | cadencia de cobro mensual | pasar a trimestral/anual y prepago → `15` |
| CAC sube mucho más rápido que el CPM | **boca a boca negativo acumulado** | frenar adquisición y reparar entrega (37:1) |
| Cliente aislado, sin vínculo | falta de pertenencia | *matchmaking*: **1 amigo = 5× la permanencia** |
| Ex-clientes que nadie contacta | activo dormido ignorado **por ego** | winback con crédito (§7) |

---

## 5 · El protocolo de los primeros días

Las **primeras 24 a 48 horas** post-compra **determinan el tiempo de vida completo del cliente**: es el punto
de máxima vulnerabilidad emocional (*buyer's remorse / cold feet*).

1. **Resell the purchase** — felicitar y **revalidar los motivos emocionales** de la compra.
2. **Abrir y cerrar de 4 a 6 promesas pequeñas** en vez de una promesa grande a 30 días. Ejemplo del material:
   *en 5 minutos el mail de acceso; en 30 minutos un video de bienvenida del entrenador; en 2 horas la
   plantilla descargada.* Cumplirlas en tiempo récord produce el *"wow, these guys are airtight"*.
3. **Reset expectations** — alinear lo que prometió ventas con lo que va a entregar operaciones.

**Primeros 7 días — Activation Point (Fast Time to Value):** todo el esfuerzo de la semana 1 en **una sola
victoria medible**. En **Gym Launch**, que el dueño del gimnasio **cierre su primera venta de USD 2.000**; en
pérdida de peso, **bajar las primeras 5 libras**; en software para entrenadores, **sus primeros 5 clientes**.

**Hitos 30 / 90 / 180:** tres barreras — pasar el Mes 1 (>20%), llegar al Día 90 (≈10%), llegar al Mes 6
(≈2%). La R de CLOSER → `17`. TTV y el LTV 17k→50k de Gym Launch → `05`.

---

## 6 · Los 10 mecanismos de retención

| # | Mecanismo | Implementación · número |
|---|---|---|
| 1 | **Exit interviews** | **en el contrato inicial**: para procesar la baja hay que hacer llamada o formulario, y se **condona la tarifa de cancelación** si asisten. Escuchar **sin discutir** → se salva o redirige **un tercio (1/3)** de los que piden cancelar |
| 2 | **Attendance / consumption tracking** | mirar el **indicador líder** (uso) antes del rezagado (baja): si asiste 1 vez cuando debería asistir 3, se dispara el protocolo. Contacto **escalado: 1 intento el día 1, 2 el día 2, 3 el día 3**. **Inverso al prospecto**, donde el contacto se reduce si no responde |
| 3 | **Systematized reach outs** | mensajes personalizados periódicos para superar el **número de Dunbar (150)**. Regla dura: **sistematizado, jamás automatizado con bots visibles** — el mensaje genérico **produce el efecto contrario** |
| 4 | **Unlockables / milestone bonuses** | premios de valor desproporcionado atados a antigüedad o acciones (testimonio, referido): **Mes 3, Mes 8, Mes 15**. Saber que hay algo en el Mes 3 empuja a cruzar la barrera inicial |
| 5 | **Events & guest passes** | eventos temáticos + pases para invitar a un amigo (*Belly Blaster*, *Big Booty Bootcamp*): comunidad + estatus + **referidos calificados a costo cero** |
| 6 | **Extended lookback window** | trimestral o anual: el cliente juzga el período **desde el último cobro**. Mensual → un mes promedio lo hace cancelar → `15` |
| 7 | **Big Head, Long Tail + waived fee** | cobro inicial fuerte (setup + adquisición) y cuota accesible. Variante: **setup de 3× a 5× la cuota, condonado 100%** con contrato de 12 meses, que **queda como penalidad** si sale antes. *El mismo mecanismo, con el ejemplo de los USD 5.000, está en `06` §4 y `15`; acá entra solo como palanca de retención* |
| 8 | **Subtraction / reducir overwhelm** | el overwhelm es la **razón nº 1 de cancelación fuera del precio**; la solución **no es agregar** módulos, es **eliminar**. Doctrina: *"We want to think about value per second not seconds of value."* → `05` |
| 9 | **Belonging & matchmaking** | forzar que cada cliente construya **al menos una amistad sólida** en la comunidad o con el equipo → **1 amigo cercano = 5× la permanencia** |
| 10 | **Beneficio "for life"** | regalo permanente que se renueva **mientras la suscripción siga activa**: **ButcherBox, "bacon for life"** en cada caja; cancelar implica perderlo de por vida |

**Anexo de caja (velocidad, no retención):** prepago anual tipo **"pagá 10 meses y llevá 2 gratis"**
(**16-17% de descuento**) lo toma el **15-20% de los clientes** (1 de cada 5-7) y **duplica la caja cobrada
por adelantado**.
*Valor correcto: **15-20%**, por `00` §1 (fuente `26`). El raw de este archivo lo renderiza como 10-15%; las
dos bandas se tocan en el 15% y el canónico manda. **Discrepancia abierta, reportada** — si se necesita
precisión, decir "aproximadamente 1 de cada 5-7 clientes".*
Con boca a boca fuerte, **25-30% de los clientes nuevos** llegan por referidos o fuentes no atribuidas → `13`.

---

## 7 · Reactivar a los que se fueron

Los que se fueron **siguen siendo activos comerciales**; la mayoría de las empresas los ignora **por ego o
resentimiento**.

**7.1 · Friendly Goodbye (Planet Fitness).** Despedir **con calidez, sin culpa ni conflicto**:

> **Guion (textual):** "No problem Steve, no worries, let us know when you want to come back!"

Las circunstancias cambian (trabajo, mudanza, familia). Si la salida fue **sin fricción**, cuando reordena su
vida **vuelve al mismo negocio** en vez de irse a la competencia.

**7.2 · Winback con rollover credit.** Filtrar los **inactivos hace 6 a 12 meses** → grabar **200 videos
personalizados** (Loom/Vimeo), uno por persona, en **1 día** → reconocer que antes no salió perfecto y ofrecer
**USD 4.000 de crédito** aplicable al **programa anual**. Resultado: **20% (40 personas) reingresaron** →
**≈ USD 1.900.000 de ingresos anuales**.

*Derivado (no está en el raw):* 1.900.000 / 40 ≈ **USD 47.500 de ticket anual implícito** — orden de magnitud
del programa de Hormozi, no transferible a ticket bajo. Regla del rollover (producto receptor ≥ 4× el
crédito) → `15`.

**7.3 · Quarterly cleanups.** Cada 3 meses, mini-campaña de re-interés a **toda la base** que canceló o nunca
compró. Asunto: **"I owe you money"** o **"I made a mistake on your account"**. Cuerpo: la empresa mejoró sus
sistemas y quiere darle un **bono exclusivo para probar las actualizaciones sin riesgo**. Resultado
consistente: **20% a 30% de ingresos adicionales sin gastar un dólar en pauta fría**.

---

## 8 · Por qué la retención es lo único que compra tráfico

> **Dan Kennedy:** "He who can spend the most to acquire a customer wins."
> **Hormozi:** "He who can make his customers the most valuable wins."

Gastar más en pauta **no es coraje ni capital**: es la consecuencia aritmética de un LTV más alto que el del
competidor. Las plataformas son **subastas por la atención** y el espacio va a quien puede pujar más.

| Actor | Retención | LTV | CAC máximo | Consecuencia |
|---|---|---|---|---|
| **Competidor A** | 2 meses a USD 50/mes | **USD 100** | **USD 30** | si la subasta llega a **USD 50** por cliente, apaga los anuncios o quiebra |
| **Starbucks** | recurrencia sostenida | **USD 14.000** | **USD 100 a 500 por la primera visita** | aplasta a la cafetería de la esquina, que **necesita ganar en la primera taza de USD 4** |

⚠ **Inconsistencia del raw.** El ejemplo de "Empresa B" describe 20 meses a USD 100/mes **con margen 80%** y
reporta un LTV de **USD 2.000** — eso es el ingreso (20 × 100); con margen 80% el LTGP sería **USD 1.600**. No
citar 2.000 como gross profit.

**La ley compuesta:** "If you can make your customers twice as valuable… your business grows 8x faster."
**El reencuadre:** "We don't get customers to make a sale, we make sales to get customers."

---

## 9 · Chick-fil-A: las 7 claves y qué se transfiere

Contexto: **el ingreso por local más alto de la industria de restaurantes, operando 6 días a la semana.**

*El caso aparece corto en `01`, `02` y `07` (los "76 años vendiendo un sándwich" como ancla del principio de
foco) y con las cifras de tamaño en `25` #13. **El desarrollo completo de las 7 claves es este**; los otros
cuatro remiten acá. Ojo con una cifra que sí se cruza: los **USD 50.000 M son valor de la compañía, no
facturación** — la facturación es **+USD 5.000 M anuales** (→ `25` §4).*

1. **Foco singular** — **76 años** vendiendo sándwich de pollo; menú **4× más chico que el de McDonald's** →
   menos errores, entrega más rápida, **el doble de ingresos por local**.
2. **Better before bigger** (Truett Cathy) — mejorar hasta que **los clientes exijan** la apertura.
   Contraejemplo: **Boston Market** levantó capital masivo para crecer rápido y colapsó.
3. **Hospitalidad nivel Ritz-Carlton** — contrataron ejecutivos de Ritz-Carlton e instalaron el
   **"My pleasure"** obligatorio. **No vino de la frase en la pared**: vino de Cathy hablando así primero.
4. **Domingo cerrado** — **52 días al año**. No baja ventas: **atrae al mejor talento** y genera lealtad.
5. **Reclutamiento hiperfiltrado** — **>60.000 solicitudes de franquicia al año**, otorgan a **menos del 1%**,
   y **prohíben más de un local por franquiciado**.
6. **Consistencia sobre novedad** — el cliente quiere **el mismo sabor y la misma atención** de la última vez.
   Ancla: *"The cost of change is guaranteed, but the return on something new is not."*
7. **Vehículo de capital compuesto** — la utilidad de cada tienda **compra la tierra y construye la siguiente**.

*Cifra dudosa:* el raw menciona "49 ítems" en una frase mal renderizada sobre el menú; el dato utilizable es
**4× más chico que McDonald's**.

**Transferible a un negocio chico:** (1) **llegar al primer USD 1 M con 1 oferta y 1 avatar**; (2) **liderar la
cultura con el ejemplo** — el equipo imita la conducta observada, no el manual; (3) **decir "no" a la
expansión prematura** hasta que el primer producto **no requiera la presencia diaria del fundador** y tenga
retención óptima. Óptica de nicho → `01`, `07`.

---

## 10 · Lo que el material NO cubre (declarado)

- **Cero guiones textuales de preguntas**: ni *exit interview*, ni llamada de reactivación de consumo, ni
  cuestionario de diagnóstico. Solo el mecanismo y el resultado (1/3 de saves).
- **No hay NRR ni expansión de cuenta**: todo el churn del material es de logos, no de dólares.
- **No hay churn diferenciado por canal de adquisición** (frío vs. referido).
- **No hay costo de la operación de retención**: ni personas por cliente para los reach outs, ni presupuesto
  del sistema contra el ahorro de churn.
- **No distingue numéricamente churn voluntario de involuntario** (tarjeta rechazada, *dunning*).
- **Chick-fil-A: cero números de retención de clientes**; las 7 claves son operativas y culturales.
- **Nada específico de LATAM ni de ticket bajo**: sin benchmarks para membresías de USD 100-150, ni cobro en
  moneda local con inflación o alto rechazo de tarjeta.

---

## Lo que este archivo aporta al clon

- **Los 3 tests previos a aprobar gasto en pauta** (joins vs cancels · churn mensual · CAC vs CPM): convierte
  "¿invierto en marketing?" en tres números y un veredicto — con **dos cortes, no uno**: >20% pausa la
  expansión, >30% rediseña el producto. Y con el recordatorio de que el churn es **una** de las cuatro
  condiciones del gate de escalar (→ `00` §2), no el veredicto entero.
- **La curva de churn por antigüedad** (>20% en M1-M3, ~10% al día 90, ~2% desde el Mes 6): permite decir
  **dónde** está el agujero, no solo que existe, y concentra el gasto de retención en los primeros 90 días.
- **La tabla de benchmarks** para juzgar un churn contra algo real (Skool 18-20% · *good groups* <10% ·
  Shopify 60% anual · ButcherBox 3% · Planet Fitness ~5% con 92% de ausentes) — **benchmark, no umbral: nada
  de eso dispara una decisión por sí solo.**
- **La palanca cuantificada:** 10% → 5% duplica el LTV, 10% → 2% lo quintuplica; Gym Launch bajó **11% → 6%**.
  Es el argumento para gastar en retención antes que en tráfico.
- **El árbol síntoma → causa → primer movimiento**, que traduce lo que dice quien se va (*"es mucho"*, *"no
  llego"*) en la palanca correcta: casi siempre **eliminar**, no agregar.
- **El protocolo de 24-48 h y el Activation Point con victorias definidas** (USD 2.000 de venta, 5 libras, 5
  clientes): el molde medible para el onboarding de una membresía o de un programa.
- **Los 10 mecanismos como menú de intervención**, con su número cada uno: exit interview que salva 1/3 ·
  contacto escalado 1-2-3 · Dunbar 150 con veto al bot visible · desbloqueables Mes 3/8/15 · matchmaking 5×.
- **El sistema de reactivación con su ROI** (200 videos → 20% → ≈USD 1,9 M en un día), las *quarterly cleanups*
  (20-30% sin pauta fría) y el **"Friendly Goodbye"**, único guion textual de servicio del raw.
- **La cadena retención → LTV → subasta publicitaria**: la corrección de Kennedy y el contraste entre un CAC
  máximo de USD 30 y Starbucks pagando USD 100-500 por una primera visita.
- **Dos avisos de integridad numérica**: el LTV de 1.000/2.000/5.000 está sobre ingreso (no LTGP), y el "USD
  2.000" del ejemplo de la subasta contradice su propio margen del 80%.
- **Chick-fil-A reducida a 3 movimientos transferibles**: una oferta y un avatar hasta el primer millón,
  cultura por ejemplo, veto a la expansión prematura. **Este archivo es el desarrollo completo del caso**;
  `01`, `02`, `07` y `25` #13 lo usan corto y remiten acá.
