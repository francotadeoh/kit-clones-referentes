# 21 · El framework EUREKA: mapa de las seis etapas

> **Capa 6 — Onboarding táctico.** Fuente: *Product-Led Onboarding: How to Turn Users Into Lifelong
> Customers*, **Ramli John con Wes Bush**. Notebook `cffe45c5`. Extraído 2026-07-29.
> **Éste es el MAPA de la capa 6**; las etapas se desarrollan en `22`–`25`.
> Relación con `14`: el *Playbook* da la arquitectura macro (Bowling Alley), este libro la ingeniería fina.

---

## 1. La tesis: por qué el onboarding es el nudo

> "Two things remain irretrievable: time and first impressions." — Cynthia Ozick, citada por Ramli John

### La definición canónica

> El onboarding es "the process that takes people from perceiving… to adopting the product's value." — Ramli John

De ahí salen **los tres momentos** que estructuran todo:

| Momento | Qué pasa | Dónde ocurre |
|---|---|---|
| **MVP — Moment of Value Perception** | "Entiendo cómo esto me resuelve el problema" | En la web, el anuncio, la recomendación |
| **MVR — Moment of Value Realization** | "Lo probé y funcionó" → **First Strike** | Dentro de la app |
| **MVA — Moment of Value Adoption** | "Ya es parte de mi rutina" → **PAI** | En el uso habitual |

### Los tres mitos que desarma

| Mito | La realidad |
|---|---|
| **El objetivo es un único momento "ajá"** | No es un evento aislado: es una **trayectoria continua** de momentos ajá |
| **El onboarding empieza después del registro** | **Empieza en el primer anuncio, artículo o recomendación.** Medirlo solo dentro del software ignora la fase de adquisición |
| **Termina cuando el usuario paga** | Convertirlo en pagador no garantiza que esté sacando utilidad real |

> "guiding them through a series of 'Aha' moments" — Ramli John
> "plant the seed of future value at the very first touchpoint" — Ramli John
> "paying users are not the same as successfully onboarded users" — Jonathan Kim
> "User onboarding is a continuous process." — Ramli John

### Las tres razones por las que es *el* nudo

1. **Es la única experiencia 100% universal.** Pocos hablan con ventas o leen la documentación; **todos los
   registrados pasan por el onboarding.**
2. **Es el mayor cuello de conversión.** Sin onboarding intencional, el abandono inicial es catastrófico.
3. **Dispara el círculo de la muerte del mal onboarding:** al ignorar la activación, la empresa compensa la
   caída de ingresos **gastando más en captar registros nuevos**; como la fuga interna sigue, los nuevos
   también se van, **el CAC se dispara** y la rentabilidad se destruye.

💡 El tercer punto es el argumento económico que hay que usar con quien quiere "meterle más marketing":
**sin arreglar la fuga, más tráfico es más costo, no más ingreso.**

---

## 2. La evidencia sobre retención

> "40% to 60% of users will sign up once and never come back." — Ramli John

### Caso HubSpot Sidekick — el efecto multiplicador de la semana 1

> "a 15% lift in retention during that week resulted in a 50% increase" — Ramli John

**+15% de retención en la semana 1 → +50% de usuarios retenidos en la semana 10.**

### Estudio InnerTrends — las curvas de la primera semana

Comparando quienes completaron el onboarding inicial contra quienes no:

| Momento | Diferencia |
|---|---|
| **Semana 2** | **38% más de probabilidad de volver** |
| **Semana 12** | **Casi el triple (3x) de retención** |

> "users who completed the initial onboarding process were 38% more likely to return" — Ramli John

⚠️ **Lo que estos dos datos dicen juntos:** el efecto de la primera semana **no es lineal, es compuesto**.
Una mejora modesta en la semana 1 se multiplica con el tiempo — por eso el onboarding rinde más que casi
cualquier otra optimización.

### El diagnóstico de churn

> "failure to successfully onboard the customer and loss of the champion" — David Skok (Matrix Partners)

Si el usuario no experimenta valor temprano, el producto **se vuelve un gasto prescindible en la primera
revisión de presupuesto** del cliente.

---

## 3. El mapa EUREKA

| Letra | Etapa | Qué produce |
|---|---|---|
| **E** | **Establish an onboarding team** | Estructura organizacional |
| **U** | **Understand your users' desired outcomes** | Investigación cualitativa (JTBD) |
| **R** | **Refine your success milestones** | Definición de PAI / First Strike / PQL |
| **E** | **Evaluate your onboarding path** | Línea recta, reducción de fricción |
| **K** | **Keep new users engaged** | Bumpers de producto y conversacionales |
| **A** | **Apply the changes and repeat** | Sprints Triple A, iteración |

---

## 4. Etapa por etapa: entregable, por qué va ahí, qué pasa si se saltea

### E · Establish an onboarding team

**Entregables:** un equipo multifuncional (product managers, marketing, customer success, ingeniería, UX,
ventas) + **patrocinio ejecutivo** + **una definición unificada y por escrito de "usuario activado"**.

**Por qué va primero:** el onboarding cruza adquisición, activación y retención — no se puede construir con
los departamentos aislados.

> "Onboarding can't just be quilted together from the work of different teams." — Ramli John
> "If no one owns it, then it won't be prioritized." — Ramli John

**Si se saltea:** falta de propiedad. **El onboarding cae en tierra de nadie.**

### U · Understand your users' desired outcomes

**Entregables:** el **User Success Canvas** + los trabajos funcionales, emocionales y sociales (JTBD) + el
diagnóstico de **las cuatro fuerzas del progreso** (Push, Pull, Anxiety, Inertia).

**Por qué va antes de medir:** primero hay que descubrir **qué versión mejorada de sí mismo está intentando
comprar el usuario** (el Mario con la flor, ver `11`).

**Si se saltea:** se diseña el onboarding alrededor de **las funciones del producto** en vez de la
transformación del cliente.

### R · Refine your onboarding success milestones

**Entregables:** el **First Strike** definido con precisión + el **PAI (Product Adoption Indicator)** —la
métrica acotada en el tiempo que correlaciona con la retención— + los criterios de **PQL**.

**Los PAI oficiales del libro:**

| Producto | PAI |
|---|---|
| **Slack** | Equipos que envían **2.000 mensajes** — **93% de probabilidad de retención** |
| **Facebook** | Agregar **7 amigos en los primeros 10 días** |
| **Twitter** | Seguir a **30 usuarios** al iniciar la cuenta |

**Por qué va acá:** traduce la meta cualitativa de la etapa U en **un umbral cuantitativo**.

> "If you do not know where you are going, every road will get you nowhere." — Ramli John

**Si se saltea:** criterios ambiguos de activación; se confunden métricas de vanidad (crear cuenta, iniciar
sesión) con éxito real, **celebrando picos de registros que cancelan semanas después**.

### E · Evaluate your onboarding path

**Entregables:** el mapa de la experiencia actual + la **línea recta** + el triaje de semáforo.

```
RUTA ACTUAL: ~50 pasos
   ├─ ELIMINAR 30-40%   pasos rojos (burocracia)
   └─ POSTERGAR ~20%    pasos amarillos (configuración avanzada)
        ↓
LÍNEA RECTA: 5 a 8 pasos verdes  →  Time-to-Value < 7 minutos
```

> "50% of required user onboarding steps are rubbish." — Wes Bush

**Por qué va después de R:** **solo se puede encontrar el camino más corto cuando ya está fijado el
destino.** Sin First Strike definido no hay criterio para decidir qué paso es imprescindible.

**Si se saltea:** el flujo queda inflado con 30%+ de pasos inútiles.

### K · Keep new users engaged

**Entregables:** el sistema de contención sobre el modelo de **BJ Fogg (B = MAP)** + product bumpers +
conversational bumpers (detalle en `14` y `24`).

| Palanca de Fogg | Con qué se activa |
|---|---|
| **Motivación** | Testimonios, barras de progreso, recordar el deseo |
| **Habilidad (ability)** | La línea recta, plantillas precargadas, machetes |
| **Prompt** | Disparadores in-app (product) y mails/SMS (conversational) |

> "Motivation, Ability, and Prompt must converge simultaneously." — Dr. BJ Fogg

**Por qué va después de E:** **los topes se instalan sobre una línea recta ya simplificada.** Sumar modales,
correos y alertas sobre un flujo confuso **solo acelera la frustración**.

**Si se saltea:** no hay mecanismo para rescatar al **40-60%** que abandona en la primera sesión.

### A · Apply the changes and repeat

**Entregables:** el **Triple A Sprint Cycle** + split testing contra la versión vieja + tableros de
aprendizajes compartidos con toda la empresa + las dos estrategias de onboarding secundario.

**Si se saltea:** se cae en el patrón del **gran lanzamiento** — tocar el onboarding una vez al año y dejar
que se corrompa a medida que se agregan funciones.

---

## 5. Cuánto tarda un ciclo

```
ANALYZE  → métricas del scorecard y caídas en analytics
ASK      → hipótesis de mejora, priorizadas con matriz
ACT      → desplegar el experimento
```

📊 **Un ciclo Triple A dura 30 días** (o sprints de 2 a 4 semanas de experimentación rápida). **No es un
proyecto anual: es una rutina.**

### Después del onboarding inicial

| Estrategia | Qué hace | Ejemplo del libro |
|---|---|---|
| **Going deeper** | Una vez alcanzado el PAI, guiar a configuraciones avanzadas | Integrar el píxel de Facebook en **Calendly** |
| **Going wider** | Educar en problemas adyacentes → upgrade o módulos | Pasar de chat en vivo a automatización con chatbots en **Intercom** |

---

## Lo que el material NO cubre acá

- **Cuánto dura el ciclo EUREKA completo** (las seis etapas la primera vez): solo se declara la duración del
  sprint de iteración de 30 días.
- **Cuándo se vuelve a la etapa U**: no hay regla de cada cuánto se re-investiga al usuario.
- **El tamaño mínimo del equipo de onboarding** ni qué hacer si una sola persona cubre todos los roles
  (parcialmente tratado en `34`).
- **Cómo se valida estadísticamente un PAI** — el 93% de Slack se cita como resultado, sin el método.
- **Las cuatro fuerzas del progreso** se nombran acá con "Inertia" y en `11` con "Habit" — **misma fuerza,
  dos nombres** en el material cosechado.

## Lo que este archivo aporta al clon

Es el mapa que ordena la capa táctica y, sobre todo, **el argumento económico para priorizar el onboarding
sobre el marketing**: el círculo de la muerte explica por qué meterle más tráfico a un producto que no activa
solo sube el CAC. Aporta la evidencia dura que casi nadie tiene a mano —**+15% en la semana 1 = +50% en la
semana 10**, y **3x de retención en la semana 12**— que es lo que convierte "hay que mejorar el onboarding"
en una decisión de negocio. Y aporta **la lógica del orden**, que es lo que hace útil el framework como
diagnóstico: si alguien está poniendo mails de rescate (K) sin haber definido su First Strike (R), está
construyendo sobre arena, y el clon puede decirle exactamente en qué etapa retroceder.
