# 36 · PLG 3.0 aplicado: qué se instrumenta con agentes y qué no

> **Capa 8 — Aplicación.** Fuentes: las tres. Notebook `cffe45c5`. Extraído 2026-07-29.
> **El archivo que conecta el sistema con el stack de automatización.** Ver `03` (las eras), `24` (bumpers),
> `26` (PQL), `33` (fuera del SaaS hay que fabricar la señal).

> ⚠️ **Variante de nombre:** este raw llama a PLG 3.0 **"Agent Experience Era"**; el glosario (`31`) la llama
> "Autonomous Era". Ambas aparecen en el material — el clon puede usar cualquiera, mencionando la otra.

> "Your product should be your best employee, salesperson, and customer service rep." — Bush

---

## 1. Qué se automatiza — las cinco piezas, con su cadena completa

```
DATO DE ENTRADA  →  REGLA DE DISPARO  →  SALIDA
```

| # | Pieza | **Dato que la alimenta** | **Regla que la dispara** | **Salida** |
|---|---|---|---|---|
| **1** | **Bumpers conversacionales** | Telemetría in-app en tiempo real (pasos completados o abandonados) + marcas de tiempo | Un evento clave **no ocurre dentro del intervalo** (creó la cuenta y no completó el paso verde #1 en 2 horas) — **o al revés**, alcanzó el First Strike | Mensaje personalizado y oportuno por mail, SMS o in-app |
| **2** | **Scoring de PQL** | Respuestas de perfilamiento (rol, tamaño) **+** telemetría (logins, velocidad de adopción, First Strike, volumen acumulado) | `IUP + Setup + First Strike + KUI` | Score numérico, etiqueta PQL/SQL en el CRM y **alerta al sales coach** |
| **3** | **Tablero True North** | Las 6 métricas GTM + las 3 de salud del negocio | **Cierre de ciclo semanal** (ej. domingo a medianoche) | Scorecard actualizado, conversión paso a paso y **el cuello de la semana resaltado** |
| **4** | **Onboarding dinámico** | Rol e intención elegidos en el perfilamiento | Primera sesión tras el registro | Línea recta **adaptada al caso de uso**: checklist con progreso precargado, estados vacíos poblados con plantillas, y **lo irrelevante eliminado** |
| **5** | **Detección de riesgo** | Frecuencia de login y ritmo de actividad, **cruzados con el encaje al cliente ideal** | Cuenta de **alto encaje** con caída sostenida de logins o estancamiento antes del PAI | Se marca como *heartbreaker*, se disparan campañas de reenganche o **una oferta automática de extensión de prueba** |

💡 **La pieza 1 tiene la lógica más fina y es la más copiable:** el mismo motor dispara **por ausencia** (no
hizo X en N horas) **y por presencia** (llegó al hito). La mayoría solo programa la primera mitad y se pierde
el mail de celebración, que es el que consolida el hábito.

---

## 2. Qué NO se automatiza — se degrada si lo hacés

| Pieza | Por qué se degrada |
|---|---|
| **Convicción estratégica y alineación del liderazgo** | **No es un cálculo, es una decisión de visión y cultura.** Si la dirección aprueba PLG como experimento pasivo automatizado, sin compromiso humano real, **colapsa ante el primer obstáculo financiero** |
| **Investigación cualitativa (entrevistas JTBD)** | Automatizar el descubrimiento con analítica o encuestas frías **impide captar las tensiones psicológicas** — qué ve, siente y escucha alguien cuando tiene éxito |
| **Debates estratégicos (SAM y MFM)** | Exigen ponderar trade-offs complejos (¿abrimos freemium? ¿reasignamos ingeniería?). **Un agente no puede evaluar la disposición al riesgo ni la visión cultural del equipo** |
| **Onboarding manual de investigación (white-glove)** | Automatizar antes de haber guiado a mano a los primeros clientes **impide descubrir dónde se traba la gente**. La interacción directa es la materia prima de la automatización posterior |

⚠️ **El patrón que une a las cuatro:** son las piezas donde **el output no es la decisión sino el
entendimiento**. Un agente puede ejecutar una decisión tomada; no puede tomar la decisión de a quién servir,
ni descubrir lo que la gente no sabe decir.

---

## 3. El orden de automatización — no se saltea

> "optimizing onboarding without a clear offer is futile." — Bush

**El error más caro documentado es la automatización prematura**: programar analítica avanzada, tours
in-app o secuencias de mail **antes de tener clara la propuesta de valor y la línea recta**.

```
FASE 1 · Clarificar la oferta          manual, copy estático
    ↓
FASE 2 · Mapear y simplificar          sacar 30-40% de los pasos
    ↓
FASE 3 · Product bumpers               checklists in-app, no-code
    ↓
FASE 4 · Conversational bumpers        mails disparados por conducta
    ↓
FASE 5 · Scoring de PQL y ruteo al CRM
```

| Fase | Por qué va ahí |
|---|---|
| **1** | **Automatizar la atracción hacia una oferta confusa solo acelera el fracaso** |
| **2** | **Automatizar un flujo burocrático es automatizar la fricción** |
| **3** | Recién con la ruta óptima descubierta se instalan componentes dentro de la interfaz |
| **4** | Se reemplazan las secuencias por calendario por secuencias **por evento real** |
| **5** | **Solo cuando hay volumen constante de usuarios activados** tiene sentido alimentar al equipo comercial |

💡 **Las dos primeras fases son manuales.** Ése es el punto: la automatización empieza en la fase 3, y
cualquiera que arranque por ahí está construyendo sobre algo que todavía no entiende.

---

## 4. Cómo se lee esto para un negocio chico con asistentes de IA

*(Lectura de este extract, no del material.)*

- **Las fases 1 y 2 no las hace ningún agente** — son decisiones sobre papel: qué promete la oferta y cuál es
  el camino más corto al primer resultado.
- **Las fases 3 a 5 son exactamente lo que un asistente de WhatsApp puede hacer**: checklist guiada, mensajes
  disparados por comportamiento, y marcado de quién está listo para una conversación.
- **Pero requieren la señal**, y fuera del software **hay que fabricarla** (ver `33`): sin un evento que
  registre "esta persona llegó a su primer resultado", ninguna de las tres se puede disparar.
- **La detección de heartbreakers es la de mayor retorno inmediato** en un negocio de membresía: alto encaje
  + actividad cayendo = alguien que va a irse y todavía se puede recuperar.

---

## Lo que el material NO cubre acá

- **No hay herramientas nombradas** para armar esto más allá de Sherlock y las de analítica ya citadas.
- **No dice qué intervalos usar** en las reglas de disparo más allá de los ejemplos (2 horas, 24 horas,
  domingo a medianoche).
- **No cubre qué pasa cuando el agente se equivoca** — no hay tratamiento de falsos positivos en el scoring
  ni de mensajes disparados a destiempo.
- **Los "respaldos teóricos" de cada pieza vinieron vacíos** en la cosecha: están los encabezados sin cuerpo.
- **No hay nada sobre PLG 3.0 como consumo máquina-a-máquina** en este raw, pese al nombre: todo lo que trae
  es automatización clásica por reglas. Lo de agentes autónomos evaluando y adoptando software está en `03`.

## Lo que este archivo aporta al clon

Es el puente entre el sistema y la ejecución técnica, y su aporte central es **el orden**: las dos primeras
fases son manuales y no se pueden saltear. Con eso el clon puede frenar el impulso más común de cualquiera
con herramientas a mano —*"¿qué automatizo primero?"*— y devolver la pregunta correcta: **¿ya está clara la
oferta y ya sacaste los pasos inútiles?** Si no, automatizar solo hace más rápido lo que no funciona.

Aporta además **la tabla de cinco piezas con dato → regla → salida**, que es directamente una especificación
técnica: cualquiera de las cinco se puede construir leyendo esa fila. Y la lista de lo que **no** se
automatiza protege lo que realmente importa: las cuatro piezas donde el output no es una decisión sino el
entendimiento — y ésas siguen siendo trabajo humano.
