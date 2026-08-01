# 16 · Economía de la unidad: LTV, CAC y umbrales

**Capa 2 · Métodos** · extraído 2026-07-29 · fuente: *$100M Offers*, *$100M Leads*, *$100M Money Models*,
*The Lost Chapter*, masterclasses de Acquisition.com

Descarta las métricas de vanidad (seguidores, tráfico bruto, capturas de Stripe) y decide por **economía
unitaria + velocidad de caja**. Complementa `06` (pricing) y `15` (money models).

---

## 1 · LTV mal calculado vs. LTGP

**Lifetime Revenue** = todo lo que el cliente paga.
**LTGP (Lifetime Gross Profit)** = **lo que queda después de descontar todos los costos directos de entrega**
a lo largo de la vida del cliente. **Ese es el LTV que usa.**

**Por qué.** Los ingresos brutos no pagan la pauta, el alquiler ni la nómina. **El margen bruto es lo que
financia la adquisición del próximo cliente.**
**Cita.** "Lifetime gross profit is all the money a customer ever spends on your stuff minus all the money it
takes to deliver it."

**Las 3 fórmulas:**
```
1) LTGP = precio (mensual o por transacción) × margen bruto % × duración promedio

2) Para suscripciones:   duración (meses) = 1 / churn mensual %
                         LTGP = (precio mensual × margen bruto %) / churn mensual %

3) "Back of napkin" a 12 meses:
   LTGP = (ingresos totales del año − COGS totales) / clientes únicos del año
```

**El ejemplo:** servicio a **USD 1.000/mes**, costo directo de entrega **USD 100/mes** → **margen 90%**.
Permanencia promedio **5 meses** (= **20% de churn mensual**, porque 1/0,20 = 5).
**LTGP = 1.000 × 90% × 5 = USD 4.500.**

---

## 2 · CAC fully loaded — los costos que todos olvidan

```
CAC = gasto total de adquisición del período (marketing + ventas) / clientes nuevos del período
```

El error más grave es contar **solo el ad spend**. El **CAC totalmente cargado** suma:
1. **Ad spend** — lo que va a las plataformas.
2. **Nómina y comisiones de ventas** — setters, closers, director de ventas.
3. **Nómina de marketing** — media buyers, creadores de contenido, videógrafos, editores, diseñadores,
   copywriters.
4. **Agencias, contratistas y freelancers** — retainers, creadores UGC, SEO.
5. **Software de adquisición** — CRM, tracking (Hyros), dialers, servidores de mail saliente.

**El ejemplo, con 100 clientes adquiridos:** ad spend **USD 10.000** + ventas **5.000** + marketing **4.000**
+ software **1.000** = **USD 20.000** → **CAC real USD 200**.
**Midiendo solo el ad spend habrían dicho USD 100 — la mitad.**

---

## 3 · La matriz de umbrales

**Umbrales canónicos:** ver `00-umbrales-canonicos.md` — ante discrepancia, manda ese archivo.

| Métrica | Umbral | Decisión que dispara |
|---|---|---|
| **LTV:CAC** | **< 3:1** | arreglar el modelo o frenar |
| LTV:CAC digital / SaaS automatizado | **3:1** | mínimo para escalar |
| LTV:CAC servicios con humanos | **piso 6:1-10:1 · objetivo de diseño 10:1-20:1+** | requerido por la mano de obra |
| **Payback period** | **≤ 30 días** | habilita Client Financed Acquisition |
| Margen bruto servicios | **≥ 80-90%** | mínimo aceptable |
| Margen bruto producto físico | **30-40%** | estándar e-commerce |
| **Churn mensual** | **> 20%** | **pausar la expansión de pauta** ("balde roto") |
| **Churn mensual** | **> 30%** | **parar la pauta ya + rediseñar el producto** |
| Close rate | **> 80%** | subir el precio 3× a 4× |

> Nota de corrección (canónico §2 y §7): el piso de servicios con humanos se da como **banda 6:1-10:1**, no
> como un corte único — la única cita textual del material está elidida y no permite decidir entre 6:1 y 10:1;
> el **10:1-20:1+** es objetivo de diseño, no pase/no-pase. Y el churn tiene **dos** disparadores distintos
> (>20% pausa la pauta · >30% rediseña el producto), que este archivo daba antes como uno solo.

### La escala completa de LTV:CAC
- **< 1:1** — el negocio **pierde plata con cada cliente nuevo**.
- **< 3:1** — negocio frágil. Dato duro: **el 100% de las empresas que le piden ayuda a Acquisition.com y no
  pueden escalar están debajo de 3:1**.
- **3:1** — mínimo aceptable **solo** para digital, SaaS o 100% automatizado.
- **5:1 a 6:1** — **el punto dulce** de la mayoría de los negocios sanos.
- **10:1 a 20:1+** — **objetivo de diseño** en B2B, equipos de venta telefónica y entrega intensiva en mano de
  obra: la intervención humana exige colchón para las ineficiencias de contratar y gestionar. El **piso** de
  esta categoría es una **banda 6:1-10:1**, no un número.
- **30:1 a 100:1+** — *"infinite money glitch"*: arbitraje masivo, **volcar de inmediato todo el capital
  disponible a publicidad**.

> Nota de corrección (canónico §2): el *infinite money glitch* **arranca en 30:1**, no en 10:1 — la banda
> comprimida "10:1 a 30:1+" que da `22` está descartada. Con 12:1 un servicio está **recién en el piso de su
> categoría**, no en "volcá todo el capital". Y **30:1+ no es un mínimo para servicios**: eso es la escala
> leída como tres mínimos alternativos (el error que traía `06`).

**El ratio solo NUNCA decide.** El gate de escalar son las **4 condiciones simultáneas** de §6. Un servicio a
7:1 no queda aprobado ni reprobado por el ratio: está en el punto dulce, por debajo del objetivo de diseño de
un servicio con mano de obra, y escala **solo si cumple las otras tres**.

### Payback
**≤ 30 días** es el umbral sagrado (CAC + costos directos). Habilita crédito empresarial a tasa cero → CFA
(→ `15`).
**A 7 días o 1 día:** se rota y reinvierte **el mismo capital publicitario entre 4 y 30 veces en el mismo
mes**. Ahí el crecimiento se vuelve exponencial.

### Churn mensual — la escala
| Churn mensual | Lectura |
|---|---|
| **> 30%** | *churn factory*: el producto es deficiente. **Parar la pauta ya + rediseñar el producto** |
| **> 20%** | "balde roto": **pausar la expansión de pauta** y arreglar el producto antes de meter tráfico frío |
| **18-20%** | **benchmark, no decisión**: promedio general del mercado de consumo (las comunidades en **Skool** promedian **20% de churn / 80% de retención**) |
| **10-18%** | ⚠ **zona sin criterio en el material**: no dispara el freno **y no habilita escalar**. Se diagnostica con la curva por cohorte (→ `24`), que suele mostrar que el agujero está en la entrada (onboarding), no en la base |
| **5-10%** | retención saludable — cumple la condición 3 del gate de §6 |
| **< 5%** | **clase mundial** — equivale a 20 meses de permanencia promedio |

> Nota de corrección: este archivo daba **>30%** en §3 y **>20-30%** en §6 como el mismo disparador. Son
> **dos** decisiones distintas: **>20% pausa la pauta · >30% rediseña el producto** (canónico §1). Y el
> 18-20% de Skool es benchmark de mercado, no un umbral que dispare nada.

**Margen neto:** **20% a 30%+** para ser un negocio altamente rentable y vendible.
> ⚠ `06` da **20-40%+** para servicios optimizados. Ninguna de las dos versiones está auditada contra los
> raws: se **da la banda (20-30% / 20-40%), nunca un corte** (canónico §6).

---

## 4 · El orden de auditoría: de atrás hacia adelante

**Back to front.** La publicidad está adelante, pero **la capacidad de gastar en publicidad depende de la
parte trasera del negocio.**

```
1. LTV/LTGP y churn  →  2. Pricing y márgenes  →  3. Conversión y ventas  →  4. Tráfico y CAC
```

1. **LTV/LTGP y churn** — salud del producto y retención. Si la retención es mala, **el producto es
   deficiente**, y aumentar marketing es *"verter agua en un balde perforado"* — además de **acelerar el boca
   a boca negativo**. → la misma imagen, aplicada a la ecuación `% referidos − % churn`, en `13` §1.
2. **Pricing y estructura de oferta.** El dato que justifica el orden: **el precio es 6 veces más potente
   sobre el beneficio neto que conseguir más clientes, y 2 veces más potente que reducir el churn.** Corregir
   el precio genera caja **instantánea, sin costo operativo**.
3. **Conversión y proceso de ventas** — show rate, offer rate, close rate y **% de caja cobrada por
   adelantado**. Que cada prospecto que ya entra se monetice al máximo **antes** de gastar más en pauta.
4. **Tráfico y CAC** — ad spend, costo por engaged lead, ROAS, volumen de creativos. Recién acá **se abre el
   grifo**.

---

## 5 · Caja contra ganancia contable

> **"The number one rule of business is don't go out of business. And what's the thing that prevents you from
> going out of business? Cash flow."**

Las empresas **no quiebran por falta de utilidad contable**: quiebran por **asfixia de caja**, sin poder pagar
nómina y proveedores.

**La trampa del devengo.** En recurrencia, B2B con pagos a 60-90 días o contratos, la contabilidad muestra
ganancias "en papel" que **todavía no están en el banco**. Si pagás CAC y sueldos hoy y cobrás a 90 días,
**crecer rápido te funde**.

**La mentira de "reinvierto todo en crecimiento".**
> **"Not making a profit is not reinvesting everything in the business. It means that your business sucks."**

Si de verdad estás reinvirtiendo, **podés medir el ROIC**: si ponés **USD 25.000** en infraestructura o
inventario y no obtenés **3× a 10×** de retorno en flujo de caja futuro, no estás reinvirtiendo en
crecimiento — **estás administrando un negocio ineficiente**.

---

## 6 · Cuándo frenar y cuándo escalar

**FRENAR la publicidad cuando:**
- **LTV:CAC < 3:1** (o LTGP < CAC) — cada cliente destruye capital.
- **Payback > 30 días sin caja de respaldo** ni líneas de crédito → acelerar anuncios termina en quiebra por
  flujo de caja.
- **Churn mensual > 20%** — inyectar tráfico frío a un producto que la gente abandona **desata boca a boca
  negativo**: se **pausa la expansión de pauta**. Con **> 30%** además se **rediseña el producto**.
  (Valor correcto: son dos umbrales, no "20-30%" como uno solo — canónico §1.)
- **La señal fina del boca a boca negativo:** **tu CAC sube sustancialmente más rápido que los CPM**.
  Significa que la gente ve tus anuncios y no compra **porque alguien le dijo que tu servicio es malo**.
- **Colapso de capacidad operativa:** más clientes degradan el tiempo de entrega o bajan la satisfacción.

**ESCALAR — las 4 condiciones simultáneas:**
1. **CFA cumplido:** efectivo cobrado en ≤30 días **>** CAC + COGS.
2. **LTV:CAC ≥ 3:1** (digital) o **≥ 6:1-10:1** de piso (servicios), con **10:1-20:1+** como objetivo de
   diseño. En la banda 6:1-10:1 **decide el resto del gate, no el ratio**.
3. **Churn mensual < 5-10%**, con buena retención al mes 12.
4. **Margen bruto de servicio ≥ 80%.**

Con las cuatro cumplidas: **volcar todo el capital disponible a las campañas y subir presupuestos sin límite
hasta chocar con la restricción operativa.**

**Citas.** "He who can make his customers the most valuable wins." · "Gross profit is… the actual money you
use to acquire customers, pay rent, cover payroll."

---

## Lo que este archivo aporta al clon

- **La corrección del error más común:** medir LTV sobre ingresos en vez de margen bruto, y medir CAC solo
  con el ad spend. Con las 5 categorías de costo olvidadas y el ejemplo donde el CAC real es **el doble** del
  que creían.
- **La fórmula de LTGP por churn** (`duración = 1/churn`), que permite calcular el LTV de una membresía con
  un solo dato que el dueño ya tiene.
- **La matriz de umbrales como tabla de decisión** — cada número dispara una acción concreta, no una
  reflexión.
- **La escala completa de LTV:CAC**, con el dato más útil para diagnosticar: **el 100% de las empresas que no
  pueden escalar están debajo de 3:1**, y el sweet spot real está en **5:1 a 6:1**. Este archivo es la
  **autoridad** de esa escala para todo el clon (junto con `26`); `06`, `12` y `15` la recortaban en puntos
  distintos y quedaron corregidos contra `00-umbrales-canonicos.md`.
- **El orden de auditoría back-to-front** — retención → precio → conversión → tráfico. Es el esqueleto del
  demo F4 y de cualquier diagnóstico que haga el clon.
- **El dato que justifica empezar por el precio:** **6× más potente que conseguir más clientes, 2× más que
  reducir churn.**
- **La escala de churn con referencia de mercado** (Skool promedia 20% mensual; <5% es clase mundial):
  permite decirle a alguien si su retención es mala **comparada con qué**.
- **La señal fina de boca a boca negativo** — CAC subiendo más rápido que los CPM — que distingue "el mercado
  está más caro" de "tu producto tiene mala fama".
- **El corte contra la excusa de "reinvierto todo":** si no podés mostrar ROIC de 3× a 10×, no es
  reinversión.
- **Las 4 condiciones simultáneas para escalar**, que le dan al clon un permiso o un freno claro en vez de
  una opinión sobre "invertir en marketing".
