# 14 · Bowling Alley Framework™ y el estándar de los 7 minutos (componente Onboarding)

> **Capa 3 — El ProductLed System™.** Fuente: *The Product-Led Playbook*, Wes Bush (2024) — Etapa 2, quinto
> componente del sistema; con apoyo de *Product-Led Onboarding* (Ramli John con Wes Bush).
> Notebook `cffe45c5`. Extraído 2026-07-29.
> **La ejecución táctica se profundiza en la capa 6** (`21`–`25`, EUREKA). Acá va la arquitectura macro.

---

## 0. El problema que ataca

> "40 to 60% of users who sign up for your product never return." — Bush

Y no se van por falta de interés: se van por obstáculos, flujos de configuración largos y falta de guía.

> "Please make this easy!" — Bush

---

## 1. La metáfora completa

| Elemento | Qué representa |
|---|---|
| 🎳 **La bola** | El usuario recién registrado. Se lanza al crear la cuenta, con inercia (intención) pero **vulnerable a desviarse** ante cualquier resistencia |
| 🛣️ **La calle** *(lane)* | La interfaz y el flujo desde el registro hasta el resultado. La calle ideal es una **línea recta**: el camino más corto, sin pasos innecesarios |
| 📍 **Los pinos** | El **First Strike** — experimentar el valor central de forma clara e innegable |
| 🕳️ **Las canaletas** *(gutters)* | Los puntos de fricción y abandono a los costados: un formulario confuso, una verificación de mail bloqueante, un panel vacío. **Caer ahí = cerrar la pestaña y no volver** |
| 🚧 **Los bumpers** | Los topes que en el bowling infantil impiden que la bola se caiga. Acá son de **dos tipos** |

**La idea central:** no se le pide al usuario que tire mejor — **se le ponen los topes**.

---

## 2. Product Bumpers — los topes de adentro

Elementos de diseño e interacción **dentro del software**. Reducen la carga cognitiva.

**El marco psicológico:** el modelo de comportamiento de **BJ Fogg (B = MAP: Motivación + Habilidad +
Prompt)**. Los product bumpers **suben la habilidad** (hacen la tarea más fácil) y **suben la motivación**
(muestran el progreso acumulado).

> "Motivation, Ability, and Prompt must converge simultaneously." — BJ Fogg / Ramli John

| Bumper | Qué hace | Cuándo se dispara |
|---|---|---|
| **Welcome message** | Saluda y **reitera la propuesta de valor** para levantar la motivación | Inmediatamente tras el primer login |
| **Product tour** | Guía por las áreas clave, **omitiendo lo no esencial** | Al primer ingreso o tras el perfilamiento |
| **Progress bar** | Muestra cuánto avanzó y cuánto falta | Durante flujos de configuración por pasos |
| **Checklist** | Parte la tarea grande en pasos chicos, **con lo ya logrado precargado** | En el panel principal |
| **Tooltips y hotspots** | Explicación contextual de un botón o campo | Al pasar el cursor o hacer clic en funciones clave |
| **Empty states** | Reemplaza la pantalla vacía por plantillas o un CTA claro | Cuando una sección no tiene datos |

💡 El detalle del checklist —**precargar las acciones ya cumplidas**— no es cosmético: es el efecto de
progreso dotado, y es lo que separa un checklist que motiva de uno que abruma.

---

## 3. Conversational Bumpers — los topes de afuera

Mensajes y disparadores **fuera del producto**, para cuando el usuario no está adentro o ya cayó en la
canaleta. Canales: **email, SMS, push, chat in-app e incluso correo postal**.

### El Care Continuum — seis categorías, de automático a humano

```
Hands-off / escalable ─────────────────────────────► Hands-on / alto valor
1. External messaging   2. Knowledge base   3. In-app messaging
4. Community forums     5. Training         6. Specialists
```

| Categoría | Mensaje | **Disparador** |
|---|---|---|
| **External messaging** | Mail o SMS transaccional de seguimiento | Inactividad: creó la cuenta y **no completó la configuración en 24 h** |
| **Knowledge base** | Links contextuales a artículos de ayuda | Clic en el ícono de ayuda o error de integración |
| **In-app messaging** | Asistencia emergente en tiempo real | **Quedarse inmóvil en una pantalla de configuración más de 3 minutos** |
| **Community forums** | Respuestas de colega a colega (Slack, Discord, Discourse) | Busca casos de uso avanzados de otros |
| **Training** | Coaching semanal, bootcamps — cierra la **brecha de conocimiento** | Ya alcanzó el First Strike y necesita dominar funciones intermedias |
| **Specialists** | Llamada personalizada para configurar (*white glove*) | **Registros calificados de cuentas corporativas (PQLs)** |

---

## 4. Cómo se combinan — y en qué proporción

Funcionan como **tenaza**: el product bumper sostiene mientras está adentro; el conversational lo rescata
cuando se fue.

```
[Conversational: email a las 24 h] ──► lo trae de vuelta
   ┌──────────────────────────────────────────────┐
   │ Product: welcome message  → sube motivación  │
   │ Product: checklist        → muestra la recta │
   │ Product: tooltip          → guía el clic     │
   └──────────────────────────────────────────────┘
[First Strike alcanzado] ──► [Conversational: email de celebración]
```

### La regla de proporción

> "The unscalable path is how you identify the scalable path." — Bush

| Etapa | Proporción |
|---|---|
| **Lanzamiento de PLG** | Fuertemente inclinada a **conversational hands-on**: contactar directo a los usuarios gratuitos, ofrecer llamadas de configuración, resolver a mano. Así se descubren **los bloqueos reales** |
| **Madurez / escala** | El aprendizaje se transfiere a **product bumpers automatizados**, y la intervención humana queda reservada a cuentas de alto valor |

**No es una proporción fija: es una trayectoria.** Coincide exactamente con la secuencia Turnbull (`06`) y
con la casilla *White Glove* de la matriz DEEP (`12`).

---

## 5. El estándar de los 7 minutos

**Desde qué evento se mide:**

```
Time-to-Value = t(First Strike) − t(Signup Confirmation)

[Signup completado] ──────────────────────► [First Strike]
      t = 0                                     t ≤ 7 min
```

⚠️ **El reloj NO arranca cuando entra a la web: arranca en la confirmación del registro.**

**De dónde sale:** es el umbral de usabilidad que fijan la 2.ª edición de *Product-Led Growth* y el
*Playbook*, basado en la ventana de paciencia del usuario B2B en su primera sesión. Pasado ese punto, la
carga cognitiva se vuelve frustración y abandono.

**Si el usuario promedio necesita más de 7 minutos** → hay Value Gap o exceso de fricción.

### Qué se hace cuando el producto no puede llegar a 7 minutos

Para software con integraciones de servidor, migraciones o revisiones de seguridad:

1. **Sandbox o entorno preconfigurado** — cuenta de prueba con datos ficticios realistas para que vea la
   interfaz y los reportes **sin conectar sus sistemas**.
2. **Onboarding asistido por especialistas** — mover a un modelo sales-assisted donde un técnico se hace
   cargo de la configuración pesada.
3. **Micro-First Strikes** — si el valor completo tarda semanas, definir **un hito menor alcanzable en 3
   minutos** (crear el perfil, invitar a un colega, subir un archivo de prueba) que sostenga la motivación
   mientras se completa el setup.

💡 La tercera es la más transferible: **no bajes la promesa, partí el hito**.

---

## 6. Cómo se construye la línea recta — 5 pasos

> "A straight line is the shortest distance from Point A to Point B." — Bush
> "Straight-Line Onboarding is the minimum number of steps… to achieve their First Strike." — Ramli John
> "50% of required user onboarding steps are rubbish." — Bush

### Paso 1 · Mapear el camino rápido
Registrarse **en el propio producto como si fuera la primera vez**. Sacar capturas y listar **cada clic,
botón, verificación y campo** desde la home hasta el First Strike.
📊 **Un flujo típico sin optimizar tiene entre 30 y 50 pasos.**

### Paso 2 · Preguntas de perfilamiento
Diseñar un paso de perfil de **máximo 1 o 2 preguntas** justo después del registro:
- ¿Para qué objetivo va a usar la herramienta? → personaliza la plantilla inicial.
- ¿Cuál es su rol o el tamaño del equipo? → lo manda al área que le interesa.

**Referencia declarada:** así lo hacen Canva y Monday.com.

### Paso 3 · Triaje de semáforo

| Color | Criterio | Ejemplo | Acción |
|---|---|---|---|
| 🟢 **Verde** | Indispensable: sin esto **es técnicamente imposible** entregar valor | La contraseña, conectar la fuente de datos primaria | **Conservar** |
| 🟡 **Amarillo** | Importante a largo plazo, **no necesario para el primer resultado** | Foto de perfil, firma de correo, invitar a todo el equipo | **Postergar** |
| 🔴 **Rojo** | Fricción pura: innecesario, duplicado o prematuro | **Exigir activación de mail antes de entrar**, pedir la dirección fiscal | **Eliminar** |

### Paso 4 · Eliminar y postergar
Con producto, ingeniería, marketing y ventas en la misma sala:
- **Eliminar los rojos: 30–40% de los pasos.**
- **Postergar los amarillos: ~20%.**

### Paso 5 · Ensamblar
Queda solo la cadena verde.

> "Straight-line onboarding experience makes it 2 to 3X easier for users to experience [value]." — Bush

📊 **De ~50 pasos a una cadena de 5 a 8 acciones**, con **2x a 3x** más probabilidad de que el usuario llegue
al valor central.

---

## 7. El error de usar un solo tipo de bumper

| Solo tienen… | El síntoma | La falla |
|---|---|---|
| **Solo product bumpers** | Sirven **únicamente mientras la app está abierta** | Si el usuario atiende un llamado, apaga la compu o cierra la pestaña antes del First Strike, **los topes quedan inhabilitados**. No hay rescate omnicanal para el 50%+ que se va |
| **Solo conversational bumpers** | El efecto **"padre helicóptero"** | Le recuerdan que vuelva, hace clic, entra… y se encuentra la misma interfaz confusa, sin progreso, sin guía. **La disparidad entre el mensaje de afuera y la frustración de adentro** hace que desactive las notificaciones o marque los mails como spam |

---

## 8. Delimitación con *Product-Led Onboarding* (capa 6)

| *The Product-Led Playbook* (Bush) — **macro** | *Product-Led Onboarding* (Ramli John) — **micro** |
|---|---|
| El onboarding como **componente #5 de 9** dentro del sistema | Ejecución táctica detallada |
| Conecta estrategia (Bullseye), modelo (DEEP) y oferta (5-Star) **con la tasa de activación** | El **marco EUREKA** completo, sus 6 etapas |
| El marco conceptual del Bowling Alley, la línea recta y el canvas de auditoría | **Redacción de copy** para secuencias de mail y modales in-app |
| — | Psicología de la carga cognitiva y **guiones de entrevista JTBD** |

**EUREKA** = *Establish onboarding team · Understand desired outcomes · Refine success criteria · Evaluate
onboarding path · Keep users engaged · Apply changes & repeat* (se desarrolla en `21`–`25`).

---

## Lo que el material NO cubre acá

- **De dónde sale exactamente el número 7** (no 5, no 10): se declara como umbral de la ventana de atención,
  **sin estudio ni muestra citada**.
- Los porcentajes de recorte (**30–40% rojos, 20% amarillos**) se presentan como cifras del método, sin
  explicar de qué base salen.
- **No hay una proporción numérica** product vs. conversational: es una trayectoria por etapa de empresa.
- **No hay criterio de cuántos bumpers son demasiados**, más allá de "no abrumar".
- Del *Bowling Alley Framework Canvas* solo se menciona que existe para auditoría de alto nivel — **no vino
  su estructura**.

## Lo que este archivo aporta al clon

Es el archivo más directamente ejecutable del sistema. **El triaje de semáforo se puede correr esta tarde**
sobre cualquier onboarding, sin herramientas y sin permiso de nadie, y produce un número concreto (de 50
pasos a 8). Aporta además la distinción que evita el error más caro del rubro: **poner topes de un solo lado**
— el que solo tiene tour in-app pierde a todo el que cierra la pestaña, y el que solo manda mails termina
siendo spam. Y aporta la salida honesta para productos complejos: **micro-First Strikes**, que permite
sostener el estándar de los 7 minutos sin mentirle a nadie sobre lo que el producto tarda de verdad.
