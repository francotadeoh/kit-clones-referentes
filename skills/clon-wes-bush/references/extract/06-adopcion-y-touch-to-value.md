# 06 · Las Tres Capas de Adopción y el Touch-to-Value

> **Capa 2 — Diagnóstico estratégico.** Fuente: *Product-Led Growth*, Wes Bush, 2.ª ed. (2026), con apoyo de
> *The Product-Led Playbook* (2024). Notebook `cffe45c5`. Extraído 2026-07-29.
> **Profundiza la A y la T del MOAT** (`05`). Ver también `03` (eras/IA) y `14` (Bowling Alley, onboarding).

---

## 0. Qué mide cada una (y por qué no son lo mismo)

| | Pregunta | A quién le mide el esfuerzo |
|---|---|---|
| **Adoption Friction** | ¿Qué tan difícil le resulta al usuario tener éxito solo? | **Al usuario** |
| **Touch-to-Value** | ¿Cuánta intervención interna hace falta para llevarlo hasta el valor? | **A la empresa** |

Un producto puede ser fácil de usar y aun así exigir que un ingeniero configure servidores: baja fricción de
adopción, Touch-to-Value alto. Se diagnostican por separado y se arreglan con palancas distintas.

---

## 1. Las Tres Capas de Adopción

Son **secuenciales y jerárquicas**. La fricción total no es homogénea: se acumula por obstáculos técnicos,
conceptuales y prácticos.

### Capa 1 · Product adoption — la interfaz

**Barrera:** usabilidad y navegación. *¿Dónde hago clic?*

> "Product adoption… Can someone sign up, navigate the core workflow, and complete a meaningful action" — Bush

**Cómo se detecta que el problema está acá:** caídas masivas en los **primeros minutos** del registro. El
usuario quiere resolver el problema pero se pierde entre menús, formularios excesivos o configuración técnica.

**Tácticas que la bajan:**
- **Straight-Line Onboarding** — sacar entre **30% y 40% de los pasos innecesarios** (ver `23`).
- **Product Bumpers** — barras de progreso, checklists, empty states con contexto.

**Productos donde ésta es el cuello:** Zoom, Notion, Slack, Calendly. Una vez que entendés dónde hacer clic,
la adopción es casi inmediata: no hace falta teoría previa.

### Capa 2 · Knowledge adoption — el modelo mental

**Barrera:** conceptos y metodología previa. *¿Qué necesito saber?*

> "Knowledge adoption. Does the user need to understand something new before the product becomes useful" — Bush

**Cómo se detecta:** el usuario **sí** navega bien (crea la cuenta, toca los botones) pero **configura mal** o
no obtiene resultados, porque le falta el concepto. El uso decae **después del primer intento**.

**Tácticas:** educación in-app, **plantillas preconfiguradas** que entregan el marco metodológico ya armado,
webinars de entrenamiento, bases de conocimiento contextuales.

**Productos donde ésta es el cuello:** **Salesforce** (sabés navegarlo, pero es inútil si la empresa no sabe
estructurar un proceso de ventas ni definir etapas de pipeline) y **UserGuiding** (fácil de configurar, pero
necesitás saber diseñar guías in-app que no abrumen a tus propios clientes).

### Capa 3 · Skill adoption — la habilidad

**Barrera:** dominio técnico y destreza real. *¿Cómo cambio mi forma de trabajar?*

> "Skill adoption. Does the user need to develop an actual capability to succeed" — Bush

Exige adquirir destrezas que normalmente **toman meses o años** de práctica.

**Cómo se detecta:** el usuario entiende el producto (capa 1) **y** la teoría (capa 2), pero no logra un
resultado con estándar profesional y abandona por frustración.

**Tácticas:**
- **Agentes de IA** — cambian el rol del usuario de **constructor a editor/curador**: la IA ejecuta lo técnico
  desde una instrucción. Ésta es la palanca nueva de PLG 2.0/3.0 (ver `03`).
- **Soporte consultivo high-touch** — un especialista asume temporalmente el trabajo pesado.

**Productos donde ésta es el cuello:** Photoshop tradicional, plataformas de código/infraestructura sin
asistencia de IA.

### El error de saltear el orden

| Intento | Qué pasa |
|---|---|
| Resolver **conocimiento** sin resolver **producto** | Inundar de tutoriales con la interfaz confusa **suma carga cognitiva**. El usuario se abruma y se va |
| Resolver **habilidad** sin las dos anteriores | Poner IA o funciones avanzadas sobre una navegación incomprensible da resultados mediocres e impredecibles |
| Las tres a la vez en autoservicio puro | **Banderas compuestas**: aprender interfaz + entender teoría + desarrollar habilidad simultáneamente **destruye la conversión** |

**Regla:** se ataca de abajo hacia arriba. Educación sobre interfaz rota es plata tirada.

---

## 2. Touch-to-Value

> "Touch-to-Value measures how much of your organization's involvement is required to get them there" — Bush

### Los tres niveles

| Nivel | Producto | ACV típico | Costo operativo |
|---|---|---|---|
| **No-Touch** | Intuitivo, atómico, valor automático | **< US$5.000/año** | Costo de la prueba ≈ **cero** → escala masiva con equipo mínimo |
| **Low-Touch** | Complejidad intermedia, híbrido | **US$5.000–50.000/año** | Moderado: automatización + intervención humana en momentos de alta intención |
| **High-Touch** | Enterprise, compliance, integraciones pesadas | **> US$50.000/año** | **Alto costo marginal por usuario** |

- **No-Touch:** el usuario se registra, obtiene valor, paga y expande **sin hablar con ningún empleado**.
  Ejemplo emblemático: **Canva** — elegís una plantilla y tenés un diseño profesional en minutos, sin llamadas.
- **Low-Touch:** hace casi todo solo, pero recibe apoyo puntual (chat in-app, soporte, una revisión corta).
- **High-Touch:** un especialista de implementación, ingeniero o CSM **tiene que intervenir** antes de que el
  usuario vea cualquier resultado. Ejemplo: **Paubox** (correo encriptado bajo norma HIPAA).

### Cómo se mide en qué nivel estás hoy

**a) Auditoría de interacciones** — qué porcentaje de los usuarios nuevos necesita al menos **una llamada,
demo o soporte personalizado** para completar la configuración inicial:

| % que requiere intervención | Nivel |
|---|---|
| 0% | No-Touch |
| 1–20%, para dudas puntuales | Low-Touch |
| 100%, obligatorio | High-Touch |

**b) La prueba del registro nocturno** — alguien se registra de madrugada, sin nadie del equipo despierto:
¿recibe valor real antes de irse a dormir? Si la respuesta es no, el proceso depende de humanos.
(Es el mismo criterio que en `05` aparece como "el test de las 2 de la mañana".)

### Las cuatro palancas para bajar de nivel

> "Every investment… in better onboarding… reduces the human involvement needed" para llegar al valor. — Bush

1. **Smarter product defaults** — eliminar pantallas de configuración preseleccionando la opción más común
   para ese perfil de usuario.
2. **Workflows automatizados y agentes de IA** — reemplazar la asistencia técnica de un empleado por guías
   contextuales o asistentes que ejecuten las integraciones.
3. **Educación in-app y documentación de autoservicio** — convertir las preguntas repetidas de las llamadas de
   onboarding en guías interactivas dentro del producto.
4. **Simplificación de la interfaz** — reducir los pasos técnicos para activar la cuenta.

### Cuándo NO conviene bajarlo

Tres escenarios donde sacar la intervención humana es un error estratégico:

1. **Seguridad, cumplimiento normativo o riesgo crítico.** En salud, finanzas o legal, el humano garantiza la
   configuración correcta y evita el abandono por miedo a equivocarse.
   > En salud, "compliance and setup requirements mean each new user needs real human support" antes de ver valor. — Bush

   En Paubox, la llamada guiada con un especialista para configurar el encriptado HIPAA **es la diferencia
   entre que la cuenta funcione o se caiga**.
2. **Fase de investigación.** Al lanzar un producto o una moción nueva, el high-touch es lo que te permite
   descubrir objeciones y fricciones reales **antes** de codificar la automatización.
3. **Cuentas de LTV muy alto.** Donde el contrato justifica la atención personalizada, sacar el contacto
   humano hace sentir desatendido al comprador; ahí el onboarding asistido por ventas acelera la expansión
   interna (ver `26`).

---

## 3. El caso Groove / Alex Turnbull — aprender antes de automatizar

Turnbull (fundador de GrooveHQ y Helply) es **el caso metodológico de la secuencia correcta**. Al lanzar
Helply, durante **el primer año hizo personalmente el onboarding de cada cliente**.

> "In the first year, he personally onboarded every single customer. It was extremely high-touch" — Bush
> "Not because the product couldn't work without him, but because he wanted to learn" — Bush
> "It's not a permanent state. It's a learning strategy that you deliberately work to eliminate" — Bush

No lo hizo porque el software no funcionara solo: lo usó como **herramienta deliberada de investigación**.
Cada configuración uno a uno le mostraba (a) dónde exactamente se confundían con la interfaz, (b) para qué
casos de uso reales la contrataban y (c) qué objeciones y miedos tenían antes de pagar.

**La secuencia:**

```
FASE 1 · HIGH-TOUCH      →   FASE 2 · LOW-TOUCH        →   FASE 3 · NO-TOUCH
Intervención directa         Bumpers conversacionales      El producto activa y
para detectar fricción       e in-app guiado               vende de forma autónoma
(aprender)                   (probar la automatización)    (escalar)
```

**Las tres lecciones:**

1. **High-touch es fase de investigación, no destino.** Verlo como fracaso del autoservicio es el error; es
   el trabajo de campo que hace posible automatizar después.
2. **Diseñar No-Touch desde el día uno, sobre supuestos de oficina y sin hablar con usuarios reales, produce
   un onboarding malo.** El orden es aprender → probar → escalar.
3. **La fricción se saca con evidencia, no con opinión.** Turnbull rediseñó interfaz, defaults y bumpers con
   lo que aprendió en las sesiones uno a uno, y recién ahí retiró la asistencia humana.

> "The only way to bootstrap a SaaS… is by becoming product-led" — Alex Turnbull

---

## Lo que el material NO cubre acá

- **No hay un umbral numérico** que diga a partir de qué % de usuarios asistidos conviene automatizar: la
  guía es cualitativa (auditar, aprender, después codificar).
- **No da tiempos** de cuánto debe durar la fase high-touch. El único dato concreto es el año de Turnbull, que
  es un caso, no un estándar.
- Las tácticas por capa están nombradas pero **no vienen con métrica de éxito propia** — para eso hay que ir a
  `17`/`18` (True North, KUI, métricas).

## Lo que este archivo aporta al clon

Da las **dos preguntas de diagnóstico que separan el problema del usuario del problema de la empresa**, y con
eso evita la receta equivocada: si el cuello es la capa 2, más tutoriales de interfaz no mueven nada; si el
cuello es Touch-to-Value, mejorar la UI tampoco. Aporta además el criterio operativo más citable del sistema
(la prueba del registro nocturno + la auditoría del % de usuarios que necesitan una llamada) y la **secuencia
Turnbull**, que es la respuesta a la objeción más común: "yo no puedo automatizar esto". Sí podés — pero
primero lo hacés a mano para aprender, y después lo sacás.
