# 16 · Van Westendorp y el diseño de la página de precios (componente Precios, peldaños 3 y 4)

> **Capa 3 — El ProductLed System™.** Fuente: *The Product-Led Playbook*, Wes Bush (2024) — Etapa 2,
> componente Pricing. Notebook `cffe45c5`. Extraído 2026-07-29.
> Continúa `15` (peldaños 1 y 2: métrica de valor y matriz). Los benchmarks consolidados van en `29`.

---

## 1. El modelo Van Westendorp ("Van West Model")

**Para qué sirve:** encontrar el **rango de precio aceptable** con datos, no con opinión. Evita las dos
consecuencias caras:

- **Precio muy alto** → se pierde la mayoría de las ventas.
- **Precio muy bajo** → se pierde la mayoría de las ganancias, **y además se daña la marca** por parecer
  barato.

Es el estándar que usan las firmas de pricing del rubro (ProfitWell, OpenView, Simon-Kucher).

### Las cuatro preguntas de sensibilidad

El libro ilustra el modelo con **las preguntas exactas que usó OpenAI para validar el precio de ChatGPT
Professional**. Las cuatro categorías son:

| # | Categoría | Qué mide |
|---|---|---|
| 1 | **Demasiado caro** | El punto en que directamente no lo compraría |
| 2 | **Demasiado barato** | El punto en que **dudaría de la calidad** |
| 3 | **Empieza a ser caro** | El punto en que lo pensaría dos veces |
| 4 | **Ganga** | El punto en que le parece una excelente compra |

> ⚠️ **HUECO CONFIRMADO: la redacción textual de las cuatro preguntas no está disponible.** Se intentó
> **dos veces** (raw `16`, y una consulta puntual dedicada en `16b-vanwest.txt`); en ambas el notebook
> devolvió las cuatro etiquetas con el cuerpo vacío — probablemente porque en el libro están dentro de una
> captura del formulario y no como texto extraíble.
>
> **Regla para el clon:** no inventar ni reconstruir el fraseo y **no atribuirle a Bush** una redacción que
> no vino de la fuente. Para trabajo real se usan **las dos preguntas de Kyle Poyar (§2), que sí vinieron
> literales**, más las de contexto de abajo. Si en algún momento hace falta el instrumento de cuatro
> preguntas completo, se toma de la literatura de pricing declarando que es la formulación estándar de Van
> Westendorp, no la del libro.

### Las preguntas de contexto y segmentación

Van con las de precio, y son lo que le da validez estratégica a los números:

| Pregunta | Para qué |
|---|---|
| *"What email address do you use for your account?"* | **Cruzar la respuesta con la telemetría de uso real** de esa persona |
| *"What country do you reside in?"* | Ver cómo varía la disposición a pagar por región |
| *"Please describe the most valuable thing you use it for"* | Aislar la valoración según el problema concreto que resuelve |
| *"How upset would you be if you could no longer use [producto]?" (1 a 5)* | **La pregunta de Sean Ellis**: separa al usuario devoto del ocasional |

💡 El cruce mail↔telemetría es lo que convierte la encuesta en algo más que una encuesta: podés filtrar las
respuestas de quienes de verdad usan el producto.

### A quién se le pregunta

> "Who you ask matters more than how you ask." — Bush

> "Your ideal users might value the product at 10x… non-ideal users" — si mezclás los datos de los dos, elegís un precio promedio y perdés la ganancia del usuario ideal. — Bush

**El dato que ordena todo:** los usuarios ideales pueden valorar el producto **hasta 10 veces más** que los
no ideales. Mezclar los perfiles lleva a un precio promedio que **deja la ganancia grande sobre la mesa**.

### La regla de audiencia: se le pregunta al escalón de abajo

> Al buscar el precio ideal: "only run a pricing study for one plan at a time." — Bush

| Para poner el precio de… | Se le pregunta a… |
|---|---|
| **El plan intermedio** | "If you're trying to price your intermediate package, **ask your ideal free users**" — Bush |
| **El plan avanzado** | "If you're trying to price your advanced package, **ask your intermediate plan customers**" — Bush |

💡 **El patrón:** se le pregunta siempre **a quien está un escalón por debajo** del plan que estás pesando —
la gente que hoy no lo paga pero es la candidata natural a subir. No al que ya está adentro, ni al mercado en
general.

> ⚠️ La audiencia para el **plan de entrada (starter)** no aparece en el material: la regla solo se declara
> para el intermedio y el avanzado.

### Cómo conseguir respuestas: el encuadre de lista de espera

> "No one wants to fill out a pricing study" — pero a la lista de espera de un producto nuevo se anota mucha más gente. — Bush

OpenAI **no anunció un "estudio de precios"**: invitó a los usuarios a anotarse en una **lista de espera**
para un plan Pro nuevo. Canales para llevar tráfico calificado: notificaciones in-app, mails personalizados a
usuarios gratuitos de buen encaje, y campañas de participación.

### Cómo se grafica y se lee

- **Eje X:** los precios declarados (US$/mes).
- **Eje Y:** el porcentaje acumulado de gente en cada rango.

**El Optimal Price Point (OPP)** está en el cruce entre la curva de **"precio aceptable"** y la de
**"demasiado caro"**.

> En el cruce de "Acceptable Price" y "Too Expensive" está el "Optimal Price Point… where people are most likely to buy." — Bush

### La regla de decisión

> "Don't charge less than that." — Bush

**El OPP es un piso, no un blanco.** Ésa es la regla y es tajante: por debajo del punto óptimo no se cobra.
Hacia arriba el material no prohíbe nada — solo advierte el costo de pasarse:

| Error | Consecuencia textual |
|---|---|
| **Precio muy bajo** | "lose out on most profits (while also hurting your brand, which appears 'cheap')" — Bush |
| **Precio muy alto** | "You set your price too high and lose out on most sales" — Bush |

💡 Leído junto: el OPP marca **dónde la gente es más propensa a comprar**, y de ahí para abajo estás
regalando margen **y** dañando la percepción de marca. El sesgo del autor es claramente contra subvaluarse.

---

## 2. Los otros métodos, y cuándo usar cada uno

| Método | Mecanismo | **Cuándo** |
|---|---|---|
| **Van Westendorp completo** | 4 preguntas de sensibilidad + contexto | Con base de usuarios suficiente para muestra |
| **Método simplificado de Kyle Poyar** (OpenView) | **2 preguntas** | **Startups o empresas con pocos clientes activos** |
| **Encuesta corta de 5 preguntas** | Mail · país · caso de uso · precio caro · precio aceptable | Etapa inicial con volumen moderado |
| **Market scan** (Greg Leach) | Auditoría de métricas y precios de competidores | **Mercados maduros** donde la categoría ya educó al comprador |

### Las dos preguntas de Poyar — textuales

> "What would you consider to be an 'acceptable' price (good value for the money) for [our product]?" — Kyle Poyar
> "When would [our product] seem 'expensive' (you'd have to think twice about buying it)?" — Kyle Poyar

> "If you don't have many customers, use Kyle's method" — vas a conseguir más respuestas. — Bush

**Ésta es la versión ejecutable para un negocio chico.** Dos preguntas, y sirven.

---

## 3. La página de precios

> El estándar de oro de una página de precios: "users… fully confident about the right plan… in less than five seconds." — Bush

Es la pantalla donde, según el material, se pierden millones por exceso de complejidad.

### Los tres bloques, en orden

```
1 · PRICE ANCHOR TAGLINE   el titular que ancla el precio arriba de todo
2 · PRICING MATRIX         los 3 planes + toggle mensual/anual
3 · FAQ + chat bubble      las dudas secundarias, al final
```

**1 · Price anchor tagline.** Va arriba, **inmediatamente antes de la matriz**. Muestra un precio elevado de
referencia, o **compara contra la alternativa humana o tradicional** mucho más cara.

> "A tagline that anchors your price" — Bush

*El ejemplo del propio ProductLed:* antes de mostrar sus tarifas, recuerdan que un implementador **cuesta
menos que el salario de un solo ejecutivo de ventas**, pero deja andando un producto que se vende solo. Al
ver el precio real justo después, se percibe como ganga.

**2 · Pricing matrix.** Los tres planes (estructura completa en `15`), con **toggle visible mensual/anual con
descuento**.

**3 · FAQ + chat.** El criterio de inclusión es lo interesante — la mayoría **sobreutiliza** esta sección:

| Cuánta gente pregunta eso | Dónde va |
|---|---|
| **Todo el mundo** | **En el copy principal de la home** — no en el FAQ |
| Algunos | En el FAQ |
| Muy pocos | **Se elimina** |

Más una burbuja de chat para dudas específicas en vivo.

### Nombres, plan destacado y plan enterprise

> "Don't get fancy. A generic pricing plan name is better than something that confuses users." — Bush

- **Genéricos aceptados:** Basic/Pro/Advanced · Free/Starter/Professional · Starter/Business/Enterprise.
- **Orientados a resultado (mejor opción):** PromoTix nombra por alcance operativo — *Ticketing* ·
  *Ticketing + Marketing* · *Professional*.
- **Frase de posicionamiento** bajo cada nombre: a quién va dirigido **y qué le permite hacer**. Sin ella, la
  página falla el 5-second skim test.
- **Máximo 3 a 5 funciones por plan**; el resto en tabla comparativa desplegable abajo.
- **La métrica de valor va primero** en la lista de cada plan.

**El plan destacado:** el **intermedio** es donde ocurre la gran mayoría de las conversiones pagas
autoservicio → su CTA va en **color de alto contraste**.

**El plan enterprise:** si exige negociación o configuración a medida, **es aceptable reemplazar el botón de
registro por "Contact Us" / "Talk to Sales"**. Es la única excepción legítima a la transparencia — y aplica
solo al escalón más alto, no a la página entera.

**Prevención del salto abrupto:** la matriz debe permitir crecer gradualmente vía la métrica de valor —
**arrancar en ~US$50/mes** y escalar— en vez de saltar de gratis a **US$2.000/mes**.

---

## 4. Cada cuánto se revisa y cómo se migra

> "your pricing isn't a one-off event… one of the most important levers" del negocio. — Bush
> "The minute you update any component, it starts to decay." — Bush

**La ley del decaimiento (Component Decay):** apenas actualizás un componente, empieza a envejecer.

| Tipo de empresa | Frecuencia de revisión profunda del componente |
|---|---|
| Normal | **Al menos una vez cada 12 meses**, en la reunión de alineación estratégica |
| Hipercrecimiento | **Cada 90 días** |

### Protocolo de migración de tarifas — cuatro reglas

1. **Transparencia total.** Publicar las tarifas abiertamente. Esconderlas destruye la confianza, alarga los
   ciclos y espanta al comprador autoservicio.
2. **Grandfathering.** Congelar las condiciones históricas de los clientes viejos, o aplicar aumentos
   progresivos **anunciados con meses de anticipación**.
3. **Límites basados en uso** en vez de bloqueos arbitrarios. *El caso Evernote (2024):* de freemium
   ilimitado a **50 notas gratis**; al intentar la nota 51 aparece el muro, y como ya había cientos de notas
   acumuladas la decisión de pagar llevó **menos de 10 segundos**.
4. **Alineación simbiótica.** El aumento no es arbitrario: **es consecuencia de que el cliente consuma más**
   unidades de la métrica de valor.

> "when they win, you win—simple as that" — Bush

---

## 5. Los números de este componente

> El compendio completo va en `29` (banco de números). Acá quedan los que son propios de precios.

**Precio y empaquetado:**

| Dato | Valor |
|---|---|
| Planes en la matriz | **3** |
| Funciones destacadas por plan | **máximo 5** (idealmente menos) |
| Precio de entrada recomendado antes de escalar | **~US$50/mes** |
| El salto que asusta | **US$0 → US$2.000/mes** |
| **PromoTix** | Comisión de **1,75% + US$1,19 por entrada** en su plan base; ahorra **10–20%** en tarifas a sus clientes |
| **Paddle** | **3% a 5%** de cada dólar procesado (merchant of record) |
| Límites de trial por uso | Evernote **50 notas** · Miro **3 tableros** · Vidyard **25 videos** |
| **KUI de Slack** | **2.000 mensajes archivados** para disparar la conversión |

**Conversión (Ramli John / Bush):** freemium autoservicio **2–5%** · free trial autoservicio **~4%** · free
trial asistido por ventas **~15%**.

**Mercado y comportamiento del comprador:**

| Dato | Fuente declarada |
|---|---|
| **75%** de los compradores B2B prefería educarse solo antes que hablar con un vendedor | Forrester, **2015** |
| **97%** exige probar antes de comprar; solo el **3%** prefiere hablar con ventas | Encuesta ProductLed, **2024** |
| Solo el **7%** califica de "excelente" la experiencia de prueba que recibe (→ **93%** entrega experiencias mediocres) | — |
| **95%** de los productos nuevos fracasan o no llegan a sus metas | Estudio del MIT |
| Solo el **4%** de las SaaS llega a **US$1M+ de ingreso por empleado**; solo el **4%** supera **US$10M de ganancia neta** | ProductLed Index |
| Muestra del ProductLed Index | **2.043 empresas SaaS, 2023–2024** |

**Eficiencia (lean scale):** **Userflow** llegó a **US$5M ARR con 3 empleados full-time y cero
contratistas** — más de **US$1,6M de ingreso por empleado**.

> ⚠️ Las cifras de **Lovable (US$200M ARR en menos de un año)** y **Genspark (US$0 → 100M en 9 meses,
> 200M a los 11)** vinieron con el formato corrompido en dos cosechas distintas. Verificar en `29` antes de
> citarlas como dato duro.

---

## Lo que el material NO cubre acá (o no llegó)

- **La redacción textual de las 4 preguntas de Van Westendorp** — **hueco confirmado tras dos cosechas.**
  Ver la advertencia en §1.
- **La audiencia del plan de entrada (starter)**: la regla del escalón de abajo solo está declarada para el
  intermedio y el avanzado.
- **Cuántas respuestas hacen falta** para que la muestra sea válida: se pregunta explícitamente y el material
  **no da un número mínimo**. Solo dice que conseguirlas es difícil y da la táctica del waitlist.
- **Cómo se corre un A/B de precio** sin contaminar la base: el protocolo es de migración, no de testeo.
- **Precios anuales**: se menciona el toggle con descuento, pero **no cuánto descuento**.

## Lo que este archivo aporta al clon

Aporta el método para dejar de fijar precios por intuición, con una salida realista para el que no tiene
base grande: **las dos preguntas de Poyar** se pueden mandar hoy y ya dan un rango. Aporta la regla que más
plata mueve —**a quién le preguntás importa más que cómo**, porque el usuario ideal valora hasta 10x más— y
el truco de encuadre que hace que la encuesta se responda (lista de espera, no estudio de precios). Del lado
de la página, aporta el anclaje contra la alternativa humana, el criterio de tres niveles para el FAQ, y la
única excepción legítima al "mostrá el precio": el escalón enterprise. Y la ley del decaimiento fija la
cadencia: precios se revisan cada 12 meses, o cada 90 días si la empresa corre.
