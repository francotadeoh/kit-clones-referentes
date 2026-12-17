# 21 · Theory of Constraints: encontrar la restricción

**Capa 3 · Diagnóstico** · extraído 2026-07-29 · fuente: *$100M Offers*, *$100M Leads*, *$100M Money Models*,
masterclasses de Acquisition.com (vía notebook)

Un negocio convierte insumos en caja. En cualquier momento hay **una sola** restricción dominante que fija
el throughput. El resto es ruido.

> **"A business will grow up to its constraint and then it will grow no longer."**

Este archivo es el **instrumento de triaje**: las preguntas, su orden y los umbrales que disparan una
decisión. La auditoría numérica (retención → precio → conversión → tráfico) está en `16`; acá va **cómo se
elige qué mirar antes de mirar los números**.

**Umbrales canónicos:** ver `00-umbrales-canonicos.md` — ante discrepancia, manda ese archivo.

---

## 1 · El bucle de 5 pasos

```
1. DIAGNOSTICAR  →  2. AISLAR LA restricción  →  3. ATACAR con foco total
   (preguntas)        (un solo cuello)             (pausar todo lo demás)
        ↑                                                  ↓
5. REPETIR con la siguiente  ←  4. DEJAR CRECER hasta el próximo quiebre
```

| Paso | Qué se hace | Criterio de salida |
|---|---|---|
| **1 · Diagnosticar** | Leer el negocio **back to front**, sobre el mapa de métricas. No por entusiasmo ni por idea nueva | está identificado dónde está la fricción principal |
| **2 · Aislar** | Buscar el **mayor drop-off** del embudo, o donde el retorno por unidad de esfuerzo sea masivamente superior | hay **una** restricción nombrada, no tres |
| **3 · Atacar** | Volcar capital, tiempo y talento ahí. Aceptar explícitamente las "oportunidades perdidas" | la restricción cede |
| **4 · Dejar crecer** | El sistema se libera: **growth spike** automático | el volumen nuevo choca con un límite nuevo |
| **5 · Repetir** | Destrabar A crea B: **ping-pong permanente entre demanda y capacidad** | nunca cierra, es el trabajo del CEO |

Costo de saltear el paso 1: *"you just doing more stuff automated does not make you more money"*.
Costo de errar el paso 2: **"If you fix the wrong problem… it often makes it worse."**

---

## 2 · Las preguntas de triaje (el activo central de este archivo)

Orden operativo de uso (el raw las lista como conjunto, no como secuencia: el orden lo fija este archivo).
Por qué se pregunta en vez de opinar: **"The person asking the questions is the one who's in control."**

**Trazabilidad:** el raw nombra las seis preguntas con el cuerpo vacío y suelta tres textos en su banco de
citas final. El emparejamiento nombre ↔ texto que sigue es **temático, no por adyacencia**.

**1 · Pregunta magistral de escalado** — abre el diagnóstico:
> **"Why can't we 10x this business right now?"**

La respuesta espontánea del dueño **es** la hipótesis de restricción. Se anota literal y se verifica contra
la matemática (§5).

**2 · La prueba del doble de presupuesto** — separa restricción de demanda de restricción de oferta:
> **"If you doubled your ad budget tomorrow… would you be able to double your sales?"**

El filo está en la segunda mitad: duplicar las ventas **o armar un quilombo imposible de manejar**.

| Respuesta | Restricción | Qué NO hacer |
|---|---|---|
| "Sí, podría absorberlo" | **Demanda** (falta atención/clientes) | seguir contratando o documentando procesos |
| "Se me haría un quilombo" | **Oferta / capacidad** | subir el gasto en pauta |

**3 · Filtro de actividades** — se aplica a cada iniciativa en curso, para matar todo lo que no toca la
restricción:
> **"If it doesn't lead up to one of these four things…"** *(why are you doing it)*

**Aviso — vacío del material:** el raw **no enumera cuáles son esas "four things"**. No se completan acá: el
clon la usa como filtro genérico ("¿esto mueve la restricción o no?") y declara faltante la lista de cuatro.

**Aviso — tres preguntas sin texto en este raw; dos ya están cubiertas en `22`:**
- `Clasificación Macro` (supply vs. demand) → texto disponible en `22`: *"Is this a business that is supply
  constrained or… demand constrained?"*. El clon la usa desde ahí; **no la declara faltante**.
- `Resistencia del Sistema` → candidato: la apertura de `22`, *"What's stopping you?"*. Emparejamiento
  **no confirmado**.
- `Esencia de Producto` (eliminar complejidad) → **vacío real**: no hay texto ni en este raw ni en `22`.
  No se inventa.

**Sesgo de método a respetar al diagnosticar:** **"Details are death traps."** (el raw la trae en el banco de
citas, sin contexto; acá se usa como regla de altura del diagnóstico). El triaje se resuelve al
nivel del sistema (¿tráfico, conversión, precio o retención?) antes de bajar a detalle táctico.

---

## 3 · Las dos familias, y el orden en que aparecen al crecer

| Familia | Definición | Síntoma |
|---|---|---|
| **Supply constraint** | Más demanda de la que se puede atender | falta gente, capacidad instalada o infraestructura |
| **Demand constraint** | Capacidad ociosa, faltan compradores | agenda con huecos, vendedores sin llamadas |

**Etapas del `$100M Scaling Roadmap`** — las restricciones no son caóticas: son patrones por tamaño de
equipo.

| Etapa | Equipo | Restricción dominante típica |
|---|---|---|
| **1 · Treadmill** | 0 a 1 (solopreneur) | tiempo del fundador + falta de prospección/promoción inicial |
| **3 · Stabilize** | 1 a 4 empleados | ciclo de conversión de caja + tiempo perdido con leads no calificados |
| **4 · Prioritize** | 5 a 9 empleados | **avatar y producto**: vender a demasiados tipos de cliente (→ `07`) |
| **5 · Productize** | 10 a 19 empleados | **LTV bajo / falsa continuidad**: se van por falta de backend (→ `15`, `16`) |
| **6 · Specialize** | 20 a 49 empleados | caída de eficiencia de ventas + límite de la red personal para contratar |
| **7 · Optimize/Scale** | 50+ empleados | talento ejecutivo (C-Suite) + función financiera avanzada |

**Aviso — laguna en el raw:** la **Stage 2 no aparece** (salta de 1 a 3) y los nombres no vienen citados en
inglés. `22` trae el mismo roadmap **por facturación** (0-100k *Treadmill* · **100k-1M: conseguir un canal de
adquisición confiable** · 1M-3M *Prioritize* · 3M-10M *Productize/Specialize*) y aclara que el material lo
llama **mapa de 10 etapas**.

> **Arbitraje (→ `00-umbrales-canonicos.md` §5).** No son dos mapas rivales: son **dos ejes del mismo mapa**,
> y las etapas nombradas y numeradas salen de esta tabla (headcount). Tres correcciones que mandan sobre lo
> que decía antes este aviso:
> 1. **La banda USD 100k-1M NO es la Stage 2: corresponde a Stage 3 · *Stabilize*** (1-4 empleados). La
>    **Stage 2 queda como hueco declarado** — el material la numera y no la nombra, y no se inventa.
> 2. **Productize (10-19) y Specialize (20-49) son etapas SEPARADAS.** La banda única "USD 3M-10M" de `22` es
>    un **artefacto de la banda de facturación**, que abarca las dos. Gana esta tabla.
> 3. **El único punto donde los dos ejes coinciden explícitamente es Prioritize** (5-9 empleados = USD 1M-3M).
>
> **Regla operativa:** preguntar **facturación Y headcount**. Si dan etapas distintas, **decirlo en vez de
> forzar la etapa**: la discrepancia es en sí un diagnóstico (mucha facturación con equipo chico =
> productizado; mucho equipo con poca facturación = sobreexpansión o subprecio).

**Uso en un negocio chico:** la mayoría de las PyMEs de LATAM están en **Stage 1 y 3**; una marca
personal que vende formación, en Stage 3-4. Eso predice la restricción antes de la primera pregunta:
tiempo del fundador, caja, leads no calificados y **demasiados avatares**.

---

## 4 · Las 6 restricciones de modelo

Etiqueta del material: *The Six Horsemen of Business Stagnation* (nombre tal como figura en la respuesta;
no viene con cita textual en inglés que lo respalde).

| # | Restricción | Qué la delata |
|---|---|---|
| 1 | **Serving too many avatars** | falta de especialización que destruye la eficiencia de entrega |
| 2 | **Underpriced / mispriced** | cobrar tan poco que no se puede financiar adquisición ni talento (→ `06`) |
| 3 | **Overextension** | crecer por ego: sucursales o productos nuevos sin haber validado el modelo central |
| 4 | **Compensation** | sueldos fijos altos sin alineación con rentabilidad o desempeño (→ `20`) |
| 5 | **Single product / backend gap** | adquirir clientes y no tener oferta superior para subir el LTV (→ `15`) |
| 6 | **No data / no metrics** | operar a ciegas, sin medir conversión ni retención |

---

## 5 · Restricción real vs. síntoma visible

Regla: **el síntoma es lo que el dueño siente; la restricción es lo que la matemática prueba.**

| Síntoma visible (lo que dice el dueño) | Restricción real (lo que prueba el número) | Números del caso |
|---|---|---|
| "los anuncios en Meta no funcionan" / "la pauta dejó de funcionar, el lead subió a **USD 50**" | **churn alto / LTV bajo**: no puede pagar el CAC de mercado porque el cliente genera solo **USD 40 en los primeros 30 días**. Falta attraction offer o upsell inmediato (→ `15`) | 50 vs. 40 |
| "mis empleados son irresponsables" / "los nuevos vendedores son malos" | **no hay guion documentado ni role-play diario** (3Ds: Document, Demonstrate, Duplicate → `20`) | — |
| "no tenemos caja para expandirnos" | **la función financiera está desatendida**: se opera sin visibilidad de flujo de caja | ver las 30 sucursales (§8) |
| el equipo de medios no iba a la oficina: se leyó como falta de motivación y cultura | **la velocidad de upload** de la oficina era lenta | oficina de **USD 1M** desaprovechada; **Google Fiber USD 120.000** y volvieron |

La última fila es la munición más útil: **infraestructura disfrazada de problema de actitud.** Frena el
reflejo de culpar a la gente.

---

## 6 · Por qué trabajar fuera de la restricción rinde cero

El throughput lo fija **exclusivamente** la capacidad del cuello. Plata, tiempo o talento en cualquier otro
tramo devuelven **cero**.

| Analogía | Mecánica | Qué enseña |
|---|---|---|
| **The Water Pipe** | 4 tramos: tres de **10 pulgadas**, el central de **1**. Agrandar los de 10 a **20** no sube el caudal: **sube la presión sobre el de 1 hasta romperlo** | mejorar lo que ya está bien puede **destruir** el sistema |
| **The Leaky Bucket** | churn alto = balde agujereado; más marketing = más agua | se derrocha más rápido (→ `16`) |
| **The Highway Lanes** | 4 carriles reducidos a 1: ampliar los previos de **4 a 8** solo hace que más autos lleguen antes | empeora la congestión |
| **The Weakest Link** | la cadena aguanta lo que aguanta el eslabón más débil | reforzar los fuertes no agrega capacidad |
| **The Chef without Eggs** | el mejor chef, cocina de alta tecnología, sin huevos: no produce nada | **el insumo faltante paraliza el talento**: contratar mejor no resuelve un insumo ausente |

→ **El balde agujereado no se desarrolla acá.** La misma imagen y el mismo argumento están en `13` §1
(referidos − churn) y `16`; el **instrumento completo** —los 3 tests previos a aprobar gasto en pauta, la
curva de churn por cohorte y los 10 mecanismos de retención— está en `24`, y los cortes que disparan la
decisión, en `00-umbrales-canonicos.md`.

---

## 7 · ICE Framework — cómo se prioriza qué atacar

Una vez identificada la restricción hay varias soluciones candidatas. Se puntúan.

| Variable | Pregunta | Escala |
|---|---|---|
| **I — Impact** | ¿qué tan grande es el resultado comercial si el test funciona? | **1 a 10** (o %) |
| **C — Confidence** | ¿qué tan seguro estoy de que funciona, **con datos previos**? | **1 a 10** |
| **E — Ease** | ¿qué tan rápido y con qué pocos recursos se ejecuta? | **1 a 10** |

**Procedimiento:**
1. Toda idea o hipótesis de crecimiento va anotada a una hoja única — la **GROWTH sheet** (en mayúsculas).
2. Cada idea para aliviar la restricción se puntúa en los tres factores.
3. Se ordena de mayor a menor puntaje acumulado.
4. **Se ejecuta primero** lo que es Alto Impacto + Alta Certeza + Alta Facilidad (las victorias rápidas).
5. **Umbral de descarte:** costo de cambio alto + beneficio dudoso = se descarta. Para justificar el costo
   fijo de alterar la operación hace falta potencial de **≥ +20% de retorno**.

**Vacío declarado:** no hay fórmula de agregación (¿suma o producto?) ni puntaje mínimo de ejecución más
allá del +20%.

---

## 8 · Los 5 casos donde encontró y rompió la restricción

| Caso | Lo que el dueño creía | La restricción real | Movimiento | Resultado |
|---|---|---|---|---|
| **Empresa de medios, 40M+ suscriptores** | "el problema es operativo, hay que sistematizar la producción de video" | **97/100 en capacidad de medios, 0/100 en productos para vender**. Solo monetizaban AdSense | diseñar e integrar productos propios para la audiencia | multiplicación inmediata de ingresos (sin cifra dada) |
| **Clínica de manejo del dolor, Nueva York** | "no hay caja para contratar dirección" | modelo de cobro: seguros **out of network**, reembolsos bajos y tardíos | eliminar los programas de menor reembolso (Medicare), bajar costos fijos de entrega, pasar a modelo **cash-based** con venta diagnóstica y **card on file** | **USD 4,2M con 3 oficinas y utilidad neta ≈ 0 → objetivo USD 20M** |
| **Cadena de 30 sucursales** | "no puedo abrir más locales por flujo de caja" | las sucursales **eran rentables**; el contador no entregaba reportes a tiempo → el CEO operaba a ciegas y decidía con miedo | reemplazar la contabilidad por una función financiera que midiera caja en tiempo real | pasó a abrir **2 a 3 ubicaciones por mes** después de **2 trimestres estancado** |
| **Empresa de 8 cifras (portfolio Acquisition.com)** | "hay que traer más volumen" | mayor pérdida de prospectos en la **landing page** | cambiar **solo el headline**. Sin tocar anuncios ni oferta | **+62% en booking rate**, con facturación **> USD 10M** |
| **Corey — purificación de aire, USD 2,5M de facturación** | "los leads calificados están carísimos y limitan la pauta" | **estaba subpreciado** para el nivel de servicio | **subir precios 23%** | close rate se mantuvo alto, subió el margen bruto, y eso **financió más tráfico pago** |

**Aviso:** el raw atribuye la clínica de Nueva York a *"Zach LaVine"* — nombre no verificable, probable
contaminación del transcriptor (`22` marca lo mismo). Números y diagnóstico se conservan; **el nombre no
se usa**.

**Remisiones de estos casos (el mismo caso, en tres archivos):** la **clínica de dolor de NY** tiene la
receta en 4 pasos y las cifras de contexto en `22` §6 A, y la ficha consolidada en `25` #4 — donde además
queda declarado que **los USD 20 M son objetivo, no resultado**. La **cadena de 30 sucursales** aparece
también en §5 de este archivo (fila "no tenemos caja para expandirnos"), es el mismo caso.

---

## 9 · Cómo lo corre el clon (orden operativo)

```
1. "Why can't we 10x this business right now?"  → hipótesis del dueño, textual
2. Prueba del doble de presupuesto              → ¿supply o demand?
3. Etapa por tamaño de equipo ($100M Roadmap)   → restricción esperable
4. Chequear las 6 restricciones de modelo       → cuál está activa
5. Síntoma vs. matemática (§5)                  → descartar el síntoma
6. Recién acá, la auditoría numérica de 16      → retención → precio → conversión → tráfico
7. ICE sobre las soluciones candidatas          → una sola, la de arriba
8. Filtro de actividades                        → matar todo lo que no toca la restricción
```

**Choque con `22`:** el guion de auditoría en vivo pide **las finanzas (bloque 2) antes de nombrar la
restricción (bloque 3)**. Regla de desempate: si el dueño ya trajo números, manda el orden de `22`; esta
secuencia es para cuando todavía no hay un solo dato sobre la mesa.

---

## Lo que este archivo aporta al clon

- **Abre cualquier consulta con dos preguntas textuales y en orden:** *"Why can't we 10x this business
  right now?"* y la prueba del doble de presupuesto. La segunda es un **clasificador binario** que decide,
  en una sola respuesta, si el próximo movimiento es traer clientes o dejar de traerlos.
- **La regla de una sola restricción**, que le da licencia al clon para **rechazar el "dame un plan de 10
  puntos"** y devolver un solo movimiento.
- **El mapa de etapas por tamaño de equipo**: predice la restricción de una PyME sin tener un solo
  número (0-1 y 1-4 empleados → tiempo del fundador, caja, leads no calificados).
- **Las 6 restricciones de modelo como checklist**, con dos que pegan en un negocio chico de servicios:
  *serving too many avatars* y *backend gap*.
- **La tabla síntoma → restricción real:** traduce las quejas más frecuentes ("la pauta no funciona", "mi
  gente no rinde", "no tengo caja") en la causa a atacar.
- **Las 5 analogías** para desarmar el "si lo mejoro, mejora todo": agrandar el tramo bueno **no sube el
  caudal, sube la presión hasta romper el angosto**.
- **ICE + umbral de descarte (+20% mínimo para justificar un cambio de alto costo)** y la GROWTH sheet:
  convierte "tengo diez ideas" en una lista ordenada con una sola arriba.
- **Cinco casos con números para justificar un movimiento chico** en vez de un plan grande: el techo es
  **+62% de booking rate cambiando solo el headline**, sin tocar oferta ni pauta.
- **Los vacíos que el clon admite en vez de rellenar:** las "four things" del filtro de actividades, la
  `Pregunta de Esencia de Producto` y la **Stage 2 del roadmap — numerada y sin nombre, hueco declarado**
  (la banda USD 100k-1M **no** es su candidata: es Stage 3 · *Stabilize*, → `00` §5). Las otras dos preguntas
  sin texto se resuelven vía `22`.
