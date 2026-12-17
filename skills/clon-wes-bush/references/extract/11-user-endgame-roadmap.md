# 11 · User Endgame Roadmap™ y el canvas del usuario (componente Usuario)

> **Capa 3 — El ProductLed System™.** Fuente: *The Product-Led Playbook*, Wes Bush (2024) — Etapa 1,
> componente *Understand Your Users Better Than Anyone Else*, con apoyo de *Product-Led Onboarding*
> (Ramli John con Wes Bush). Notebook `cffe45c5`. Extraído 2026-07-29.
> Segundo componente de los 9 (ver `09`). Alimenta a `12` (DEEP), `13` (oferta) y `23` (onboarding).

---

## ⚠️ Colisión de nombres a resolver en la auditoría

La cosecha devuelve **dos artefactos distintos con nombres casi idénticos**:

| Nombre | Componente | Secciones |
|---|---|---|
| **One-Page Endgame (OPE) Canvas™** | **Estrategia** (ver `10`) | Obvious Choice Statement · Where to Play · How to Win · Winning Picture · Strategic Choices |
| **User Endgame Canvas™** | **Usuario** (este archivo) | Ideal User · Core Outcomes · User Endgame Statement · desafíos por etapa |

Le pregunté explícitamente por el "One-Page Endgame (OPE) Canvas" y me contestó describiendo el **User
Endgame Canvas**. Puede ser (a) que sean dos lienzos distintos, (b) que el OPE sea el paraguas y el del
usuario un bloque adentro, o (c) confusión del notebook. **No lo resuelvo acá — queda como hallazgo para F3.**
Mientras tanto, el clon debe nombrar el artefacto por su contenido, no por la sigla.

---

## 1. Qué es el User Endgame

La declaración de **la transformación definitiva** —el resultado de alto impacto, el "superpoder"— que el
usuario adquiere cuando experimenta con éxito el valor central del producto.

**La analogía de Mario:**

> "Your product is the flower. That badass version of Mario is a successful user." — Bush

| Usuario actual | + Tu producto | = User Endgame |
|---|---|---|
| Mario chiquito, frustrado y limitado | La flor de fuego — **solo el medio** | El Mario invencible que tira bolas de fuego |

> "Upgrade your user, not your product." — Kathy Sierra, citada por Bush

### Por qué va antes que cualquier decisión de producto

1. **Evita construir para todos.** Servir a varios perfiles a la vez dispersa ingeniería y marketing.
2. **Dicta la arquitectura del modelo gratuito.** Para saber qué se regala y qué va detrás del paywall hay
   que saber **qué resultado mínimo necesita el usuario para su primer triunfo** (First Strike). Ver `12`.
3. **Gobierna el mensaje de la home.** La propuesta de valor no vende especificaciones: **promete el
   endgame**. Ver `13`.

### Comprador ≠ usuario

> "Users interact with your product while buyers make the purchasing decision." — Bush

| | Qué le importa |
|---|---|
| **Comprador** | Ejecutivo C-suite o director: ROI, compliance, presupuesto |
| **Usuario** | El profesional que opera a diario: velocidad, ergonomía, sacarse trabajo pesado de encima |

En sales-led se diseña para el comprador → productos rígidos que los usuarios detestan. En product-led se
diseña **obsesivamente para el usuario**, y cuando el usuario ama la herramienta se vuelve **evangelizador
interno** que le exige la compra a la dirección.

---

## 2. El User Endgame Roadmap™ — 5 etapas, 10 hitos

Mapea el viaje desde que alguien detecta el problema hasta que es cliente escalado. **Cada etapa tiene dos
hitos.**

| Etapa | Hito 1 | Hito 2 |
|---|---|---|
| **1 · SEARCH** | Problem Aware | Active Research |
| **2 · SELECT** | Visit | Sign Up |
| **3 · SETUP** | Profile | Onboarding |
| **4 · SHOWCASE** | **First Strike** | **KUI** (Key Usage Indicator) |
| **5 · SCALE** | Upgrade | Advance |

### Etapa por etapa, con sus fricciones típicas

**1 · Search.** *Problem Aware*: reconoce el dolor pero no conoce las herramientas. *Active Research*: busca
en Google, comunidades, colegas.
→ **Fricción:** sobrecarga de información, terminología confusa, miedo al cambio, incertidumbre técnica.

**2 · Select.** *Visit*: aterriza en la home. *Sign Up*: decide crear cuenta gratis.
→ **Fricción:** propuesta de valor vaga, formularios largos, **tarjeta de crédito obligatoria**, sin prueba
social.

**3 · Setup.** *Profile*: la plataforma hace **2 o 3 preguntas estratégicas** para personalizar según el rol.
*Onboarding*: los pasos técnicos mínimos.
→ **Fricción:** carga cognitiva, falta de claridad del paso siguiente, integraciones complejas.

**4 · Showcase.** *First Strike*: el instante exacto del primer valor tangible (el "aha"). *KUI*: la métrica
que confirma que se volvió **hábito recurrente**.
→ **Fricción — las tres brechas** (se corresponden con las tres capas de adopción de `06`):

| Brecha | Qué falta |
|---|---|
| **Product Gap** | Usabilidad, interfaz confusa |
| **Knowledge Gap** | Contexto teórico para entender el resultado |
| **Skill Gap** | Destreza práctica para ejecutar |

**5 · Scale.** *Upgrade*: el plan gratis le queda chico (volumen, marca, límites). *Advance*: funciones
avanzadas, expansión al resto del equipo, casos de uso co-desarrollados.
→ **Fricción:** saltos de precio abruptos, límites mal comunicados, sin tutoriales avanzados, términos de
cancelación poco claros.

---

## 3. El canvas del usuario: estructura y orden de llenado

Lienzo de **una sola página**, fuente única de verdad compartida entre ingeniería, producto, marketing y
ventas.

```
METADATOS:  empresa · autor · fecha
─────────────────────────────────────────────────────────────────────
BLOQUE SUPERIOR — alineación de valor
 [1] Ideal User (IUP)   [2] Core Outcomes        [3] User Endgame Statement
     el perfil que          · Fix      (dolor)        la frase que sintetiza
     obtiene el máximo      · Prevent  (riesgo)       la transformación final
     valor y no se va       · Improve  (mejora)
─────────────────────────────────────────────────────────────────────
BLOQUE INFERIOR — desafíos mapeados por etapa del roadmap
 [4] Search   [5] Select   [6] Setup   [7] Showcase        [8] Scale
     Top          Top          Top         First Strike        Top
     challenges   challenges   challenges  + métrica KUI       challenges
```

**Orden estricto de completado:**

1. **Ideal User** — perfil calificado por **motivación, habilidad y disparadores** (Fogg Behavior Model).
2. **Core Outcomes** — los tres resultados que percibe cuando tiene éxito, clasificados en **Fix** (corregir
   un dolor), **Prevent** (prevenir un riesgo) e **Improve** (mejorar una condición).
3. **User Endgame Statement** — sintetizar esos tres en **una sola frase**.
4–8. **Top challenges** por etapa, y en Showcase definir **First Strike + KUI**.

---

## 4. Cómo se investiga para llenarlo

El método prescrito es **entrevistas Jobs-to-be-Done** (Clayton Christensen), no suposiciones de oficina.

> El valor no lo fija la empresa: "Value is determined by users based on their context of use." — Ramli John
> "customers 'hire' products to solve a problem" — Clay Christensen

### A quién se entrevista — los cinco perfiles obligatorios

| Perfil | Qué se busca |
|---|---|
| **New users** | Qué los empujó a registrarse; primera impresión |
| **Shoppers** | Cómo evalúan alternativas y qué dudas los paralizan |
| **Active customers** | Hábitos de uso y qué es el valor real para ellos |
| **Inactive customers** | Dónde se estancaron y qué fricción cortó el uso |
| **Churned customers** | Las razones exactas de la cancelación |

⚠️ Entrevistar solo a los contentos es el sesgo clásico: **tres de los cinco perfiles son de gente que no
está usando el producto**.

### Las preguntas exactas

**Trabajo funcional y contexto:**
- ¿Cuáles eran las circunstancias exactas en tu vida o trabajo que te llevaron a buscar algo así?
- ¿Qué intentabas lograr concretamente cuando empezaste a usarlo?
- ¿Qué otras alternativas probaste o consideraste antes, y por qué no te funcionaron?

**Trabajo emocional y social:**
- ¿Cómo te sentiste cuando resolviste el problema con la plataforma?
- ¿Qué querías **evitar sentir** al buscar esta solución (miedo, frustración, agobio)?
- ¿Cómo cambió la percepción de tus colegas o tu jefe cuando empezaste a entregar estos resultados?

**Las cuatro fuerzas del progreso:**

| Fuerza | La pregunta |
|---|---|
| **Push** (empuje del problema) | ¿Cuál fue el punto de quiebre que te hizo decir "no puedo seguir haciendo esto a la vieja usanza"? |
| **Pull** (atracción de lo nuevo) | ¿Qué fue lo primero que viste y te hizo pensar "esto sí puede funcionar"? |
| **Anxiety** (ansiedad del cambio) | ¿Qué dudas o miedos tenías antes de crear la cuenta o cargar tus datos? |
| **Habit** (inercia vieja) | ¿Qué procesos viejos te costaba dejar para adoptar esto? |

---

## 5. Cómo distinguir el endgame real del supuesto

El riesgo declarado: los fundadores toman su propia jerga de industria ("drinking the jargon Kool-Aid") y
creen que el usuario los elige por las capacidades técnicas cuando solo quiere resolver un dolor cotidiano.

**Filtro A — los tres cerebros.** Someter el perfil ideal y el endgame a tres evaluaciones:

| Cerebro | Qué evalúa |
|---|---|
| **Head** | Lógica y datos: retención, tamaño de mercado |
| **Heart** | Intuición, empatía, alineación con los valores de la empresa |
| **Gut** | Instinto visceral: ¿vamos a disfrutar trabajando con este usuario? |

**Filtro B — telemetría y grabaciones**, para contrastar lo que dicen contra lo que hacen:

1. **La prueba de los 7 minutos.** Si el usuario no experimenta el resultado prometido en su primera sesión
   **en menos de 7 minutos**, el endgame definido está demasiado lejos de la realidad del onboarding actual.
2. **Curva de retención por hito.** Comparar la retención de quienes alcanzaron el hito hipotético (*Product
   Adoption Indicator*) contra los que no. **Si la curva de los que llegaron se aplana alta y se sostiene,
   el hito y el endgame quedan validados.**
3. **Brecha de jerga.** Si en las grabaciones el usuario se frena en pantallas con copy técnico, el equipo
   le está imponiendo su vocabulario.

---

## 6. Endgames bien y mal formulados

### Los cinco criterios de control

- [ ] **Comunica lo que NO es** — establece un límite claro
- [ ] **Es inspirador** — muestra al usuario transformado
- [ ] **Es simple** — cero jerga técnica
- [ ] **Es alcanzable** — promesa realista
- [ ] **El producto puede entregarlo** — alineado con las capacidades reales

### Los ejemplos buenos

| Empresa | Statement | Por qué funciona |
|---|---|---|
| **Canva** | "Design anything and publish anywhere" | Elimina la necesidad de ser diseñador |
| **Hotjar** | "Get insights to create digital experiences your users love" | No vende mapas de calor: vende entender al usuario |
| **Google** | "Find relevant answers to any question" | No habla de algoritmos |
| **Shopify** | "Build your dream business" | Trasciende el carrito de compras |
| **Zapier** | "Automate your busy work" | No habla de APIs ni webhooks |
| **ProductLed** | "Become the obvious choice in your market" | No vende consultoría: vende liderazgo de categoría |

### Los malos, y su corrección

| ❌ Mal formulado | Por qué está mal | ✅ Corrección |
|---|---|---|
| "Ofrecer la mejor plataforma de análisis de datos impulsada por IA" | Centrado en el producto (*la flor*), jerga vacía, no dice cómo mejora la vida de nadie | **"Tomá decisiones de negocio confiables en segundos sin saber SQL"** |
| "Ayudar a las empresas a gestionar proyectos de software" | Vago, genérico, se enfoca en la tarea administrativa y no en el resultado | **"Entregá proyectos de software a tiempo sin reuniones de seguimiento estresantes"** |
| "Dejar un legado en la industria" | Aspiración abstracta; no orienta ninguna decisión de diseño ni de onboarding | **"Construí un canal de ventas autoservicio que funcione sin el fundador"** |

**El patrón de las tres correcciones:** verbo en segunda persona + resultado concreto + **la restricción que
se elimina** ("sin saber SQL", "sin reuniones estresantes", "sin el fundador"). Ese "sin X" es lo que cumple
el criterio de "comunica lo que NO es".

---

## Lo que el material NO cubre acá

- **Cuántas entrevistas** hacen falta por perfil, ni cómo se reclutan (sobre todo los churned).
- **Cómo se sintetizan** los tres Core Outcomes en una frase: da criterios de evaluación del resultado, no un
  método de redacción.
- **Cada cuánto se revisa** el canvas ni qué lo dispara.
- El **Fogg Behavior Model** aparece nombrado como criterio de calificación del usuario ideal, pero **sin
  explicar cómo se aplica**.
- La relación exacta con el OPE Canvas de estrategia (ver la advertencia del principio).

## Lo que este archivo aporta al clon

Es el componente que hace la pregunta que reordena todo: **¿en qué se convierte tu usuario?**, no *qué hace
tu producto*. Aporta tres herramientas directas: **el roadmap de 5 etapas con sus 10 hitos**, que sirve de
mapa para ubicar dónde se está cayendo la gente; **el set completo de preguntas JTBD con las cuatro fuerzas**,
que es lo único del sistema que se puede ejecutar mañana sin tocar el producto; y **el par de filtros para
distinguir el endgame real del supuesto** — sobre todo la validación por curva de retención, que es lo que
convierte "creemos que el hito es X" en un dato. La tabla de endgames malos con su corrección es el material
más directamente reusable: el patrón "verbo + resultado + sin X" se aplica tal cual fuera del software.
