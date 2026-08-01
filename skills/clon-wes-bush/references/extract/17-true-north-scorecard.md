# 17 · True North Framework™ y el ProductLed Scorecard (componente Datos)

> **Capa 3 — El ProductLed System™.** Fuente: *The Product-Led Playbook*, Wes Bush (2024) — **Etapa 3,
> *Ignite Exponential Expansion*** (primer componente de la etapa 3). Notebook `cffe45c5`. Extraído 2026-07-29.
> Las métricas una por una van en `18`. El ritmo de reuniones, en `19`. Ver también `11` (hitos del usuario).

---

## 0. Qué cambia en la Etapa 3

Pasar de crecimiento **lineal** (sumar ingresos exige sumar gente) a **apalancado** (el producto hace el
trabajo pesado). Para eso, los datos tienen que ser una capacidad central.

> "No numbers, no business. Know numbers, know business." — Jonathan Cronstedt (*Billion Dollar Bullseye*), citado por Bush
> "what users do and don't do allows us to understand them without talking to them." — Bush

En sales-led el vendedor conversa con cada prospecto. En product-led **el comportamiento digital es el
lenguaje corporal**: es la única forma de entender a alguien con quien no hablás.

---

## 1. El True North Framework™

Tres categorías de medición, nada más:

```
1 · NORTH STAR METRIC        el valor central que entrega el producto
2 · GO-TO-MARKET METRICS     los hitos del viaje del usuario
3 · BUSINESS HEALTH METRICS  los signos vitales financieros
```

### La North Star Metric

> "A North Star Metric (NSM) captures the core value your product delivers." — Bush
> "Improvements to your NSM should also increase revenue." — Bush

**Es el punto donde el éxito del cliente se traduce en éxito financiero de la empresa.**

**La anatomía — toda buena NSM tiene tres piezas:**

```
NSM  =  Métrica de calidad  ×  Métrica de cantidad  ×  Frecuencia
```

| Pieza | Qué es | En Slack |
|---|---|---|
| **Calidad** | La acción que confirma valor real (corregir un error, grabar un video, publicar) | Enviar mensajes entre pares |
| **Cantidad** | Cuántas veces se ejecuta | Cantidad de mensajes |
| **Frecuencia** | El marco temporal esperado | Semanal |
| **= NSM** | | **# de mensajes por semana** |

### Buena vs. mala

**El criterio: alineación simbiótica.** El ejemplo canónico es **Airbnb — "# de noches reservadas por mes"**:
cuando alguien reserva, el huésped consigue alojamiento, el anfitrión cobra y Airbnb cobra comisión. **Ganan
los tres.**

**Las dos formas de arruinarla:**
1. **Solo ingresos.** Medir MRR o facturación como NSM se centra únicamente en el beneficio de la empresa e
   ignora si el usuario está recibiendo valor.
2. **Métricas de vanidad.** Clics o logins no garantizan que se resolvió el problema, ni se traducen en
   retención o monetización.

### Los ejemplos oficiales

| Empresa | NSM |
|---|---|
| **Slack** | # de mensajes por semana |
| **Zoom** | # de reuniones alojadas por semana |
| **Intercom** | # de interacciones con clientes por semana |
| **Salesforce** | # de registros creados por cuenta por semana |
| **DocuSign** | # de documentos firmados por semana |
| **Medium** | # de minutos leídos por semana |
| **Twilio** | # total de mensajes enviados por mes |
| **Airbnb** | # de noches reservadas por mes |
| **Uber** | # de viajes reservados por semana |
| **Instagram** | # de personas activas por día |

💡 Todas tienen la misma forma: **un verbo de valor + un número + un plazo**. Ninguna dice "usuarios" ni
"ingresos".

### Cómo se elige la propia — dos ángulos

| Ángulo | Qué se mira |
|---|---|
| **De la empresa** | La telemetría de los clientes de **mayor LTV**: qué acciones hacen consistentemente |
| **Del cliente** | Los usuarios **mejor retenidos**: qué hito mantiene su curva de retención plana en el tiempo |

**Donde los dos ángulos coinciden, está la NSM.**

### Qué decisiones gobierna

- En qué proyectos trabaja ingeniería y producto.
- Si marketing está trayendo usuarios calificados o visitantes ocasionales.
- El filtro para evaluar si lo que se hizo esta semana contribuyó al crecimiento real.

---

## 2. El ProductLed Scorecard

> "By design, the ProductLed Scorecard is filled out manually." — Bush
> "Entering the data yourself encourages deeper thinking" sobre por qué una métrica está torcida. — Bush

⚠️ **El llenado manual es una decisión de diseño, no una limitación.** Obliga al responsable a ir a la fuente
original, mirar el número y pensar por qué se desvió — justo lo que no pasa con un dashboard automático que
nadie abre.

### Estructura: las columnas

| Columna | Qué lleva |
|---|---|
| **Metric** | El indicador |
| **Owner** | **Un único responsable con nombre y apellido** |
| **Source** | De dónde sale el dato (Google Analytics, Mixpanel, Stripe, HubSpot) |
| **W1 · W2 · W3 · W4 · Remainder** | El valor de cada semana del mes |
| **Monthly actual** | El consolidado real |
| **Monthly target** | La meta |
| **Status** | Uno de cinco estados |

**Los cinco estados** — y el detalle importa, porque distinguen *estar mal* de *estar mal sin plan*:

1. **On track**
2. **Trending on track** — desviado pero con tendencia a cumplir
3. **Off track, have a plan** — fuera de meta, pero el responsable **tiene plan**
4. **Off track, no plan**
5. **Off track, no plan, target unreachable**

### Estructura: las filas

**Sección 1 — North Star Metric.** Una sola.

**Sección 2 — Go-to-market metrics.** Los hitos del viaje del usuario (ver `11`):

```
Visitas únicas → Ideal signups → Setup → First Strike → KUI/PQLs → Upgrades
                                                                  + Churned users
```

**Sección 3 — Business health metrics:** MRR · Revenue churn (en dólares) · Cash balance.
Secundarias: NRR y Expansion MRR.

**El tablero completo son ~10 métricas: 1 NSM + 6 GTM (+ churn) + 3 financieras.**

### Quién es el dueño: el test de EOS®

Para asignar el responsable correcto (*"Right Person in the Right Seat"*), tres preguntas:

1. **¿Puede generar un gran impacto en esta métrica?** *(impact)*
2. **¿Quiere hacerse cargo de ella?** *(want)*
3. **¿Tiene capacidad operativa y tiempo para gestionarla?** *(capacity)*

**Tres síes o no es el dueño.**

### Cadencia

| Momento | Qué se hace |
|---|---|
| **Semanal, antes de la reunión** | Cada dueño actualiza sus números a mano |
| **Weekly Accelerator Meeting** | **3 minutos** de revisión del tablero. Si algo está off-track **sin plan sólido**, pasa automáticamente a la lista de problemas |
| **Monthly Focus Meeting** | Se miran los consolidados y el cuello detectado fija **el foco único del mes** |
| **Strategic Alignment Meeting** | Trimestral/anual: metas del año contra el histórico del scorecard |

---

## 3. Cómo se lee el cuello de botella

```
1 · Escanear el embudo GTM en orden
2 · Calcular las tasas de paso entre escalones consecutivos
3 · Aislar la caída más severa
4 · Validar contra el estado semanal (off track, no plan / target unreachable)
```

**El ejemplo del libro:** miles de visitas únicas, mucho registro… **y solo el 1% completa el setup**.
Diagnóstico inmediato: **el cuello #1 está en el onboarding**.

**El paso 4 es el que le da rigor:** una conversión colapsada **más** una métrica marcada *off track sin
plan* es lo que confirma el cuello. Un número feo con plan en curso no es el cuello — es trabajo en progreso.

---

## 4. Qué se hace después

### El dueño se convierte en "CEO de la semana"

> "whoever owns an off-track metric basically becomes 'CEO for the week'" — Bush
> "Their metric becomes everyone's top priority" — y puede reclutar a toda la empresa para darla vuelta. — Bush

**Es una inversión de jerarquía deliberada:** el responsable de la métrica en problemas puede convocar a
ingeniería, producto o marketing y concentrar los recursos. No es que se lo señale — es que se lo respalda.

### Priorizar con varios cuellos

1. **Un solo Top Focus para el mes**, elegido en la reunión mensual: la oportunidad de mayor apalancamiento.
2. **Los dos filtros** para cada proyecto candidato:
   - ¿Cuál tendrá **el mayor impacto en el Top Focus**?
   - ¿Cuál nos ayuda mejor a **alcanzar las metas**?
3. **Máximo 5 proyectos prioritarios** por persona en el mes o trimestre.
4. **Mirar más allá del número.** Los datos muestran **dónde** está el problema, no **por qué**. Si los
   upgrades se estancaron, hay que investigar si la causa es precio confuso (`15`/`16`), mensaje débil
   (`13`) o un producto que no sobreentrega (`12`).

---

## 5. Las cuatro trampas de datos

| Trampa | Consecuencia |
|---|---|
| **Medir todo** | Diluye el foco, dispersa la atención |
| **Sin responsable** | Nadie se hace cargo cuando el indicador se deteriora |
| **Complejidad excesiva** | Tableros que el equipo operativo no entiende |
| **Sin disparadores** | No hay rutina semanal de revisión, entonces el tablero no existe |

### El caso ProductLed — el propio autor cayendo en la primera

- **Armaron una planilla con 36 métricas.**
- El equipo era de **5 personas** → algunos eran responsables de **hasta 8 métricas cada uno**.
- **Resultado:** nadie sabía dónde poner la energía. **Meses de muy poco progreso real.**

> "Each time you add another metric… you water down your focus. Less is more." — Bush

---

## 6. Los ejemplos con números

**Reducción de costos vía business health metrics.** ProductLed sumó al tablero una métrica de gasto
operativo semanal. **En menos de seis meses de seguimiento constante identificaron eficiencias y bajaron los
gastos anuales en más de US$300.000**, subiendo fuerte el margen.

💡 Vale notar el patrón: **el efecto no vino de una iniciativa de reducción de costos, vino de poner el
número en el tablero y mirarlo cada semana.**

**El embudo con y sin PQLs:**

| Tradicional | Optimizado |
|---|---|
| Visitas únicas | Visitas únicas |
| **Registros totales** | **Ideal signups** (cumplen el perfil) |
| Completan setup | Completan setup |
| Completan First Strike | Completan First Strike |
| Alcanzan el KUI | **PQLs** (perfil + setup + First Strike + KUI) |
| Upgrades | **Ideal upgrades** |

> "Ideal User Profile + Successful Setup + First Strike + Hit a KUI = PQL" — Bush

**Para qué sirve el cambio:** evita que el equipo celebre picos de registros que nunca van a convertir.

**Datos de industria (ProductLed Index, 2.043 empresas SaaS, 2023–2024):**
- **95%** de las SaaS tiene ventas fatigosas y esporádicas; solo el **5%** sostiene **US$10M+ de ingreso
  autoservicio**.
- Solo el **4%** llega a **US$1M+ de ingreso por empleado**.
- **40–60%** de los registros gratuitos entran una sola vez y no vuelven.

---

## Lo que el material NO cubre acá

- **No hay benchmarks de tasa de paso** entre escalones del embudo (qué % de setup→First Strike es sano).
  El 1% del ejemplo se presenta como caso, no como umbral.
- **No dice cómo se fijan los targets mensuales** de cada métrica.
- **No define cuántas semanas off-track** disparan la intervención: el criterio es el estado declarado, no
  una racha.
- **No hay herramienta recomendada** para el scorecard más allá de que se llena a mano en una planilla.
- La lógica del **"CEO de la semana"** no aclara qué pasa si hay dos métricas off-track con dueños distintos
  reclamando los mismos recursos.

## Lo que este archivo aporta al clon

Es el componente que convierte el sistema en algo auditable. Aporta **una estructura de tablero de ~10
métricas** que se puede armar en una planilla esta semana, **el procedimiento de lectura** que transforma
"algo no funciona" en "el cuello está en el onboarding", y sobre todo **los cinco estados**, que son la mejor
idea operativa del archivo: distinguen la métrica que está mal de la métrica que está mal **y nadie tiene un
plan** — y solo la segunda escala. Aporta además dos correctivos culturales fuertes: el llenado manual a
propósito, y el dueño de la métrica en problemas convertido en CEO de la semana con el respaldo de todos, en
vez de en el señalado de la reunión. El caso de las 36 métricas con 5 personas es la mejor vacuna contra el
tablero-monstruo.
