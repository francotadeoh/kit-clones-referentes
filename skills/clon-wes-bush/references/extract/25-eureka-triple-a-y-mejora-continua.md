# 25 · EUREKA A: el Triple A Process (Analyze · Ask · Act)

> **Capa 6 — Onboarding táctico.** Fuente: *Product-Led Onboarding*, **Ramli John con Wes Bush** — cap. 9,
> *Apply the Changes and Repeat*. Notebook `cffe45c5`. Extraído 2026-07-29.
> Etapa 6 y de cierre del EUREKA (mapa en `21`). Se engancha con el ritmo de reuniones de `19`.

> ⚠️ **Nombre:** el manifest lo llamaba "Analyze · Ask · **Apply**". La fuente usa **Act** para la tercera A
> (y "Apply" para el nombre de la etapa EUREKA completa). El clon usa **Analyze · Ask · Act**.

> "User onboarding is not a linear process. Instead, it's cyclical." — Ramli John
> "Companies that grow the fastest are also the ones that learn the quickest." — Ramli John

---

## 1 · ANALYZE — el diagnóstico cuantitativo

### El orden estricto de inspección

| # | Qué se mira | Qué se busca |
|---|---|---|
| **1** | **Conversión del embudo GTM** — tasa de paso entre visitas → ideal signups → setup → First Strike → PAI/KUI → upgrades | El punto de **mayor caída porcentual** |
| **2** | **Time-to-Value** — de la confirmación del registro al First Strike | Si cumple el estándar de **≤7 minutos** o hay demora por carga cognitiva |
| **3** | **Curvas de retención PAI vs. no-PAI** a **30, 60 y 90 días** | Confirmar que el hito de hábito realmente separa a los que se quedan |

**Herramientas:** analítica por eventos (Mixpanel, Amplitude, Heap, Google Analytics) **+ grabaciones de
sesión** (Hotjar, FullStory).

**Qué se busca exactamente:** la fuga del embudo, y **distinguir entre sus tres causas posibles** — un bug,
una pantalla con sobrecarga cognitiva, o una desconexión entre la promesa del marketing y el valor real
(Value Gap, ver `08`).

💡 El orden importa: **primero dónde**, después **cuánto tarda**, y recién al final **si el hito elegido es
el correcto**. Saltear el tercer paso es lo que hace que se optimice hacia un PAI equivocado.

---

## 2 · ASK — el porqué

### Las tres preguntas estratégicas

| Pregunta | Qué define |
|---|---|
| **¿Dónde queremos ir?** | El objetivo numérico exacto del sprint — el ejemplo del libro: *"subir la tasa de First Strike del 22% al 35% en los primeros 7 días"* |
| **¿Qué palancas podemos mover?** | Qué product bumpers o conversational bumpers se pueden ajustar |
| **¿En qué inputs invertimos?** | La intervención de mayor impacto, según el **Test PCR** (producto / contenido / recurso, ver `18`) |

### A quién, por qué canal y cuándo

| Audiencia | Canal | Momento |
|---|---|---|
| **Nuevos usuarios** | Encuesta in-app o chat | **Primeras 24-48 h** |
| **Shoppers** | Mensaje flotante en la página de precios | **Cuando dudan frente a la matriz** |
| **Clientes activos** | Entrevista JTBD por videollamada | **Tras alcanzar el PAI** |
| **Inactivos** | Mail personalizado de asistencia | **Tras 5 días de inactividad** |
| **Cancelados** | Mail automático post-cancelación | **Inmediatamente** |

### Las preguntas exactas

Las mismas seis de la etapa U (ver `22`):

> "What are the circumstances in users' lives that triggered them to start looking for a solution like yours?"
> "What is their desired outcome?"
> "What does success look like?"
> "What's holding users back from achieving their desired outcome?"
> "What else did they consider or try, and why didn't it work for them?"
> "What was the number one reason why they chose your product or service over others?"
> — Ramli John

### Cómo se procesa lo que vuelve

1. **Consolidar en el User Success Canvas**, agrupando los comentarios recurrentes en **push** (dolor),
   **pull** (expectativa), **anxiety** (miedo) e **inertia** (barrera de hábito).
2. **Triangular con la analítica.** El ejemplo del método: si varios dicen que *"no entendí cómo conectar la
   API"* **y** la analítica confirma **45% de abandono en esa pantalla**, la hipótesis queda validada.

⚠️ **Una sola de las dos fuentes no alcanza.** Los comentarios sin el dato pueden ser ruido; el dato sin los
comentarios te dice dónde pero no por qué.

---

## 3 · ACT — ejecutar, probar, validar

### Priorizar

Con marcos tipo **ICE** (Impact, Confidence, Ease) o la matriz impacto/costo del PCR:

| Prioridad | Casilla | Qué entra |
|---|---|---|
| **#1** | **Pursue** (alto impacto / bajo costo) | Sacar fricción destructiva ya — ej. permitir entrar sin verificar el mail |
| **#2** | **Quick wins** (bajo/bajo) | Ajustes de copy, errores visuales |
| **#3** | **White glove** (alto/alto) | Asistencia manual para probar hipótesis no escalables |
| **—** | **Avoid** (bajo impacto / alto costo) | Descartar |

### Probar

**Split testing:** se divide el tráfico de usuarios nuevos entre el onboarding viejo (control) y el nuevo
(variante).

### Validar

El experimento es exitoso **solo si hay mejora estadísticamente significativa** en al menos uno de:

- tasa de usuarios que alcanzan el **First Strike**
- tasa que completa el **PAI**
- reducción del **Time-to-Value**

| Resultado | Qué se hace |
|---|---|
| **Funciona** | Se consolida como el nuevo estándar (*baseline*) |
| **Falla** | **Se revierte**, se registra el aprendizaje en la base de experimentos y se formula otra hipótesis |

---

## 4 · Cadencia

📊 **Un ciclo = sprint de 30 días** (o ciclos ágiles de 2 a 4 semanas). **Se corre de forma continua: el
onboarding no tiene fecha de finalización.**

### Onboarding secundario, una vez activado

```
                  ┌── GOING DEEPER ──►  uso avanzado del mismo caso
[USUARIO ACTIVADO]┤
                  └── GOING WIDER ───►  casos de uso nuevos / upsell
```

> "Go deeper by educating new customers about advanced configurations." — Ramli John
> "Go wider by introducing solutions to different problems that your customers face." — Ramli John

| | Propósito | Ejemplo del libro |
|---|---|---|
| **Deeper** | Más valor del **mismo** caso de uso | Enseñarle al usuario de **Calendly** a integrar **Stripe** para cobrar las citas |
| **Wider** | Problemas **adyacentes** → módulos nuevos o upgrade | Llevar a quien usa **Intercom** solo para chat de soporte hacia los bots de ventas |

---

## 5 · El error que arruina el ciclo

**La trampa de los grandes lanzamientos.**

```
TRAMPA:      diseñar 6 meses  →  gran lanzamiento  →  sin iteración
TRIPLE A:    sprint de 30 días →  A/B             →  iterar ya
```

> "multiple iterations usually beat a commitment to the first idea and making it work." — Ramli John
> "It's much better to analyze the results, reiterate and implement changes quickly." — Ramli John

**Las tres consecuencias:**

1. **Parálisis por análisis** y sobre-estrategia.
2. **Variables no aisladas.** Al cambiar decenas de pantallas, correos y modales a la vez, **se pierde la
   capacidad de saber qué cambio movió la aguja** — y en qué dirección.
3. **Compromiso a ciegas con la primera idea.** Seis meses de ingeniería antes de probar con usuarios reales
   generan **resistencia a reconocer que la idea estaba mal**, y eso acumula deuda técnica.

💡 La segunda es la más subestimada: **un rediseño grande que mejora los números no te enseña nada**, porque
no sabés cuál de los veinte cambios funcionó.

---

## 6 · Cómo se documenta para que no se pierda

**Por qué importa compartirlo:** genera empatía entre áreas (recuerda que el trabajo diario impacta la vida
de gente real) **y asegura el respaldo presupuestario de la dirección**.

| Método | Qué contiene |
|---|---|
| **Mail "Onboarding Wins"** | Resumen periódico a equipo y ejecutivos: experimentos cerrados, conversión ganada, **testimonios de usuarios rescatados** |
| **Canal dedicado** (`#onboarding-experiments`) | Capturas de los A/B en curso, resultados intermedios, discusión de hipótesis |
| **Slide deck vivo** en carpeta compartida | **La biblioteca histórica**: hipótesis, antes/después, resultado porcentual y conclusión |
| **Lunch-and-learn** | Sesiones informales donde el equipo le cuenta a ingeniería, ventas y soporte qué descubrió del comportamiento del usuario |
| **Reuniones de ritmo** | Los avances entran formalmente en la **MFM y la SAM** (ver `19`) |

⚠️ El **slide deck vivo** es el que evita repetir experimentos ya hechos: sin biblioteca histórica, cada
equipo nuevo vuelve a probar lo mismo.

---

## Lo que el material NO cubre acá

- **Qué es "estadísticamente significativo"**: no da tamaño mínimo de muestra ni criterio de corte para
  declarar ganador un A/B.
- **Qué hacer si no hay volumen** para correr un A/B válido — el caso de casi cualquier negocio chico.
- **Cuántos experimentos por sprint** son razonables.
- **Cada cuánto se repite la etapa U** (re-investigar al usuario) dentro del ciclo continuo.
- El ejemplo de meta ("del 22% al 35%") es **ilustrativo**: no hay benchmark de cuánta mejora esperar por
  sprint.

## Lo que este archivo aporta al clon

Cierra el sistema convirtiéndolo en rutina. Aporta **el orden de lectura de datos** —dónde cae, cuánto
tarda, y si el hito elegido separa de verdad— y **la regla de triangulación**, que evita tanto decidir por
anécdota como decidir por un número sin contexto. Aporta **la tabla de a quién preguntar por qué canal y en
qué momento**, que es lo más operativo del archivo y funciona igual fuera del software. Y aporta el
argumento contra el rediseño grande, con una razón que va más allá del riesgo: **si cambiás veinte cosas
juntas y mejora, no aprendiste nada** — no sabés qué repetir la próxima vez. Para un negocio de
formación o servicios, la distinción **deeper vs. wider** es directamente aplicable a una membresía o a un
programa: profundizar el mismo
caso de uso o abrir uno nuevo son dos movimientos distintos y se le hablan a gente en momentos distintos.
