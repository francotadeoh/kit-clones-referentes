# 35 · Árbol de diagnóstico integrado: del síntoma a la causa raíz

> **Capa 8 — Aplicación.** Fuentes: las tres. Notebook `cffe45c5`. Extraído 2026-07-29.
> **Éste es el motor de diagnóstico del clon.** Entra por el síntoma en el idioma del usuario y sale por el
> framework correcto. Complementa `30` (anti-patrones) con datos y primer movimiento.

> "optimizing onboarding without a clear offer is futile." — Bush

Los problemas de crecimiento **no son fortuitos**: son consecuencias previsibles de una falla en alguno de
los 9 componentes. **Arreglar en la etapa equivocada no sirve.**

> ⚠️ **Los porcentajes de probabilidad son de esta cosecha, no del material.** Sirven para ordenar por dónde
> mirar primero — **no son estadística del autor**. El clon los usa como orden de sospecha y lo dice así.

---

## 1 · "Entra gente y nadie paga"

| Prob. | Causa | **Qué dato la confirma** |
|---|---|---|
| **70%** | La oferta promete algo que el producto no entrega, o no se entiende | Conversión **visita→registro** contra **registro→pago**: si la primera está bien y la segunda no, es la oferta |
| **20%** | El modelo gratuito regala demasiado y no deja incentivo para pagar | Muchos gratuitos **alcanzan el PAI y aun así 0% de upgrades a 30 días** |
| **10%** | Página de precios confusa o con salto abrupto | Tiempo en la página de precios y abandono en el checkout |

**Frameworks:** 5-Star Offer (`13`) · DEEP (`12`) · Value Ladder (`15`)
**Corrección:** rediseñar la oferta sin jerga, en los 3 pilares (resultado, ventaja, garantía).
**▶ Primer movimiento: correr el test de 5 segundos en la home y en la matriz de precios.**

## 2 · "Se registran y no vuelven"

| Prob. | Causa | **Qué dato** |
|---|---|---|
| **65%** | No llega al First Strike en ≤7 minutos | **Time-to-Value** medido desde el registro |
| **25%** | Fricción destructiva en el registro | % que abandona en el formulario (*el caso Snappa: 27% por la confirmación de mail*) |
| **10%** | No hay bumpers conversacionales de rescate | Apertura y clics de los mails de onboarding **en las primeras 48 h** |

**Frameworks:** Bowling Alley y línea recta (`14`, `23`) · B=MAP (`24`)
**Corrección:** eliminar 30-40% de pasos para asegurar el First Strike en ≤7 min.
**▶ Primer movimiento: capturar cada micro-paso desde la web hasta el valor y pintarlo con el semáforo.**

## 3 · "Necesito una llamada para cerrar cualquier venta"

| Prob. | Causa | **Qué dato** |
|---|---|---|
| **60%** | Touch-to-Value alto y estructural | % de usuarios que activan **sin intervención** de soporte o ventas |
| **30%** | La ruta de autoservicio está bloqueada: todo CTA lleva a "agendar demo" | % del tráfico que busca prueba vs. el que agenda demo |
| **10%** | Los vendedores tratan a los registros como leads fríos | Conversión de llamada fría vs. conversión de PQLs |

**Frameworks:** MOAT / Touch-to-Value (`05`, `06`) · onboarding asistido y matriz de Sherlock (`26`)
**Corrección:** migrar gradualmente a híbrido — que prueben primero, y ventas entra solo en cuentas grandes.
**▶ Primer movimiento: auditar las 4 dimensiones del MOAT para ver si el Cost of Proof permite abrir prueba.**

## 4 · "Pagan y se van a los dos meses"

| Prob. | Causa | **Qué dato** |
|---|---|---|
| **55%** | No formaron hábito: nunca alcanzaron el PAI | % de **clientes pagos** que alcanzan el PAI en los primeros 30 días |
| **30%** | No hay onboarding secundario (ni deeper ni wider) | Uso de funciones intermedias y avanzadas |
| **15%** | El círculo de la muerte: se tapa el churn acelerando la captación | **Evolución del CAC contra el crecimiento neto de MRR** |

**Frameworks:** EUREKA etapas Refine y Keep (`23`, `24`) · User Endgame (`11`)
**Corrección:** definir el umbral del PAI y desplegar rescate para cuentas en riesgo.
**▶ Primer movimiento: graficar la curva de retención a 12 semanas y ver dónde se aplana.**

## 5 · "El mercado nos ve iguales a todos"

| Prob. | Causa | **Qué dato** |
|---|---|---|
| **60%** | La trampa de la generalización: le hablás a varios perfiles a la vez | Conversión **por segmento** + análisis de por qué se pierden las ventas |
| **25%** | Estás en nivel 1 (commodity) del Market Ascent | Tu nivel en la escala (`31`) |
| **15%** | Mensaje lleno de clichés, sin postura | Interacción con publicaciones de prueba del *spiky point of view* |

**Frameworks:** Bullseye (`10`) · Market Ascent (`31`)
**Corrección:** enfocar el 100% en un solo perfil ideal y una cabeza de playa.
**▶ Primer movimiento: llenar el OPE Canvas definiendo a quién vas a servir mejor que nadie.**

## 6 · "El equipo no adopta el modelo"

| Prob. | Causa | **Qué dato** |
|---|---|---|
| **50%** | Se trata como "cosa del área de producto" y no como estrategia de empresa | Participación real de otras áreas en las iniciativas |
| **30%** | Se saltearon niveles del Preflight | **El puntaje de las 5 Cs, del 1 al 10 en cada una** |
| **20%** | Métricas sin dueño único ni ritmo de reuniones | Estado de actualización semanal del scorecard |

**Frameworks:** las 5 Cs (`08`) · Predictable Growth Process (`19`)
**Corrección:** instalar el ritmo SAM/MFM/WAM y **un dueño por métrica que sea "CEO de la semana"** del suyo.
**▶ Primer movimiento: correr la evaluación de las 5 Cs con todo el equipo directivo.**

## 7 · "El plan gratuito cuesta demasiado"

| Prob. | Causa | **Qué dato** |
|---|---|---|
| **55%** | Cost of Proof alto: infraestructura o soporte pesados | **Costo de servidor y soporte por usuario gratuito activo** contra el ingreso que genera |
| **30%** | Se regalan soluciones del cuadrante *Avoid* (alto costo, bajo impacto) | La matriz impacto/costo del PCR |
| **15%** | Modelo equivocado: freemium abierto sin respaldo de capital | Conversión free→paid y margen bruto por cohorte |

**Frameworks:** Cost of Proof (`07`) · DEEP y PCR (`12`, `18`)
**Corrección:** re-empaquetar priorizando alto impacto/bajo costo y descartando el resto.
**▶ Primer movimiento: correr el test PCR sobre cada obstáculo y mover lo caro detrás del paywall.**

## 8 · "Crece el uso y no crece la facturación"

| Prob. | Causa | **Qué dato** |
|---|---|---|
| **60%** | La métrica de valor no escala con el éxito del cliente | **ARPU y NRR** |
| **25%** | Cobro por asiento en un producto colaborativo | Promedio de usuarios invitados por cuenta |
| **15%** | Límites demasiado generosos en la matriz | **% de clientes que llegan al 80-100% de su cuota** |

**Frameworks:** Value Ladder (`15`) · engagement score (`26`)
**Corrección:** reemplazar el cobro por asiento por una métrica alineada al éxito (mensajes, transacciones,
almacenamiento).
**▶ Primer movimiento: pasar las métricas candidatas por el scratchpad de tres preguntas.**

## 9 · "El onboarding es largo y la gente lo abandona"

| Prob. | Causa | **Qué dato** |
|---|---|---|
| **55%** | Fatiga de tooltips: paseos que muestran funciones sin llevar a un resultado | **Tasa de "saltear tour"** y abandono in-app |
| **30%** | Acumulación de pasos rojos y amarillos | Embudo paso a paso desde la web hasta el panel |
| **15%** | Estados vacíos sin datos instructivos | Clics en la primera sesión tras entrar al panel |

**Frameworks:** línea recta y patrones de interfaz (`23`, `24`)
**Corrección:** sacar los tours genéricos e instalar bumpers con progreso precargado.
**▶ Primer movimiento: auditar el flujo y postergar el 20% amarillo para después del First Strike.**

## 10 · "No sé qué arreglar primero"

| Prob. | Causa | **Qué dato** |
|---|---|---|
| **50%** | Se siguen decenas de métricas de vanidad | **Cuántos indicadores se rastrean por semana** |
| **35%** | Se ejecutan los componentes en el orden equivocado (onboarding antes que oferta) | Conversión visita→registro **comparada con** la tasa de activación |
| **15%** | No hay North Star Metric unificada | Si el equipo puede nombrarla sin dudar |

**Frameworks:** True North y Scorecard (`17`)
**Corrección:** una sola NSM y un tablero semanal acotado.
**▶ Primer movimiento: auditar los 9 componentes en orden estricto — estrategia → usuario → modelo → oferta
→ onboarding → precios → datos → proceso → equipo.**

---

## Cómo lo usa el clon

1. **Entrar por el síntoma tal como lo dice la persona**, no por el framework.
2. **Nombrar las causas en orden de sospecha**, aclarando que es orden de probabilidad y no certeza.
3. **Pedir el dato que discrimina** entre ellas — es la parte que separa el diagnóstico de la opinión.
4. **Dar el primer movimiento**, que en los diez casos es **una acción concreta y barata**, no un proyecto.

💡 **El patrón que cruza los diez síntomas:** el dato que confirma la causa casi siempre es **una comparación
entre dos números**, no un número solo. Visita→registro *contra* registro→pago. CAC *contra* crecimiento de
MRR. Conversión de llamada fría *contra* conversión de PQL. **Un número aislado no diagnostica nada.**

⚠️ **Y el síntoma 10 es el meta-síntoma:** cuando alguien no sabe por dónde empezar, la respuesta no es
elegir uno de los otros nueve al azar — es **auditar el orden de los componentes**, porque probablemente esté
optimizando la etapa equivocada.

---

## Lo que el material NO cubre acá

- **Los porcentajes de probabilidad son de la cosecha**, no del autor. No citarlos como estadística.
- **No hay umbrales para los datos de confirmación**: dice qué mirar, no a partir de qué valor se confirma
  la causa.
- **No cubre síntomas combinados** ni qué hacer cuando dos causas conviven.
- **La tabla resumen final del raw quedó truncada** (arranca con los encabezados y se corta).
- **No hay síntoma para el problema de caja** ni para el equipo saturado — están cubiertos en `18` y `34`
  pero no entraron al árbol.

## Lo que este archivo aporta al clon

Es el que convierte el corpus en una herramienta de consulta. Los diez síntomas están escritos **en el idioma
en que la gente realmente los cuenta** —"entra gente y nadie paga", "pagan y se van a los dos meses", "no sé
qué arreglar primero"— y cada uno tiene su cadena completa: causas ordenadas, **el dato que discrimina**, el
framework y **un primer movimiento barato**. Eso es lo que le permite al clon dar una respuesta accionable en
el primer intercambio en vez de pedir cincuenta datos antes de opinar. La regla más útil que se desprende:
**el diagnóstico siempre compara dos números**; si alguien te trae un solo número, todavía no sabés nada.
