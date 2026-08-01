# 15 · Value Ladder Framework™: métricas de valor y matriz de precios (componente Precios)

> **Capa 3 — El ProductLed System™.** Fuente: *The Product-Led Playbook*, Wes Bush (2024) — Etapa 2, sexto
> componente: *Convert Users To High-Paying Customers Without a Sales Call*.
> Notebook `cffe45c5`. Extraído 2026-07-29.
> El peldaño 3 (precio ideal / Van Westendorp) y el 4 (página) se desarrollan en `16`. Ver `12` (DEEP) y
> `18` (KUI, NRR).

---

## 0. El principio

> "Your pricing must align your company's financial success with your user's success." — Bush

Cuando el cliente gana, la empresa gana. Todo el componente sale de ahí.

---

## 1. La escalera: cuatro peldaños

```
4 · SIMPLE PRICING PAGE   la página que ve el visitante          → ver 16
3 · IDEAL PRICE           la cifra, con Van Westendorp           → ver 16
2 · PRICING MATRIX        el empaquetado externo en 3 planes
1 · VALUE METRICS         la unidad de medida del intercambio    ← la base
```

**Son consecutivos y cada uno sostiene al de arriba.** Fijar precios o diseñar la página sin haber definido
los peldaños de abajo lleva directo a las trampas de §5.

---

## 2. Value Metrics — el peldaño 1

> "[a value metric is] the way you measure value exchange in your product." — Bush
> "value metrics outperform feature differentiation with up to 75% less churn." — Patrick Campbell (ex-CEO de ProfitWell)

**El contraste:** en sales-led el precio sale de listas rígidas o de una negociación a puerta cerrada donde
cada cliente paga distinto según lo bueno que sea su comprador. La métrica de valor es **un puente elástico**:
mide cuánto éxito consume el cliente y ajusta la factura sola.

**Las dos preguntas que contesta:**
1. ¿Qué es lo que el cliente ideal realmente quiere obtener?
2. ¿Cuánto está dispuesto **y capacitado** a pagar por eso?

### Los tres criterios — el filtro obligatorio

| Criterio | Requisito |
|---|---|
| **Simple de entender** | Al escanear la página, entiende en segundos **por qué unidad le cobran**. Si hace falta una calculadora o una fórmula opaca, genera desconfianza y frena la conversión |
| **Alineada con el valor** | Sube en proporción directa al éxito real del usuario. **Se conecta con el KUI** identificado en el componente Usuario |
| **Escalable** | Permite cobrarle más a la cuenta grande que obtiene valor masivo y menos al chico que arranca |

> "Your value metric will align with the Key Usage Indicator (KUI)" del componente Usuario. — Bush
> Si un usuario consume 100 unidades y otro 10: "is it fair to charge them more?" — Bush

**El ejemplo del vínculo KUI↔métrica:** si el hito de hábito de un software de gestión médica es **reservar
25 citas**, la métrica de valor ideal es **el número de citas reservadas**. No se inventa: se lee del KUI.

### El proceso para encontrar la propia

**1 · Formular hipótesis.** Qué variables numéricas representan progreso adentro: ¿usuarios agregados?
¿mensajes enviados? ¿ingresos procesados? ¿contactos almacenados?

**2 · Market scan.** El consultor de precios **Greg Leach** recomienda que, en un mercado maduro, se audite a
los competidores: **si la categoría ya educó al cliente sobre una métrica estándar** (cobrar por suscriptores
en email marketing), **se adopta esa** en vez de forzar al mercado a aprender un concepto nuevo.

**3 · Revisar el DEEP y el KUI.** El atajo diagnóstico:

> La forma más fácil de detectarla: "which items remain the same across all packages but have different numerical amounts" — Bush

Es decir: **lo que aparece en los tres planes con distinto número, ésa es la métrica.**

**4 · El Value Metrics Scratchpad.** Cada candidata pasa por las tres preguntas, con Sí/No:
¿simple? · ¿alineada? · ¿escala?

**5 · Filtrar.**

> "limit your value metrics to one or two. Less is more." — Bush

### Ejemplos por tipo de producto

| Empresa | Qué es | **Métrica de valor** |
|---|---|---|
| **Vidyard** | Video B2B | Videos subidos/alojados |
| **Slack** | Comunicación de equipo | Usuarios activos (asientos) |
| **Paddle** | Merchant of record / pagos | **% del volumen de ingresos procesado** |
| **PromoTix** | Boletería de eventos | Tarifa por entrada vendida |
| **Senja** | Recolección de testimonios | Testimonios recolectados |
| **Email marketing (genérico)** | Automatización | Suscriptores/contactos |

### El caso Senja — el scratchpad en acción

| Métrica candidata | ¿Simple? | ¿Alineada? | ¿Escala? |
|---|---|---|---|
| **Número de usuarios** | ✅ Sí | ❌ No | ❌ No — **un solo usuario puede recolectar 10.000 testimonios sin pagar más** |
| **Testimonios recolectados** | ✅ | ✅ | ✅ |

Es el mejor ejemplo del método: la métrica intuitiva (usuarios) **pasa el primer criterio y falla los otros
dos**, y eso se ve recién cuando se corre el filtro completo.

### Los tres errores clásicos

1. **Per-seat por default.** Cobrar por asiento cuando el producto **no tiene dinámica de colaboración
   natural**: castiga al cliente por invitar compañeros y **frena la adopción viral**.
2. **Cobrar consumo de servidor en vez de valor de negocio.** Ancho de banda, consultas a la base. El cliente
   no entiende por qué le sube la factura si sus KPIs no crecieron.
3. **Métricas que no escalan.** Tarifa plana ilimitada donde el corporativo que consume un millón de unidades
   paga lo mismo que la startup.

---

## 3. La Pricing Matrix — el peldaño 2

> "the DEEP Model is used internally, while the pricing matrix is used externally." — Bush

**El DEEP es la cocina; la matriz es el menú.**

### Estructura

| Elemento | Contenido |
|---|---|
| **Eje horizontal** | Los 3 planes (Beginner / Intermediate / Advanced) |
| **Eje vertical** | Nombre · one-liner de audiencia · precio · métrica de valor · funciones |
| **Encabezado** | Nombre del plan + frase de *para quién es* |
| **Métrica de valor** | La cuota incluida en ese escalón — **va primero en la lista** |
| **Funciones** | **Máximo 3 a 5 destacadas** |
| **Pie** | CTA unificado, con el plan popular en alto contraste |

### Cuántos escalones: tres

| Plan | Rol |
|---|---|
| **1 · Starter** (beginner) | Gratis o muy barato; la primera victoria en **<7 minutos** |
| **2 · Pro** (intermediate) | El primer plan pago — **donde se concentra la mayoría de las conversiones autoservicio** |
| **3 · Enterprise** (advanced) | Donde la empresa cobra más y **crece junto al cliente** |

### Criterios de distribución

> "aim for no more than five features per plan. Ideally less." — Bush

- Si hay decenas de funciones secundarias, van en **una tabla comparativa desplegable debajo**, no en el
  bloque principal.
- **La métrica de valor es la primera viñeta** de cada plan, para que se escanee en menos de 5 segundos.
- Las funciones de cada plan **se corresponden con las soluciones del nivel** beginner/intermediate/advanced
  del DEEP (ver `12`).

### Los cuatro pasos para armarla

**1 · Nombrar los planes.**

> "Don't get fancy. A generic pricing plan name is better than something that confuses users." — Bush

Opciones que da: *Basic/Pro/Advanced* · *Free/Starter/Professional* · *Starter/Business/Enterprise* · o **por
resultado**, como PromoTix: *Ticketing / Ticket + Marketing / Professional*.

**2 · Resumir para quién es.** Una frase bajo el nombre ("para eventos que quieren herramientas extra de
marketing"). **Sin esa frase la página falla el 5-second skim test.**

**3 · Definir qué incluye.** Cuota de métrica de valor + 3 a 5 funciones distintivas.

**4 · CTAs.** Verbos estándar: *Get Started For Free*, *Try For Free*, *Start Free Trial*. El plan más
popular (habitualmente **el del medio**) va en color de alto contraste.

---

## 4. Cómo se conecta con la expansión y el NRR

> "Product-led companies are land-and-expand machines." — Bush

```
1 · LAND     entra gratis o con una tarifa baja (US$50/mes)
2 · USAGE    el producto entrega valor, el cliente consume más unidades
3 · EXPAND   la métrica de valor sube la tarifa sola (US$200 → 500 → 2.000/mes)
```

**NRR (Net Revenue Retention)** = qué porcentaje del ingreso recurrente de los clientes existentes se retiene,
contando expansiones, bajas de plan y cancelaciones:

```
NRR = (ARR inicial + Expansion MRR − Downgrade MRR − Churn MRR) / ARR inicial × 100
```

**Las tres consecuencias de aplicar la escalera:**

1. **La expansión es orgánica.** El cliente crece, contrata gente, manda más correos, vende más entradas → su
   consumo se dispara y **la factura sube sola, sin que un vendedor llame a renegociar**.
2. **Desaparecen los saltos bruscos.** En vez de exigir US$2.000/mes de entrada, arranca en US$50 y sube
   gradualmente.
3. **NRR por encima de 100%** — las expansiones superan a las bajas. Los niveles citados: **110% a 120%**, lo
   que el autor llama **Durable Growth**.

---

## 5. Las cuatro trampas de precios

El autor declara haber caído en todas.

| Trampa | Qué es | **La señal que la delata** |
|---|---|---|
| **1 · Falta de transparencia** | Precio escondido detrás de "Contact Sales" | **Ciclos de venta largos y pérdida del cliente SMB** |
| **2 · Incentivos desalineados** | Cobrar más sin entregar más valor — o al revés | **LTV que no sube y ARPU plano** |
| **3 · Saltos abruptos** | De US$0 o US$20/mes a US$2.000/mes sin peldaños | **Conversión trial→pago estancada** |
| **4 · Página confusa** | Tablas interminables con funciones técnicas sin explicar | **Falla el 5-second skim test** |

> "If you go to a company's website and don't see the price… it's expensive." — Bush
> "if users can't determine which plan is right… in less than five seconds", la página está rota. — Bush

**El caso Paddle (trampa 2, el mejor ejemplo del material):** si Paddle cobrara **US$99/mes fijos** por su
plan Pro y entrara un cliente del tamaño de Walmart procesando cientos de millones el primer mes, **el equipo
colapsaría de soporte sin ingreso que cubra el costo**. Al cobrar **un porcentaje del volumen procesado
(~3–5%)**, los incentivos se alinean: Paddle ayuda a su cliente a escalar **porque gana más cuando el cliente
factura más**.

**Sobre la trampa 3:** el salto abrupto es un **síntoma**, no la enfermedad. La causa raíz declarada es que
la empresa **no tiene una métrica de valor que escale limpiamente**, y entonces intenta capturar todo el
valor de golpe.

---

## Lo que el material NO cubre acá

- **No dice cómo se fija la cuota** de métrica de valor de cada plan (por qué 25 videos en Pro y no 40).
  Eso queda del lado del precio ideal (`16`).
- El **porcentaje de Paddle (3–5%)** viene con el formato corrompido en la cosecha; el orden de magnitud es
  ése pero conviene verificarlo antes de citarlo como dato duro.
- **No hay benchmark de NRR por segmento** — solo el rango 110–120% como referencia de "crecimiento
  duradero".
- **No trata precios anuales vs. mensuales**, descuentos, ni prueba de elasticidad más allá de Van Westendorp
  (`16`).
- **No cubre qué hacer con la base instalada** al cambiar la métrica de valor (eso está en el protocolo de
  migración de `12`).

## Lo que este archivo aporta al clon

Aporta el orden que casi nadie respeta: **la métrica de valor va antes que el precio**, y el precio antes que
la página. Con eso el clon puede frenar la pregunta típica ("¿cuánto cobro?") y devolver la anterior ("¿por
qué unidad cobrás, y sube cuando a tu cliente le va mejor?"). Las dos herramientas más usables son **el
scratchpad de tres preguntas** —que en el caso Senja mata la métrica intuitiva en dos movimientos— y **el
atajo diagnóstico**: mirá qué ítem aparece en todos los planes con distinto número, ésa es tu métrica. Y la
trampa de Paddle es el argumento más claro para cualquiera que cobre tarifa plana: el cliente que más éxito
tiene es el que más te cuesta, y no te está pagando por eso.
