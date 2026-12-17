# 27 · Retención, curvas de la primera semana y anti-fuga

> **Capa 6 + puente con capa 3.** Fuentes: *Product-Led Onboarding* (Ramli John con Wes Bush) — caps. 2 y 6;
> *The Product-Led Playbook* (True North / Scorecard); *Product-Led Growth* 2.ª ed.
> Notebook `cffe45c5`. Extraído 2026-07-29. Ver `17` (scorecard), `21` (evidencia), `26` (heartbreakers).

> "Retention is the most important thing for growth." — Alex Schultz
> "Retention starts with user onboarding – and the numbers prove it." — Ramli John

---

## 1. Cómo se leen las curvas de retención

**Análisis de cohortes:** se toma el grupo que se registró en una fecha (día 0) y se mide qué porcentaje
vuelve a hacer una acción clave en los días y semanas siguientes.

- **Eje X:** tiempo desde el registro.
- **Eje Y:** % de la cohorte original que sigue activa.

### Sana vs. enferma

```
100% │╲
     │ ╲___________________  CURVA SANA — se aplana y se sostiene
     │  ╲
     │   ╲╲
  0% │     ╲╲╲╲╲╲╲╲╲╲╲╲╲╲╲   CURVA ENFERMA — desangra hacia cero
     └────────────────────────
     0   D1   W1        W12
```

| | Forma | Qué significa |
|---|---|---|
| **Sana** | Caída inicial pronunciada **y después se aplana horizontal** | Un porcentaje definido de la cohorte llegó al **Moment of Value Adoption**: formó hábito |
| **Enferma** | Pendiente continua que tiende a cero | **Balde pinchado.** Incluso los que aguantan semanas terminan yéndose |

⚠️ **Lo que importa no es la caída inicial —esa es normal— sino si la curva se aplana.** Una curva que baja
suave pero nunca se aplana es peor que una que cae fuerte y se estabiliza.

### Qué dice la primera semana

**La primera semana dicta la altura del aplanamiento.** Si la curva cae demasiado bajo entre los días 1 y 7,
**el techo de retención de largo plazo ya quedó fijado** — y con él, la economía de adquisición.

```
+15% de retención en semana 1  →  +50% de usuarios retenidos en semana 10
```

Es un **efecto compuesto**: mejoras chicas en la activación temprana se multiplican después.

---

## 2. Los números de la relación onboarding ↔ retención

| Dato | Fuente declarada |
|---|---|
| **40-60%** de los usuarios nunca vuelve tras la primera sesión — **73% en apps móviles** | Intercom / benchmark SaaS |
| **Subir la retención un 5% eleva las ganancias entre 25% y 95%** | ProfitWell, estudio sobre **500 empresas SaaS** |
| **+15% de retención en semana 1 → +50% de usuarios retenidos en semana 10** | HubSpot Sidekick |
| Facturación proyectada a **52 semanas: US$52.775 sin optimizar vs. US$78.925 optimizado (+50%)** — y a 10 semanas, US$21.275 vs. US$26.425 | HubSpot |
| **CAC −20%** (de US$3,33 a US$2,67) al subir la retención 15%; **CAC −50%** (de US$100 a US$50) al pasar la conversión activa de 1% a 2% | *Product-Led Onboarding* |
| **+38% de retorno en semana 2** y **~3x de retención en semana 12** al completar el onboarding | InnerTrends |
| **2.000 mensajes en Slack → 93%** de retención futura | Slack |

> ✅ **Resuelto con el banco de números (`29`).** El dato venía mal pareado en la cosecha original: se había
> cruzado el optimizado de 10 semanas (US$26.425) con el de 52 (US$78.925). Las cifras correctas son
> **US$52.775 vs. US$78.925 a 52 semanas = +49,5% ≈ +50%**. **La etiqueta "+50%" es correcta.**

💡 **El dato de ProfitWell es el que más sirve para convencer a alguien que no es de producto:** 5 puntos de
retención mueven la ganancia entre 25% y 95%. Ningún canal de adquisición tiene ese apalancamiento.

> "causes of churn that occur more frequently… failure to successfully onboard the customer" — David Skok

---

## 3. Las causas de fuga y cómo se diagnostica cada una

```
PROMESA DEL MARKETING (valor percibido)
        └──► VALUE GAP        prometiste más de lo que entregás
REALIDAD DEL PRODUCTO (valor experimentado)
        ├──► PRODUCT GAP      interfaz confusa, fricción técnica
        ├──► KNOWLEDGE GAP    no sabe qué cargar ni por qué
        └──► SKILL GAP        no tiene la competencia que el producto exige
```

| Brecha | Definición | **Cómo se diagnostica** |
|---|---|---|
| **Value gap** | Lo prometido supera a lo entregado | Comparar conversión visita→registro contra **abandono en los primeros 2 minutos**. Muchos registros + desconexión inmediata = la promesa generó expectativas falsas |
| **Product gap** | UX ineficiente, navegación confusa, bugs | **Grabaciones de sesión**: *rage clicks* y abandono repentino en campos de formulario |
| **Knowledge gap** | No sabe qué información cargar ni por qué configurar algo | **Tickets de soporte repetitivos** + interrupciones en la línea recta |
| **Skill gap** | El software exige una competencia que no tiene | Encuestas cualitativas + **parálisis frente al estado vacío** |

### El círculo de la muerte del mal onboarding

```
Mal onboarding → crecimiento plano → más gasto en marketing
      ↑                                        ↓
  más fuga ← captar usuarios no ideales ← sube el CAC
```

**Cómo se diagnostica:** **el CAC sube sin parar mientras la retención a 30 días está estancada o cayendo.**
Ése es el patrón que confirma que el problema no está en adquisición.

---

## 4. Fuga de usuarios ≠ fuga de ingresos

| | **User / logo churn** | **Revenue churn** |
|---|---|---|
| **Qué mide** | % de cuentas que cancelan | % de MRR que se pierde |
| **Foco** | Adopción de interfaz y usabilidad | Salud financiera y cuentas de alto valor |
| **Qué revela** | Si el producto le gusta al usuario final | El golpe real a la caja |

**Los dos escenarios que muestran por qué hay que mirar las dos:**

| Escenario | Qué pasó | Lectura |
|---|---|---|
| **Alto user churn / bajo revenue churn** | Se van **20 clientes del plan de US$10** = US$200 de MRR | Impacto financiero bajo, **pero el onboarding del nivel principiante está fallando** |
| **Bajo user churn / alto revenue churn** | Se va **una sola cuenta enterprise de US$5.000/mes** | Casi ningún usuario perdido y **un golpe severo a la caja** |

Por eso el **Total Revenue Churn** es una métrica de salud del negocio en el scorecard (ver `17`).

---

## 5. Qué se hace en los primeros días

```
DÍA 0 · registro       →  línea recta, sin fricción
MINUTO 0 a 7           →  FIRST STRIKE
BUMPERS IN-APP         →  bienvenida + checklist con progreso precargado
DÍA 1 · comunicación   →  mails disparados por comportamiento
```

> "showcase your product's value in 7 minutes or less" — Wes Bush

1. **Bajar el Time-to-Value a ≤7 minutos.**
2. **Aplicar la línea recta**: semáforo, eliminar 30-40% de pasos rojos (confirmación de mail antes del
   login, apodos), postergar los amarillos.
3. **Product bumpers**: mensaje de bienvenida; **checklist con la primera tarea ya tildada** (efecto de
   progreso otorgado); estados vacíos con dummy data instructiva.
4. **Conversational bumpers dentro de las primeras 24-48 h**, disparados por comportamiento: si no completó
   el paso verde #1, un mail con un video corto que muestra cómo resolver **ese** paso.

---

## 6. Cómo se detecta al usuario en riesgo antes de que se vaya

**Esperar a que toque "cancelar" es inútil.** Las señales aparecen semanas antes.

### Los tres indicadores premonitorios

1. **Caída en la frecuencia de login** — pasa de entrar 4 veces por semana a **cero en los últimos 7 días**.
2. **Estancamiento antes del PAI** — tuvo su First Strike **pero no aumenta el volumen**: se quedó en 10
   mensajes cuando el umbral es 2.000.
3. **Engagement score bajo** — herramientas tipo Sherlock detectan cuentas **cuyo uso decrece respecto de su
   propia cohorte**.

💡 La segunda señal es la más valiosa y la más ignorada: **alguien que activó y se frenó no aparece como
problema en ningún reporte** — sigue contando como "usuario activo".

### El plan de rescate

| Acción | Cuándo |
|---|---|
| **Bumper de reenganche** con recursos listos para usar (plantillas, machetes) | Al detectar la parálisis |
| **Extensión de prueba** de 7 o 14 días | Si el trial vence y la cuenta no se activó — **buena parte de esas extensiones termina pagando** |
| **VIP white-glove**: llamada de 15 min para configurarles la plataforma | Cuentas de encaje alto y uso bajo (**heartbreakers**, ver `26`) |
| **Auditoría gratuita de procesos** — *el caso Keap.com*: regalar un análisis consultivo, identificar un flujo crítico del cliente **y configurárselo dentro del software** | Cuando la barrera es de implementación |

⚠️ El caso Keap es el más transferible fuera del software: **la barrera no era el precio ni la comprensión,
era que nadie lo había puesto a andar.** Regalar la puesta en marcha resolvió la retención.

---

## 7. Expansión y NRR

```
NRR = (MRR inicial + Expansion − Downgrade − Churn) / MRR inicial × 100
```

**NRR > 100% (net negative churn):** lo que se expande de los clientes actuales **supera** lo que se pierde
por cancelaciones y bajas de plan.

📊 **Benchmark PLG: las mejores (Slack, Zoom, Twilio) operan arriba de 110-120%** — el negocio sigue
creciendo **aunque se congele por completo la adquisición**.

### El onboarding secundario que alimenta la expansión

| | Objetivo | Impacto financiero | Ejemplo |
|---|---|---|---|
| **Going deeper** | Más utilidad del **mismo** trabajo primario | Migración a planes superiores por límites o consumo | Llevar a un usuario de **Calendly** a conectar **Stripe** o el píxel de Facebook |
| **Going wider** | Problemas secundarios **u otros departamentos** | Licencias nuevas (*seats*) o módulos adicionales | Un equipo que usa **Intercom** solo para chat de soporte adopta bots para ventas |

> "Go deeper by educating new customers about advanced configurations." — Ramli John
> "Go wider by introducing solutions to different problems that your customers face." — Ramli John

---

## Lo que el material NO cubre acá

- **Qué nivel de aplanamiento es "sano"** en números: la forma de la curva se describe cualitativamente, sin
  umbral de referencia por tipo de producto.
- **La inconsistencia del dato de HubSpot** (ver §2) queda sin resolver.
- **Cuántos días de inactividad** disparan cada intervención: 7 días aparece como ejemplo, no como regla.
- **Qué porcentaje de las extensiones de prueba convierte** — se dice "gran parte", sin número.
- **No hay benchmark de NRR por segmento** ni de revenue churn aceptable.
- **El caso Keap** viene sin resultado cuantificado.

## Lo que este archivo aporta al clon

Es el archivo que convierte la retención en algo diagnosticable en vez de una queja. Aporta **la lectura de
la curva** —lo que importa no es la caída sino si se aplana— y **las cuatro brechas con su método de
detección**, que le permiten al clon distinguir cuatro problemas que se ven idénticos desde afuera: promesa
inflada, interfaz rota, falta de conocimiento o falta de habilidad. Cada uno se arregla distinto. Aporta
además **la distinción entre fuga de usuarios y de ingresos**, que evita el error de dedicarle el mismo
esfuerzo a perder veinte cuentas chicas que a perder una grande. Y aporta el argumento económico más fuerte
del corpus para priorizar esto sobre adquisición: **5 puntos más de retención mueven la ganancia entre 25% y
95%**. El caso Keap es el modelo a copiar fuera del software: cuando la barrera es la puesta en marcha,
regalar la puesta en marcha es la jugada.
