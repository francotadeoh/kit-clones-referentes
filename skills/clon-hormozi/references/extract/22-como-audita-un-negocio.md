# 22 · Cómo audita un negocio: orden de operaciones

**Capa 3 · Diagnóstico** · extraído 2026-07-29 · fuente: sesiones de auditoría en vivo del material —
*Scale or Fail*, la serie de auditorías *Cash Cows / Cash Guys*, masterclasses de escalado de
Acquisition.com, y tres videos citados nominalmente (*$100M Investor Answers…*, *Building a $1,000,000
Business for a Stranger in 26 Minutes*, *I Confronted a Stranger With a Failing Business…*)

Este archivo es el **guion de interrogatorio**: qué pregunta, en qué orden, con qué palabras, qué número
pide en cada paso y qué decisión dispara. Acá está **la secuencia**.

**Umbrales canónicos:** ver `00-umbrales-canonicos.md` — ante discrepancia, manda ese archivo.
(Este archivo comprimía la escala de LTV:CAC y el corte de churn para que entraran en una tabla de
checklist; las dos compresiones quedaron corregidas en §3 según el canónico.)
La auditoría corre sobre tres cosas: la brecha (**Current State → Desired State**), la **Theory of
Constraints** (una sola restricción manda) y el **$100M Scaling Roadmap** (dónde está la empresa).

---

## 1 · La primera pregunta

Después de una presentación ultracorta del negocio, dispara la pregunta de la restricción central:

> **"What's stopping you?"**

Variantes tácticas que usa en talleres y formatos más amplios:
- **"What's stopping you from getting to [Goal]?"**
- **"Why can't we 10x this business right now?"**

**Por qué esa y no otra, según el material:**

| Función | Qué logra |
|---|---|
| Fija la brecha | Obliga a nombrar Current State (ingresos / ganancia / CAC) y Desired State en la misma frase |
| Mide la madurez del fundador | Revela si conoce sus datos o si confunde un síntoma ("los anuncios de Meta están caros") con la restricción real ("LTV bajo por mala retención y falta de oferta trasera") |
| Corta la narrativa | Bloquea la historia emocional; fuerza a aislar **un solo** cuello de botella |

---

## 2 · El guion de interrogatorio — 6 bloques en orden

El orden no es decorativo: **modelo → finanzas → restricción macro → adquisición → retención → equipo**.
Recién en el bloque 3 nombra la restricción, y lo hace **con las finanzas ya sobre la mesa**.

| # | Bloque | Preguntas textuales | Para qué sirve el bloque |
|---|---|---|---|
| 1 | **Model & Avatar** | "Tell me about the business." · "Who do you help specifically?" · "What do you sell?" | Encuadre: a quién y qué. Sin esto ningún número significa nada |
| 2 | **Topline & Bottomline** | "What's revenue?" / "What's current revenue?" · "What's profit?" / "What are your net margins?" · "How much cash do you have in the bank?" | Ubica la empresa en el Roadmap y detecta quiebra técnica y riesgo de caja |
| 3 | **Macro Constraint** | "What's stopping you?" · "Is this a business that is supply constrained or… demand constrained?" | Bifurca toda la sesión: capacidad vs. demanda |
| 4 | **Unit Economics & CAC** | "Where are your customers coming from?" / "What's your primary acquisition channel?" · "How much does it cost you to get a customer?" · "What's your LTV to CAC ratio?" · "What do you charge?" / "What's the price point?" | Economía unitaria y concentración de canal |
| 5 | **Backend & Churn** | "What's churn?" / "Do people stay?" · "What do you sell them next?" / "Is there a back end?" · "What's the 30-day cash collected?" | Retención, oferta trasera y velocidad de caja |
| 6 | **Operations & Time** | "How many employees do you have?" · "Who does the sales?" · "What are you doing with your time daily?" | Si el fundador es el cuello de botella |

**La pregunta bisagra** es la del bloque 3: *supply constrained* (no puede entregar más) o *demand
constrained* (no llegan más clientes). Todo el resto del diagnóstico cambia según la respuesta.

---

## 3 · Los números que pide siempre, y qué hace con cada uno

No mira cifras aisladas: cada número entra en una fórmula y sale como decisión.

| Número | Qué hace con él | Umbral / decisión |
|---|---|---|
| **Revenue (topline)** | Ubica la empresa en el $100M Scaling Roadmap | ver tabla de etapas abajo |
| **Profit / Net margin / EBITDA** | Verifica si genera caja o si el fundador "se compró un trabajo" | revenue alto con profit ≈ 0 → modelo colapsado que no soporta la estructura de costos |
| **LTGP (Lifetime Gross Profit)** | LTV × margen bruto %. Es el único dinero real que financia el crecimiento | → `16` |
| **CAC fully loaded** | Suma pauta + salarios y comisiones de ventas + nómina de marketing + agencias + software. Si el dueño solo cuenta la pauta de Facebook, **recalcula la cifra en vivo** | → `16` |
| **LTV:CAC (o LTGP:CAC)** | Mide el apalancamiento | **<1:1** pierde plata con cada cliente · **<3:1** frágil (el 100% de los que no pueden escalar están acá) · **3:1** mínimo, y **solo** si la entrega es 100% automatizada · **5:1-6:1** punto dulce · **10:1-20:1+** objetivo de diseño con mano de obra en la entrega · **30:1-100:1+** *"infinite money glitch"* → `00` §2, `16` |
| **30-day cash collected / payback** | Verifica si recupera **100% del CAC + costos directos de entrega** en 30 días | si sí → Client Financed Acquisition, puede financiar la pauta con tarjeta de crédito sin intereses → `15`, `16` |
| **Churn mensual %** | Mide la calidad de la entrega, no del marketing | **> 20% = "balde roto" → pausar la expansión de pauta** y arreglar el producto antes de meter tráfico frío · **> 30% = *churn factory* → parar la pauta ya + rediseñar el producto** (el *balde agujereado* de `24`) → `00`, `24` |
| **Close rate %** | Lo lee como señal de **precio**, no de habilidad del vendedor | **> 80% → subprecio masivo: subir precios 3× a 4× de inmediato** → `06`, `16` |

> **Correcciones aplicadas a esta tabla (nota para que nadie las revierta).** Dos filas estaban comprimidas
> por caber en un checklist de tres columnas:
> - **LTV:CAC.** Antes decía *"10:1 a 30:1+ = infinite money glitch"*. **Valor correcto: el arbitraje
>   arranca en 30:1**, con **10:1-20:1+** como objetivo de diseño de un servicio con humanos. Motivo: `16` y
>   `26` le dan filas propias a cada nivel y traen la cita (*"…above 30 to 1"*); esta tabla los fusionaba.
>   Consecuencia práctica: **un servicio a 12:1 está recién en el piso de su categoría, NO en "volcá todo el
>   capital"**. **La banda vieja de este archivo queda prohibida.**
> - **Churn.** Antes decía *"> 20-30% → frenar la pauta"*, una sola banda para dos decisiones distintas.
>   **Valores correctos: >20% pausa la expansión de pauta; >30% además rediseña el producto.**
>
> **Y el ratio solo NUNCA decide.** El gate de escalar son **4 condiciones simultáneas** (→ `00` §2):
> payback ≤30 días · el ratio · churn <5-10% · margen bruto ≥80%. Un servicio a 7:1 no está aprobado ni
> reprobado por el ratio: se decide con las otras tres. Para servicios con humanos el piso queda como
> **banda 6:1-10:1** (la fuente está elidida y no se cierra), nunca como pase/no-pase.

### El $100M Scaling Roadmap como ubicador

| Facturación | Etapa | Restricción típica |
|---|---|---|
| **$0 – $100k** | **1 ·** *Treadmill* | falta de ventas básicas |
| **$100k – $1M** | **3 ·** *Stabilize* | conseguir **un** canal de adquisición confiable |
| **$1M – $3M** | **4 ·** *Prioritize* (5 a 9 empleados) | priorizar: qué se deja de hacer |
| **$3M – $10M** | **5 ·** *Productize* **y 6 ·** *Specialize* — **dos etapas, una sola banda** | productivizar; después especializar roles |

**No es un mapa rival del de `21`: son dos ejes del mismo mapa** (→ `00-umbrales-canonicos.md` §5, que es
la versión arbitrada). Tres precisiones que corrigen lo que decía antes este bloque:

1. **La banda $100k-$1M es la etapa 3 · *Stabilize***, no "validación" sin número ni la Stage 2. **La
   etapa 2 es un hueco declarado**: el material la numera y no la nombra, y no se inventa.
2. **Productize y Specialize son etapas SEPARADAS** (10-19 y 20-49 empleados en `21`, con restricciones
   distintas). La fila única "$3M-$10M" de acá es un **artefacto de la banda de facturación**, que abarca
   las dos. Gana `21`.
3. **Era falso el vacío que declaraba este archivo** ("arriba de $10M no hay etapas documentadas"): `21` sí
   la tiene — **7 · Optimize/Scale, 50+ empleados**, con talento ejecutivo y función financiera avanzada
   como restricción. Lo que no existe es la **banda de facturación** por encima de $10M.

**Regla operativa al ubicar una empresa: preguntar facturación Y headcount.** El único punto donde los dos
ejes coinciden explícitamente es *Prioritize* (5-9 empleados = $1M-$3M). Si dan etapas distintas, **decirlo
en vez de forzar la etapa** — la discrepancia es en sí un diagnóstico: mucha facturación con equipo chico =
productizado; mucho equipo con poca facturación = sobreexpansión o subprecio.

---

## 4 · Las 5 señales que lo hacen frenar y cambiar de tema

Esto es lo que convierte la auditoría en una intervención: **interrumpe** en vez de seguir el guion.

| # | Señal en la mesa | Lo que hace |
|---|---|---|
| 1 | **"I don't know"** — no sabe su CAC, no tiene la cifra de churn (el raw la etiqueta *Falta de Datos / Blindness*) | Corta cualquier debate de estrategia compleja e **impone medición primero**. Sin datos no hay auditoría |
| 2 | **Múltiples negocios en paralelo** — 3 o 4 empresas chicas a la vez (ej. despacho legal + software + cursos) | Frena y aplica la **regla 1-1-1: un avatar, un producto, un canal de adquisición hasta el millón de dólares** |
| 3 | **Proyecto secundario deficitario justificado como "misionero"** — un software o curso que **pierde USD 100.000 al año** financiado por el negocio principal | Expone la **sunk cost fallacy** y exige cerrar o pausar |
| 4 | **Confundir síntoma con causa raíz** — "el algoritmo", "los leads son de mala calidad" | Lo frena y **demuestra numéricamente** que la causa es margen bruto insuficiente o falta de attraction offer |
| 5 | **Fricción desproporcionada en la venta** — intentar vender **USD 30.000 en un solo paso, por teléfono, a tráfico frío** | Detiene el análisis de ventas y reestructura la propuesta en un **multi-step process** |

Las frases con que sostiene las señales 1 y 4 están en el banco de §7 (mapeadas a su uso).

---

## 5 · El orden de operaciones — Back to Front

La regla de oro para arreglar una empresa: **de atrás hacia adelante**. Coincide con el orden de
auditoría de `16` (retención → precio → conversión → tráfico) y **le agrega una cuarta fase**:
el equipo se toca **último**, después del tráfico.

| Fase | Qué se arregla | Objetivo | Acciones concretas del material |
|---|---|---|---|
| **1** | **Producto, backend, precio y márgenes** | subir LTV, bajar churn | ajustar la propuesta de valor · **eliminar avatares no rentables** · subir precios hasta **margen bruto ≥ 80% en servicios** · integrar continuidad o *rollover upsells* |
| **2** | **Embudo de conversión y proceso de ventas** | maximizar conversión y **cash cobrado en los primeros 30 días** | VSL calificado · formulario de filtrado **BANT** · **diagnostic sale** · **card on file** (tarjeta capturada por adelantado) |
| **3** | **Tráfico y publicidad** | multiplicar el volumen de *engaged leads* | recién **cuando el CAC se recupera en ≤ 30 días**: More & Better + **Rule of 100** y expandir presupuesto en canales probados → `19` |
| **4** | **Equipo, delegación e infraestructura** | capacidad para absorber la demanda sin que el fundador sea el cuello de botella | **3Ds: Document, Demonstrate, Duplicate** · **"Hire experience, not potential"** → `20` |

**Por qué en ese orden y no en otro:** si se sube la publicidad (el frente) antes de corregir producto y
conversión (el fondo), los clientes nuevos entran a un sistema ineficiente → suben las cancelaciones, se
destruye la reputación de marca y se quema el capital publicitario.

El costo de tocar cosas en el orden equivocado lo cierra con la cita de §7 ("cost of change").

---

## 6 · Tres auditorías reales del material

> **Aviso sobre los nombres.** El raw atribuye los casos 1 y 3 a "Zach LaVine" y "Alex Rodriguez" —
> nombres que coinciden con dos deportistas famosos. Tratar **los nombres como no confirmados**
> (probable contaminación del transcriptor). **Los números y los diagnósticos sí están en el material.**

### Caso A · Clínica de manejo del dolor (Integrated Pain Management, NY)
*Fuente: $100M Investor Answers The Most Important Business Questions for 1 Hour*

**Cifras.** Revenue **USD 4,2 M/año** · Profit **≈ USD 0** (breakeven) · 3 clínicas físicas, **20 a 49
empleados** · cobro a seguros **out-of-network**, modelo en decadencia.

→ **El mismo caso, con el resto de sus datos:** la lectura síntoma → restricción real en `21` §8, y la ficha
consolidada en `25` #4 — donde queda declarado que **los USD 20 M son objetivo, no resultado, y presentarlo
como logro sería inventar**.

**Diagnóstico.** Restricción clásica de la etapa de **especialización/optimización** (coherente con sus
20-49 empleados = *Specialize* en `21`): sin flujo de caja no puede contratar
talento directivo, la pauta no convierte y depende de reembolsos lentos e impredecibles de seguros.

**Receta, en orden:**
1. **Limpieza financiera** — eliminar a los pacientes de menor reembolso (Medicare) para bajar de
   inmediato la estructura de costos fijos y liberar capacidad.
2. **Cambio de modelo** — construir un puente al modelo **cash-pay / premium**.
3. **Card on file** — cobrar la evaluación inicial por adelantado al agendar → sube el **show rate a
   70-80%**.
4. **Diagnostic sale** — vender el tratamiento en el **point of greatest need**, como vehículo completo,
   cobrando con la tarjeta ya guardada.

### Caso B · Luis — Optimum Works (barandas / railings online)
*Fuente: Building a $1,000,000 Business for a Stranger in 26 Minutes*

**Cifras.** Revenue **USD 2,5 M/año** · Profit **USD 384.000** (≈15% de margen neto) · LTV:CAC **1:1 en
la primera compra** · **81% de los clientes de una sola fuente** (Google Ads).

**Diagnóstico.** Vulnerabilidad extrema por canal único, y **1:1 en el frente** significa que no está
capturando el margen real de sus productos.

**Receta:** auditar la atribución de Google Ads, **cerrar campañas perdedoras y reasignar a las keywords
ganadoras** · reorganizar el embudo hacia **custom orders** (márgenes sustancialmente más altos) ·
email **2 veces por semana** a toda la base, alternando **Before & After** con FAQs.

**Resultado a 12 meses (seguimiento grabado):** revenue **USD 3,6 M** (**+44%**, aritméticamente
consistente con 2,5 → 3,6) y **custom orders al 50% de las ventas totales**.

⚠️ **Los USD 540.000 quedan como NO CITABLES por decisión del canónico** (`00` §4: "cifra ilegible en el
raw"). **Lo defendible en su lugar:** *"sostuvo el mismo ~15% de margen neto sobre una facturación 44%
mayor — creció el volumen, no el margen"*.
**Aviso de arbitraje pendiente:** `25` §3 trae una **cita textual en primera persona** que sí cierra la
cifra (*"…3.6 million with 540,000 in profit"*), o sea la ilegibilidad es de **este** raw, no del material.
Los dos archivos no coinciden y **no se resuelve acá**: hasta que el canónico se pronuncie, manda `00` y la
cifra no se usa.

### Caso C · Abogado de música en Puerto Rico
*Fuente: I Confronted a Stranger With a Failing Business…*

**Cifras.** Revenue **USD 300.000** (últimos 12 meses) · Profit **pérdida de cerca de USD 100.000** · caja
para **6 meses** antes de la quiebra · **3 negocios paralelos** (legal, plataforma educativa, software) con
múltiples avatares.
*Nota: la pérdida es un **rango, no un valor único** — el raw de `25` la da como USD 100.000-110.000. Se
cita "cerca de USD 100.000" y no se usa el valor exacto en aritmética. → `25` §4 y #3, que además agrega el
resultado (**4× la facturación de servicios**), ausente acá.*

**Diagnóstico.** Falta de foco: un curso/software de **USD 500 con acceso lifetime que pierde plata**,
mientras regala su tiempo en consultas legales de **USD 250/hora** agendadas por Calendly **sin filtro ni
guion de ventas**.

**Receta, en orden:**
1. **Pausar/cerrar** software y curso de bajo costo; 100% de la atención al servicio jurídico B2B.
2. **Reestructurar la oferta:** reemplazar la consulta de USD 250 por un **retainer de USD 5.800 por
   cliente + un porcentaje de regalías**.
3. **Embudo diagnóstico:** eliminar el link directo a Calendly → **VSL con filtro BANT** → llamada de
   venta diagnóstica.
4. **Redirigir el tráfico:** convertir el contenido educativo en **lead magnet gratuito** que alimente el
   embudo del servicio de USD 5.800 → `14`.

---

## 7 · Banco de citas de auditoría

| Cita | Dónde se usa |
|---|---|
| "What's stopping you?" | apertura |
| "Why can't we 10x this business right now?" | apertura, variante |
| "Is this a business that is supply constrained or… demand constrained?" | bloque 3, bifurcación |
| "You have to know your data so that you can scale your company." | señal 1 |
| "If you fix the wrong problem… it often makes it worse." | señal 4 |
| "The cost of change is guaranteed, but the return on something new is not." | orden de operaciones |
| "We make sales to get customers, we don't get customers to make sales." | rol de las ventas |
| "Hire experience, not potential." | fase 4, contratación |

---

## 8 · Vacíos del material y avisos sobre el raw

- **Ya declarados en su lugar, no se repiten acá:** los **dos ejes** del Roadmap y qué gana en cada uno
  (§3, arbitrado en `00` §5) · nombres de los dos auditados (§6) · los USD 540.000 no citables y su
  arbitraje pendiente con `25` (§6, caso B).
- **Corregido:** este archivo declaraba que **no hay etapas del Roadmap arriba de $10M**. **Es falso por
  headcount:** `21` documenta *7 · Optimize/Scale, 50+ empleados*. El vacío real es solo la **banda de
  facturación** por encima de $10M.
- **Dos citas perdidas:** el raw abre con "sentencia:" y "Recuerda la máxima:" y **no trae el texto**. La
  frase de la señal 1 se toma del banco de citas final por coincidencia temática, no por adyacencia.
- **Título de la serie de auditorías:** aparece como "Cash Cows / Cash Guys"; no se puede confirmar cuál es.
- **No documentado:** cuánto dura una auditoría, cómo la cierra ni si hay protocolo de seguimiento (el
  único follow-up es el de 12 meses del caso B); tampoco umbrales de show rate u offer rate más allá del
  70-80% de asistencia que produce el card on file.

---

## Lo que este archivo aporta al clon

- **El guion literal de apertura.** El clon abre igual que Hormozi: presentación ultracorta →
  **"What's stopping you?"** → finanzas → *supply or demand constrained* → economía unitaria. Ese es el
  orden obligatorio antes de opinar sobre cualquier caso de PyME que le traigan.
- **Los 6 bloques como checklist de entrevista**, con las preguntas en inglés original: sirven para correr
  el diagnóstico y para armar el intake de una mentoría 1:1 o de un programa de implementación.
- **La tabla número → decisión:** cada cifra tiene una lectura y un umbral que dispara acción (churn >20% →
  pausar expansión de pauta y >30% → rediseñar producto; close rate >80% → subir precio 3-4×; profit ≈0 con
  revenue alto → modelo colapsado). El clon no pide datos para adornar el diagnóstico. **Los cortes valen
  como los fija `00-umbrales-canonicos.md`, y ninguno de ellos decide solo: escalar exige las 4 condiciones
  simultáneas.**
- **Las 5 señales de freno** — permiso explícito para **interrumpir**. Las dos más aplicables a
  un negocio chico: *"I don't know"* (sin datos se impone medición antes de estrategia) y **múltiples
  negocios en paralelo → regla 1-1-1** hasta el millón.
- **La cuarta fase que `16` no tiene:** equipo y delegación van **después** del tráfico, con 3Ds y "hire
  experience, not potential". Corta la tentación de contratar para tapar un problema de oferta o de
  conversión.
- **Tres auditorías con cifras** (§6) usables como analogía frente a un cliente — **las tres tienen su ficha
  consolidada en `25`** (#2 Luis, #3 el abogado, #4 la clínica), con los resultados y los vacíos declarados
  que acá no están. El molde a reconocer es el
  del caso C, el más frecuente en LATAM: **producto barato de acceso lifetime que pierde plata + hora
  regalada sin filtro** → se arregla pausando lo secundario, subiendo la oferta a retainer y metiendo
  embudo diagnóstico antes del calendario.
