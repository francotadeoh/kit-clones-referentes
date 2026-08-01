# 18 · Las métricas del sistema: KUI, SSR, PCR, RPE y las clásicas

> **Capa 3 — El ProductLed System™.** Fuentes: *The Product-Led Playbook* (2024) como base, con aportes de
> *Product-Led Onboarding* (Ramli John) y *Product-Led Growth* 2.ª ed. Notebook `cffe45c5`.
> Extraído 2026-07-29.
> **Diccionario maestro de referencia.** El tablero está en `17`; los benchmarks consolidados, en `29`.

---

## 0. Por qué hay métricas propias

> "what users do and don't do allows us to understand them without talking to them." — Bush

En sales-led la información viene de llamadas y reportes de vendedores. En product-led **el comportamiento
dentro del software reemplaza a la conversación** — por eso hacen falta indicadores que midan conducta, no
solo dinero.

---

# PARTE 1 · Las métricas propias del autor

## SSR — Self-Serve Revenue

**Definición:** el ingreso recurrente generado por usuarios que descubren, prueban, activan y contratan
**100% solos**, sin hablar con un vendedor.

**Fórmula:** suma del ARR/MRR generado por canales zero-touch.

**Qué decide:** si la empresa es realmente product-led o depende de la fuerza de ventas.

**Los cuatro niveles:**

| Nivel | Rango | Nombre |
|---|---|---|
| **1** | US$0 – 1M | *Tiresome Customers* — ventas fatigosas y de alto esfuerzo |
| **2** | US$1M – 5M | *Sporadic Sales* — ventas esporádicas |
| **3** | US$5M – 20M | *Predictable Revenue* — ingresos predecibles |
| **4** | US$20M – 50M+ | *Absolute Leverage* — apalancamiento absoluto |

> "After analyzing thousands of businesses, only 5% achieved more than $10M SSR." — Bush

## RPE — Revenue Per Employee

**Definición:** la métrica de escala magra — cuánto factura la empresa por persona.

**Fórmula:** `RPE = Revenue total (ARR) / Empleados (FTE)`

**Qué decide:** **si hay que seguir automatizando o hay que contratar.** Evita cruzar la *leverage line*,
donde el equipo humano —y no el producto— se convierte en la máquina.

| Nivel | Rango | Nombre |
|---|---|---|
| **1** | US$0 – 100k | *Treading Water* — apenas a flote |
| **2** | US$100k – 300k | *Streamlined Company* |
| **3** | US$300k – 700k | *Prolific Performers* |
| **4** | US$1M – 2M+ | *Ace Team* |

> "Only 4% of companies ever enjoy an RPE of $1M+." — Bush

**El caso:** **Userflow — US$5M ARR con 3 empleados = ~US$1,66M de RPE.**

## KUI — Key Usage Indicator

**Definición:** la métrica de comportamiento que confirma que el usuario **formó el hábito** y consume el
valor central con frecuencia.

**Cómo se calcula:** un **umbral cuantitativo dentro de un marco temporal**. Ejemplos del material:
**2.000 mensajes en Slack**, **3 reuniones semanales en Zoom**.

**Qué decide:** si el onboarding funcionó a largo plazo, y marca el pase del usuario activo a la etapa de
monetización o expansión.

> "Your KUI and NSM are close cousins." — Bush

💡 **La diferencia entre los dos:** el KUI mide el hábito **de un usuario**; la NSM agrega ese mismo
comportamiento **a nivel empresa**. Por eso la métrica de valor del precio se lee del KUI (ver `15`).

## PCR Test — Product · Content · Resource

**Definición:** el triaje para diseñar soluciones a los desafíos del usuario, dentro del componente Modelo.

| Letra | Tipo de solución |
|---|---|
| **P — Product** | Funcionalidad integrada en el software |
| **C — Content** | Guías, documentación, tutoriales |
| **R — Resource** | Herramientas interactivas, plantillas, calculadoras |

Se cruza con la matriz impacto/costo: **Pursue** (regalar) · **White Glove** (asistencia manual no
escalable) · **Quick Wins** (mejoras chicas) · **Avoid** (descartar o paywall). Detalle en `12`.

**Qué decide:** qué va gratis y qué se monetiza.

## PQL — Product Qualified Lead (y PAI)

> "Ideal User Profile + Successful Setup + First Strike + Hit a KUI = PQL" — Bush
> "PQLs are users who have achieved meaningful value in a product." — Ramli John

**El PAI (Product Adoption Indicator**, de Ramli John**)** es la acción de adopción que **correlaciona
estadísticamente con la retención a largo plazo** — es la hipótesis que se valida con la curva de retención
(ver `11`).

**Qué decide:** **el momento exacto de iniciar un contacto de ventas asistido** o de priorizar soporte, sin
interrumpir prematuramente.

📊 **Benchmark: conversión de PQL a cliente pago del 30% al 50%.** Compárese con el ~4% de un trial
autoservicio sin calificar: **es la diferencia de 10x que justifica todo el aparato de calificación.**

## NSM — North Star Metric

`NSM = Métrica de calidad × Métrica de cantidad × Frecuencia`. Desarrollo completo en `17`.

---

# PARTE 2 · Las métricas clásicas, leídas en clave product-led

## TTV / First Strike

`TTV = t(First Strike) − t(Signup completado)`

**Qué decide:** cuánto se recorta del onboarding (línea recta, ver `14`).
**Benchmark: ≤ 7 minutos.** Si es largo, **40–60% abandona en la primera sesión**.

## Tasa de activación

`Activación = Usuarios que llegan al First Strike / Registros totales × 100`

**Qué decide:** la usabilidad; dispara el triaje de semáforo.

> "50% of required user onboarding steps are rubbish." — Bush

## Conversión free-to-paid

`Conversión = Upgrades / Registros (o ideal signups) × 100`

| Modelo | Benchmark |
|---|---|
| Freemium autoservicio | **2–5%** |
| Free trial autoservicio | **~4%** |
| Free trial asistido por ventas | **~15%** |
| **PQL → cliente pago** | **30–50%** |

**Casos:** Boomi duplicó tras lanzar el canal autoservicio · Enzuzo duplicó en 6 meses · Tettra triplicó al
5.º trimestre tras migrar a freemium.

## NRR — Net Revenue Retention

`NRR = (MRR inicial + Expansion − Downgrade − Churn) / MRR inicial × 100`

**Qué decide:** si hay *durable growth*. **Benchmark: las mejores PLG operan arriba de 110–120%.**

## ARR / MRR

`ARR = MRR × 12`. **Nivel *Cusp*: empresas entre US$5M y US$10M ARR** — el "suficientemente bien" del que
habla `10`.

**Casos citados:** GrooveHQ **US$0 → 10M ARR en 3 años con más de 50% de margen** · Genspark **US$0 → 100M
en 9 meses y 200M a los 11** · Lovable **US$0 → 200M en menos de un año** · Cursor **US$1B en 24 meses**.

## CAC

`CAC = Gasto total de marketing y ventas / Clientes pagos nuevos`
**Qué decide:** viabilidad de cada canal. **En PLG debe ir bajando a medida que escala el autoservicio.**

## ARPU / ACV

`ARPU = Ingresos del período / Clientes pagos activos`
**Qué decide:** si el empaquetado y la métrica de valor están capturando renta de las cuentas grandes.

## TAM

**Qué decide:** funciona como **filtro secundario** al elegir el usuario ideal — que el nicho tenga escala
suficiente. (Ojo: en `10` el criterio primario de nicho **no** es el TAM sino quién ya ama el producto.)

## Net Profit Growth Rate y Cash Balance

`Net Profit Growth = (Ganancia de este año − la del anterior) / la del anterior × 100`
*(el ejemplo del material: 600.000 − 500.000 / 500.000 = **20%**)*

| Nivel | Rango | Nombre |
|---|---|---|
| **1** | 0 – 10% | *Inflationary Growth* |
| **2** | 11 – 20% | *Solid Growth* |
| **3** | 21 – 49% | *Breakout Growth* |
| **4** | 50%+ | *Hypergrowth* |

> "Only 4% of companies ever generate $10M+ profits." — Bush

**El Cash Balance se mide semanalmente.** Mirarlo cada semana es lo que le permitió a ProductLed detectar
fugas y **bajar US$300.000 de gasto anual en menos de seis meses**.

---

# PARTE 3 · Gobernanza

## a) En qué orden se miran cuando algo va mal

```
1 · CASH BALANCE + MRR      ¿hay signos vitales y caja?
2 · NORTH STAR METRIC       ¿los usuarios están recibiendo valor?
3 · EMBUDO GTM, de izquierda a derecha
    Visitas → Ideal signups → Setup → First Strike → PQLs → Upgrades → Churn
4 · DECLARAR EL CUELLO #1   su dueño pasa a ser "CEO de la semana"
```

**La lógica del orden:** primero se confirma que la empresa sobrevive (caja), después que el producto
entrega valor (NSM), y recién ahí se busca dónde se rompe el embudo. **Si la NSM cae, el churn futuro ya
está cocinado** aunque los números de arriba todavía se vean bien.

## b) Las cuatro métricas de vanidad

| Métrica de vanidad | Por qué engaña |
|---|---|
| **Registros sin perfilar** | Celebrar 10.000 registros no calificados que se van en el minuto 1 |
| **Logins y clics** | Alguien puede entrar una y otra vez **buscando algo que no encuentra**: eso es frustración, no adopción |
| **MQLs** | Califican intención por acciones **fuera del producto** (bajar un PDF, abrir un mail). En PLG son irrelevantes frente a los PQLs, que miden uso real |
| **NSM basada solo en ingresos** | Mide lo que le conviene a la empresa, no si el usuario tiene éxito |

## c) Qué métrica corresponde a cada componente

| Etapa | Componente | Métricas de control |
|---|---|---|
| **1 · Fundación** | Estrategia | TAM · nivel de Market Ascent · fuerza de las fosas |
| | Usuario | Score de Fogg (motivación / habilidad / disparadores) |
| | Modelo | Roadblock rating (1–5) · PCR Test · % free-to-paid |
| **2 · Autoservicio** | Oferta | Conversión visita→registro · score de la oferta 5 estrellas |
| | Onboarding | **TTV · First Strike · % de setup · KUI** |
| | Precios | Unidades de métrica de valor · precio OPP · ARPU · NRR |
| **3 · Expansión** | Datos | **NSM · PQLs · estado del scorecard** |
| | Proceso | Target vs. actual · velocidad de experimentos semanales |
| | Equipo | **SSR · RPE · crecimiento de ganancia neta** |

---

## Lo que el material NO cubre acá

- **Los rangos de RPE tienen un salto sin nombre**: el nivel 3 llega a US$700k y el 4 arranca en US$1M —
  **la franja de 700k a 1M queda sin clasificar**.
- **El "Roadblock Rating (1–5)"** aparece en el mapa de métricas por componente pero **no se define en
  ninguna parte de lo cosechado**. Pendiente de verificar en `12` o preguntarlo.
- **El "Fogg Score"** se nombra como métrica del componente Usuario, pero el material **no da la escala ni
  cómo se puntúa** (mismo hueco declarado en `11`).
- **No hay benchmarks de CAC, ARPU ni TAM** — solo la dirección esperada ("el CAC debe bajar").
- **No define la ventana temporal del KUI** en general: los ejemplos traen umbral y plazo (2.000 mensajes,
  3 reuniones semanales) pero no hay regla para elegirlos.
- **No dice de dónde salen los cortes de los niveles** de SSR, RPE ni ganancia neta.

## Lo que este archivo aporta al clon

Es la tabla de conversión entre "me va mal" y "esto es lo que hay que mirar". Aporta **el orden de
diagnóstico** —caja, después valor, después embudo— que evita el error de salir a optimizar conversión
cuando el problema es que el producto dejó de entregar valor. Aporta **los cuatro niveles de SSR y de RPE**,
que le permiten al clon ubicar a cualquiera en un mapa y decirle qué le falta para el nivel siguiente en vez
de dar consejos genéricos. Y aporta el número que justifica todo el sistema: **un PQL convierte al 30–50%
contra el ~4% de un registro sin calificar**. La lista de métricas de vanidad es el mejor contraveneno para
los reportes que se ven bien y no mueven la aguja — sobre todo la observación de que un usuario que entra
muchas veces puede estar frustrado, no enganchado.
