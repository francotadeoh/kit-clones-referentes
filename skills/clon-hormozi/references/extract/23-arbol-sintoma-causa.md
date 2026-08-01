# 23 · Árbol síntoma → causa

**Capa 3 · Diagnóstico** · extraído 2026-07-30 · fuente: dos consultas de triaje al notebook (raws `23a` y
`23b`), ocho síntomas formulados en lenguaje de dueño de PyME. El único libro que los raws nombran
explícitamente es ***$100M Money Models*** (cadencia de cobro, síntoma 4); el resto de los pasajes viene sin
atribución de obra.

Este archivo es el **instrumento de triaje de entrada**: alguien dice una frase —"tengo tráfico y no vendo",
"me estanqué"— y acá está a qué causa mirar, **con qué número se confirma**, qué se arregla y **en qué
orden**. No desarrolla los frameworks: los llama. La secuencia de auditoría en vivo está en `22`, el bucle de
restricción única en `21`, la economía unitaria en `16`, la retención en `24`.

**Umbrales canónicos:** ver `00-umbrales-canonicos.md` — ante discrepancia, manda ese archivo. Este archivo
tiene **cinco puntos donde el raw contradice al canónico**; están marcados ⚠ en su sección y listados en §10.

---

## 1 · Tabla de entrada — se escanea en 10 segundos

| "Me pasa que…" | Causa probable que señala el material | Primer número a pedir | § |
|---|---|---|---|
| **"Tengo tráfico y no vendo"** | embudo con fuga: falta de conversión, incongruencia anuncio ↔ página, o cero lead magnet que convierta tráfico frío en *engaged lead* | **tasa clic → cliente** (*click-to-close*) y **opt-in %** | §2 |
| **"La gente dice que es caro"** | desequilibrio de la **Value Equation**: valor percibido por debajo del precio. O commodity sin diferenciar, o avatar sin poder de compra | **close rate** (¿está debajo de 30%?) | §3 |
| **"Los leads son de mala calidad"** | falta de calificación y de **fricción intencional** en la captación — o el proceso comercial es lento/flojo y se culpa al lead | **show rate** (¿≥70%?) y **offer rate** | §4 |
| **"Los clientes se van a los pocos meses"** | producto mediocre, *overwhelm*, u onboarding deficiente en las **primeras 24-48 h** | **churn mensual %** | §5 |
| **"Me cuesta cada vez más caro adquirir un cliente"** | **boca a boca negativo oculto**, o LTGP insuficiente para financiar la adquisición | **Δ CAC contra Δ CPM** del mismo período | §6 |
| **"Vendo pero no me queda plata"** | subprecio, sobrecompensación de la entrega, o avatar de bajo valor con margen destruido por trabajo manual | **margen bruto %** | §7 |
| **"Crecí y ahora no doy abasto"** | **restricción de oferta**: la demanda superó la capacidad de entregar sin romper la calidad | la **prueba del doble de presupuesto** (pregunta, no número) | §8 |
| **"Me estanqué, no crezco más"** | chocó contra su **restricción única** (tráfico · conversión · precio · churn), o sobreextensión, o **altas = bajas** | **altas contra bajas del mes** | §9 |

**Regla de uso.** Se pide **el número antes de opinar** — el síntoma es lo que el dueño siente, la causa es lo
que prueba la matemática (→ `21` §5). Si el número no existe, el diagnóstico se suspende y se impone medición
(señal 1 de `22`).

---

## 2 · Síntoma 1 · "Tengo tráfico y no vendo"

**Causa.** Embudo con fuga (*leaky funnel*) por falta de conversión. Tres variantes que el material separa:
(a) la conversión misma, (b) **incongruencia de mensaje** entre el anuncio y la página de destino, (c)
ausencia de **lead magnet** que construya confianza inicial y convierta tráfico frío en *engaged leads*.

**Cómo se confirma.**
- **Tasa clic → cliente** (*click-to-close*) o **opt-in rate**. El caso del material: **1.800 clics → 8 ventas
  = 0,4%** (exacto 0,44%; el raw redondea, la aritmética cierra). El raw lo llama "el caso de Ashley" ⚠ **sin
  apellido ni empresa**: probablemente Ashley Capps / AC Styles (`25` #1, `14`), pero **este raw no lo
  confirma** — no atarle los USD 309.000/año ni el 16:1 de esa ficha.
- **Referencia de opt-in:** una página de captura sana convierte **20% a 50% del tráfico calificado** →
  `00` (que agrega "a veces 60%", y el corte de acción: **debajo de 20-30% se rediseña titular y propuesta de
  valor**, no se compra más tráfico).

**Qué se arregla y en qué orden.**
1. **Meter un lead magnet específico** — solución gratis a un problema **estrecho**, para capturar *engaged
   leads* y construir la confianza que el tráfico frío no tiene → `14`.
2. **Alinear la congruencia del frame** — que la promesa del anuncio coincida **exactamente** con la landing
   y con la oferta.
3. **Sacar fricción del checkout / VSL** — simplificar la compra y recién ahí ajustar la oferta central.

> Lo que este orden prohíbe: empezar por rehacer la oferta. La oferta se toca **tercera**, después de la
> captura y de la congruencia.

**Cita.** *"the bottleneck was her conversion rate… clicks that actually turned into customers"*

---

## 3 · Síntoma 2 · "La gente dice que es caro"

**Causa.** Desequilibrio de la **Value Equation**: el valor percibido está por debajo del precio (→ `05`).
Tres disparadores concretos: el producto se vende **como commodity**, sin diferenciación; se le vende al
**avatar equivocado** (sin poder adquisitivo); o **no se ponen otras variables sobre la mesa** y el cliente
solo tiene el precio para comparar.

**Cómo se confirma.**
- **La pregunta en la llamada:** *"Is this a lot of money to you?"* → el guion completo del manejo de esa
  objeción, en `18`.
- **Auditoría de avatar:** ¿tiene *purchasing power* real?
- **Close rate.** Debajo de **30%** el problema **no es el precio**: es habilidad de ventas, estructuración
  del valor de la oferta o selección de cliente. Coincide con **`06` §2** (<30% = avatar equivocado o guion
  fallado, **no bajar el precio**); este raw agrega la **estructuración del valor** como tercera causa.
  La escalera completa close rate → múltiplo de precio está en **`06` §2** (`00` solo tabula el escalón
  >80% → ×3-4; los escalones de abajo son de `06`).

**Qué se arregla y en qué orden.**
1. **Optimizar la Value Equation** — subir Dream Outcome y Perceived Likelihood of Achievement, bajar Time
   Delay y Effort & Sacrifice → `05`.
2. **Meter anclas de precio y bonos** — mostrar primero la opción cara para provocar **el Gasp** y que la
   oferta central se lea accesible → `06` §2 (ancla de 5× a 10×), `10`.
3. **Filtrar el avatar** — reorientar el marketing a clientes con poder de compra real.

> El orden es la doctrina: **el precio se defiende con valor antes que con descuento**, y el avatar se toca
> último porque es el cambio más caro de los tres.

**Cita.** *"Customers will always go to price if you don't give them any other variables…"*

---

## 4 · Síntoma 3 · "Los leads son de mala calidad"

**Causa.** Falta de calificación y de **fricción intencional** en la captación. O, del otro lado, deficiencia
del equipo comercial y lentitud en el primer contacto. El material es explícito en la lectura de fondo:
**culpar a los leads suele ser la excusa para no admitir una falla del proceso comercial o del filtro
inicial** (misma doctrina que `31` §4).

**Cómo se confirma.** Tres números, en este orden:
- **Show rate < 70%** → asistencia por debajo del benchmark mínimo (`26`: 70% para cualquier negocio con
  citas; el caso auditado ahí estaba en 49%).
- **Offer rate < 80%** → no se llega a presentar la oferta. **Lectura no obvia de `26`: un offer rate bajo
  acusa a la segmentación publicitaria, no al guion** — se están agendando prospectos no calificados.
- **Speed to contact > 60 segundos** → `00` §8.1 (*responder dentro del primer minuto multiplica la
  conversión por 4 o más*; **nunca dar las dos cifras del estudio juntas**).
- **Filtro BANT** (Budget, Authority, Need, Timing) sobre los prospectos → `07`, `14`.

**Qué se arregla y en qué orden.**
1. **Ajustar el *callout* del anuncio** — declarar explícitamente **a quién se busca y a quién NO**. Es el
   filtro más barato y el único que actúa antes de que el lead exista.
2. **Agregar calificación y fricción intencional** — preguntas de ingreso/presupuesto/BANT en el formulario
   de captura.
3. **Optimizar velocidad y seguimiento** — llamar en menos de 60 segundos, **doble marcado** (*double dial*)
   y reestructurar el guion de discovery → `17`.

**Cita.** *"add qualification and friction so the extra volume self-selects"*

---

## 5 · Síntoma 4 · "Los clientes se van a los pocos meses"

**Causa.** Producto o servicio mediocre (el material lo llama *"mediocre sandwich"*), **sobrecarga**
(*overwhelm*) de información o de trabajo, u **onboarding deficiente en las primeras 24 a 48 horas**
post-compra. El desarrollo completo —curva por cohorte, 10 mecanismos, Activation Point— está en `24`.

**Cómo se confirma.**
- **Churn mensual = cancelaciones / clientes totales.**
  ⚠ **El raw da "supera el 20%-30%" como una sola banda.** El canónico separa **dos decisiones distintas**:
  **>20% pausar la expansión de pauta** · **>30% parar la pauta ya + rediseñar el producto** (`00` §1).
  **Manda el canónico**; la banda comprimida de este raw no se usa.
  ⚠ El raw agrega **">10% en servicios B2B / grupos de calidad"** como corte. En `24` ese <10% es el
  **benchmark de los *good groups* de Skool, no un umbral que dispare decisión**, y en `00` la franja 10-18%
  está declarada **zona sin criterio**. Se usa como comparación, nunca como alarma.
- **Entrevista de salida — las dos preguntas textuales:** *"Why did you cancel?"* y *"What would it take for
  me to make this right?"*
  → **esto llena un vacío declarado en `24` §10** ("cero guiones textuales de preguntas: ni *exit
  interview*"). El mecanismo y su rendimiento (salva **1/3**) ya estaban ahí; **el texto de las preguntas
  entra por acá**.

**Qué se arregla y en qué orden.**
1. **Pausar la pauta masiva.** Se tapa el balde antes de meter más agua. Nada de lo que sigue tiene sentido
   con el grifo abierto.
2. **Reestructurar las primeras 24-48 h** — reconfirmar la decisión de compra y forzar una **victoria rápida
   dentro de los primeros 7 días** (*fast time to value*) → `24` (Activation Point, con victorias medibles).
3. **Eliminar la sobrecarga** — sacar entregables innecesarios y perseguir **densidad de valor por segundo**.
   Casi siempre es **eliminar, no agregar**.
4. **Cambiar la cadencia de cobro** — de mensual a **trimestral o anual**, para estirar la ventana con la que
   el cliente evalúa (*$100M Money Models*). Los números de esa palanca (Profitwell: **10,7% mensual · 5,0%
   trimestral · 2,0% anual**) están en `24` y `15`.

**Cita.** *"they're just going to fall out the back end"*

---

## 6 · Síntoma 5 · "Me cuesta cada vez más caro adquirir un cliente"

**Causa.** Dos causas distintas que se confunden todo el tiempo:
- **(A) Boca a boca negativo oculto.** Los prospectos preguntan por vos y alguien les dice que no compren.
- **(B) Falla del *money model*:** el cliente **no genera suficiente beneficio bruto (LTGP)** para financiar
  su propia adquisición. Cita alternativa del raw para esta variante: *"leads costing too much is rarely
  ever an issue"*.

**Cómo se confirma.** El discriminador es la **comparación de pendientes**, no el nivel del CAC:
- **CPM +10% pero CAC ×2 o ×3 → es boca a boca negativo.** `00` y `16` traen la señal solo en cualitativo
  ("el CAC sube más rápido que los CPM"); **las magnitudes ya están en `24` §2 test 3, con estos mismos
  valores.** Este raw las **corrobora desde una segunda consulta**, no las estrena.
- **LTGP:CAC por debajo de 3:1**, o **CAC no recuperado en los primeros 30 días** → economía unitaria rota
  → `00` §2, `16`.
- **La pregunta:** *"¿cuánto dinero bruto genera un cliente en sus primeros 30 días?"*

**Qué se arregla y en qué orden.**
1. **Pausar la pauta masiva y reparar el producto/servicio.** Detener la fuga de reputación primero;
   invertir en la entrega hasta que la experiencia produzca testimonios.
2. **Subir el precio y estructurar el money model** — upsells inmediatos o pagos por adelantado, hasta
   lograr **Client Financed Acquisition en menos de 30 días** → `15`, `00` §1.
3. **Calificar y restringir el avatar** — modificar los anuncios para **ahuyentar al cliente problemático**
   que destruye la reputación y atraer **solo al 20% con mayor poder adquisitivo** (la cifra es del raw).

> Nota de lectura: el paso 3 no es "segmentar mejor" en abstracto. Es **usar el anuncio como repelente**: el
> mismo mecanismo que el *callout* del síntoma 3, acá al servicio de la reputación.

**Cita.** *"your cost to acquire customers will continue to rise disproportionately from the cost of CPMs"*

---

## 7 · Síntoma 6 · "Vendo pero no me queda plata"

**Causa.** Tres, y se descartan con un solo número cada una: **subprecio**, **sobrecompensación de la
entrega** (nómina, comisiones o *revenue share* excesivos) o **avatar de bajo valor** con margen destruido
por trabajo manual.

**Cómo se confirma.**
- **Margen bruto.** Servicios y educación **≥80%**; producto físico **30-40%** → `00`. Debajo del 80% en
  servicios hay problema severo de precio o de costo directo de entrega.
- **Close rate.** ⚠ El raw dice **">60% o >80% → subpreciado, de 2× a 4× por debajo del precio óptimo"**,
  fusionando dos escalones. La escalera canónica no se comprime: **>80% → subir ×3 a ×4** · **60-80% → ×2 a
  ×3** (`06` §2 tiene la escalera completa; `00` tabula solo el escalón >80%). **Manda la escalera**; el
  "2× a 4×" de este raw no se cita.
- **La pregunta:** *"¿estoy a máxima capacidad de clientes o de trabajo y aun así no me queda plata a fin de
  mes?"* Si la respuesta es sí, el diagnóstico ya está hecho.

**Qué se arregla y en qué orden.**
1. **Subir precios inmediatamente** — regla **+20% cada 5 ventas cerradas** (5-a-5-a-5 → `06` §3, `00`).
   ⚠ **Criterio de parada:** este raw dice "hasta que la conversión baje al **30-40%**"; el canónico dice
   "hasta que **conversión × precio** empiece a caer". No son incompatibles —el 30-40% es el *sweet spot* de
   la escalera de close rate— pero **el que decide es el canónico**; el 30-40% se usa como señal de que ya
   se está cerca del techo.
2. **Reestructurar comisiones y costos directos de entrega** — recortar los % de ingresos excesivos pagados
   a empleados o proveedores → `20`.
3. **Reorientar la captación a un avatar de alto valor** — dejar de venderle a clientes insolventes y
   reestructurar la propuesta para quien **compra tiempo antes que precio** → `07`.

**Cita.** *"If you are at full capacity and you aren't making money… raise your price."*

---

## 8 · Síntoma 7 · "Crecí y ahora no doy abasto"

**Causa.** **Restricción de oferta / capacidad** (*supply constraint*): la demanda superó la capacidad
operativa o la infraestructura de entrega sin destruir la calidad. Es la mitad "buena" de la bifurcación
que abre toda auditoría (`22` bloque 3, `21` §3) — y el material es tajante en que **las dos restricciones
no coexisten**.

**Cómo se confirma.**
- **La prueba del triaje:** *"si mañana duplicara mi presupuesto publicitario o mi volumen de prospección,
  ¿duplicaría las ventas o crearía un desastre operativo inasumible?"* Si crea un desastre → **problema de
  oferta**. Es la misma prueba del doble de presupuesto de `21` §2; no se desarrolla acá.
- **Indicadores operativos:** lista de espera activa · **calendarios ocupados al 100%** · rechazo de clientes
  · demoras en los tiempos de respuesta.
  Nota de calibración: `26` fija **70% de ocupación de calendario** como objetivo en venta telefónica —
  el 100% que acá se lee como síntoma **es exactamente el número que allá está desaconsejado**.

**Qué se arregla y en qué orden.** El orden es el argumento entero de esta sección:
1. **Subir precios drásticamente (*price surge*).** Es **la solución inmediata de menor riesgo**: reduce
   levemente el volumen, sube el margen y la caja, y **elimina la sobrecarga de un día para el otro**.
   ⚠ El raw **no da múltiplo** para este aumento (dice "drásticamente") ni **cuánto volumen se pierde**
   ("levemente"). No inventarle número: si hay close rate, se usa la escalera de `06`.
2. **Cambiar la proporción de entrega** (*service delivery ratio*) — pasar de 1-a-1 a **1-a-varios** o grupo
   chico, o estandarizar/productivizar con plantillas y procesos → es mover el **Delivery Cube** (`00` §5,
   `08`), empezando por la dimensión de atención personal.
3. **Contratar y entrenar entrega** — recién con la caja del punto 1: reclutar, incorporar y capacitar para
   eliminar la dependencia de la ejecución del fundador (*keyman risk*) → `20`.

> Que contratar vaya **tercero y financiado por el aumento** es el orden completo: primero se cobra mejor,
> después se rediseña la entrega, y solo al final se suma gente. Es la misma cuarta fase de `22` §5.

**Cita.** *"you can either have too few customers or too little capacity but never both"*

---

## 9 · Síntoma 8 · "Me estanqué, no crezco más"

**Causa.** Tres, y hay un número que las separa:
- **(A)** El negocio chocó contra su **restricción única**, en una de las **4 palancas: tráfico, conversión,
  precio o churn**.
- **(B) Sobreextensión / síndrome del objeto brillante** — tiempo y plata dispersos en proyectos y productos
  nuevos en vez de resolver el cuello del negocio central (→ `02` §1, `27` #6-7).
- **(C) Altas = bajas** (*joins = cancels*): el negocio **reemplaza clientes en lugar de acumularlos**.

**Cómo se confirma.**
- **Equilibrio de MRR:** contar **clientes nuevos contra clientes cancelados del mes**. Si empatan, no hay
  problema de tráfico: hay problema de retención disfrazado de estancamiento. **Es el test más barato de los
  ocho síntomas** y el que más rápido reordena la conversación. Es el **test 1 de `24` §2** (*joins* vs.
  *cancels*), con su regla de decisión ya escrita ahí: plano o negativo → **más pauta no cambia nada**.
- **La pregunta de desrestricción:** *"¿qué se rompería primero, o qué me impediría multiplicar por 10 la
  facturación ahora mismo?"* → `21` §2.
- **Auditoría de foco:** ¿opera **más de un avatar, una oferta o un canal** de adquisición?
  ⚠ El raw pone el corte en **"antes del millón o los tres millones anuales"**. La **regla 1-1-1 canónica es
  hasta USD 1.000.000/año** (`22` señal 2, `27` #6). Se usa el millón; el "tres millones" de este raw no se
  cita.

**Qué se arregla y en qué orden.**
1. **Aislar la restricción única** — decidir si la traba está en tráfico, conversión, precio o churn. Una
   sola, nombrada → `21`.
2. **Podar** (*pruning*) — cerrar iniciativas secundarias, ofertas paralelas y objetos brillantes, para
   dirigir **el 100% de los recursos al cuello de botella**.
3. **Si el cuello es el churn → retención antes que marketing.** Se repara el balde antes de inyectar
   tráfico (enlaza con §5 y con la regla de orden de §11).
4. **Ejecutar More / Better / New.**
   ⚠ Este raw lo enuncia como **orden estricto** (More → Better → New). **`00` §4 prohíbe explícitamente esa
   formulación.** Lo canónico: **NEW va último siempre**, y **More y Better se invierten según tamaño** —
   beneficio anual **< USD 1 M → MORE → BETTER → NEW**; **> USD 1 M → BETTER → MORE → NEW** (`00` §5, `19`).

**Cita.** *"A business will grow up to its constraint and then it will grow no longer."*
(Es la misma cita que encabeza `21`: el raw de triaje y el de restricciones convergen en ella.)

---

## 10 · Discrepancias con el canónico y vacíos de estos dos raws

**Las cinco discrepancias, en un solo lugar** (desarrolladas en su sección):

| # | Lo que dice el raw | Lo que manda el canónico | Dónde |
|---|---|---|---|
| 1 | churn **"20%-30%"** como una banda | **>20% pausar expansión de pauta · >30% rediseñar producto** (dos decisiones) | §5 · `00` §1 |
| 2 | churn **">10%" en grupos de calidad** como alarma | el **<10%** de *good groups* de Skool es **benchmark**; 10-18% es **zona sin criterio** | §5 · `00` §6, `24` |
| 3 | close rate **">60% o >80% → 2× a 4×"** | escalera sin comprimir: **>80% → ×3-4** · **60-80% → ×2-3** | §7 · `06` §2 (`00` solo >80%) |
| 4 | foco 1-1-1 **"hasta el millón o los tres millones"** | **hasta USD 1.000.000/año** | §9 · `22`, `27` |
| 5 | **More → Better → New** como orden estricto | **NEW último siempre**; MORE/BETTER se invierten en **USD 1 M de beneficio anual** | §9 · `00` §4-5 |

**Lo que estos dos raws NO traen** (se declara, no se rellena):

- **Ningún plazo.** Ni cuánto tarda en revertirse un síntoma, ni cuándo se vuelve a medir para saber si el
  arreglo funcionó. Los ocho árboles terminan en la acción, no en el control.
- **No hay piso de conversión clic → cliente.** Está el 0,4% del caso y el 20-50% de opt-in, pero **ningún
  umbral de "sano" para el click-to-close**.
- **"Avatar con poder adquisitivo" no viene con corte medible** — ni ingreso, ni ticket, ni criterio. Aparece
  en tres de los ocho síntomas (2, 5 y 6). Lo único cuantificado es **"el 20% con mayor poder adquisitivo"**
  (§6), que es una **proporción relativa del propio mercado, no un umbral**: no dice contra qué se ordena
  ese 20% ni cómo se identifica.
- **El *price surge* del síntoma 7 no tiene múltiplo ni costo:** "drásticamente" y "reduce levemente el
  volumen", sin cifras.
- **No hay arbitraje entre síntomas contradictorios.** El material es explícito solo en el balde (§11); el
  resto del orden de §11 se **deriva de los pasos 1 de cada síntoma**, y así queda declarado.
- **La identidad del caso "Ashley" no está confirmada en este raw** (§2): probable Ashley Capps / AC Styles,
  pero sin apellido ni empresa en el texto.

---

## 11 · La regla de orden — qué se arregla primero cuando hay dos síntomas a la vez

Casi nunca llega un síntoma solo. El material es **textual** en una sola prioridad, y las otras tres se
derivan de qué puso cada raw como **paso 1** de cada árbol.

**La prioridad textual — se tapa el balde antes de meter más agua:**

> *"until you fix that there's no point in acquiring customers"*

**Si hay churn alto (§5) o CAC en fuga por boca a boca (§6), el paso 1 de los dos árboles es el mismo:
pausar la pauta.** No es "bajar el presupuesto": es **frenar la adquisición hasta que el balde deje de
perder**, porque cada cliente nuevo que entra a un producto que la gente abandona **acelera la mala fama que
encarece al siguiente**. Los dos síntomas son el mismo problema en dos momentos: primero se van, después el
mercado se entera.

**El orden completo, cuando hay varios síntomas sobre la mesa:**

| Prioridad | Condición | Qué se toca primero | Origen |
|---|---|---|---|
| **1** | churn alto **o** CAC subiendo más rápido que los CPM | **pausar la pauta** y reparar entrega/onboarding | **textual** (paso 1 de §5 y §6) |
| **2** | capacidad desbordada (§8) junto a cualquier otro | **subir el precio** — la solución inmediata de menor riesgo: baja volumen, sube caja y descomprime el mismo día | derivado (paso 1 de §8) |
| **3** | dispersión: más de un avatar / oferta / canal antes del millón | **podar** antes de optimizar nada | derivado (paso 2 de §9) |
| **4** | ninguna de las anteriores | **aislar la restricción única** y no tocar nada fuera de ella | derivado (paso 1 de §9) |

**Cómo se lee esta tabla contra el resto del clon.** No compite con el *back to front* de `16` y `22`
(retención → precio → conversión → tráfico → equipo): **lo confirma y le agrega el criterio de urgencia**.
Retención sigue siendo lo primero; lo que esta tabla agrega es que **el precio se adelanta al resto cuando la
restricción es de capacidad**, porque es el único movimiento que alivia la operación sin contratar a nadie.

---

## Lo que este archivo aporta al clon

- **La puerta de entrada del clon en lenguaje de dueño.** Franco o un mentee no dicen "tengo un problema de
  economía unitaria": dicen "vendo pero no me queda plata". La tabla de §1 traduce **las ocho frases más
  frecuentes** a una causa y a **un número que se pide en la misma respuesta**. Es lo que se lee en medio de
  una consulta, sin abrir nada más.
- **Un número por síntoma, no un análisis.** click-to-close y opt-in **20-50%** · close rate **<30%** ·
  show rate **<70%** y offer rate **<80%** · churn mensual · **Δ CAC contra Δ CPM** · margen bruto **≥80%**
  (30-40% en físico) · la prueba del doble de presupuesto · **altas contra bajas**. El clon pregunta uno,
  no ocho.
- **El discriminador con magnitudes del CAC en fuga** (§6): **CPM +10% con CAC ×2 o ×3 = boca a boca
  negativo.** `00` y `16` traen la señal solo en cualitativo; las magnitudes **ya estaban en `24` §2 test 3**
  y este raw las **confirma desde una consulta independiente** — vale como corroboración, no como dato nuevo.
  Separa "el mercado está más caro" de "tu producto tiene mala fama" **sin discutirlo**.
- **Las dos preguntas de la entrevista de salida** — *"Why did you cancel?"* y *"What would it take for me to
  make this right?"* — que **llenan un vacío que `24` §10 declaraba abierto**. Aplicación directa: el
  protocolo de baja del Club de Imparables y de La Instalación, donde el mecanismo salva **1/3** de los que
  cancelan.
- **El test más barato del archivo:** contar **altas contra bajas del mes**. Si empatan, el estancamiento no
  es de tráfico sino de retención — y eso cambia por completo qué se recomienda en una membresía de
  USD 127/mes, que es exactamente donde ese empate es invisible en el reporte de facturación. (El test ya
  vive en `24` §2 test 1; lo que este archivo agrega es **la puerta de entrada por la frase "me estanqué"**.)
- **El orden interno de cada árbol**, que es donde está el criterio y no el diagnóstico: lead magnet
  **antes** que la oferta (§2) · valor **antes** que ancla y avatar **último** (§3) · *callout* **antes** que
  formulario (§4) · pausar pauta **antes** que rediseñar onboarding (§5) · precio **antes** que contratar
  (§8).
- **La regla de urgencia entre síntomas** (§11), con la línea que separa lo textual de lo derivado: se tapa
  el balde primero **siempre**; el precio se adelanta cuando la restricción es de capacidad.
- **Cinco correcciones al material tal como sale del notebook** (§10) — la banda de churn comprimida, el
  <10% de grupos leído como alarma, el "2× a 4×" de close rate, el millón/tres millones de la regla 1-1-1 y
  el "More → Better → New" estricto que `00` prohíbe. Sin esta tabla, el clon habría repetido las cinco.
