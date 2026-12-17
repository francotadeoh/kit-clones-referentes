# Definición de PQL — cuándo entra un humano, y a quién ni se lo llama

> Plantilla del subcomando `definir-pql`. Doctrina: `references/extract/26` (+ `18` para el KUI,
> `33` para señales fuera del SaaS). La matriz de 4 cuadrantes es de **Derek Skaletsky** (Sherlock);
> la matriz de ACV es de **Christoph Janz**.
> El número que justifica todo esto: **un PQL convierte 30-50%; un MQL, 2-10%.**

**Negocio:** ______ · **Fecha:** ______

---

## Paso 0 · ¿Este negocio necesita PQLs?

Por la matriz de ACV: **< US$2.000-5.000/año** → puro autoservicio, un vendedor destruiría el margen (el
"rescate" acá es automatizado). **US$2.000-100.000** → híbrido: acá SÍ se definen PQLs. **> US$100.000** →
sales-led con el producto como demostración.

Mi ACV típico: ______ → franja: ______

⚠️ Con 1-2 personas y sin vendedores, **no armes scoring complejo**: una lista semanal de 3 señales
mirada a mano alcanza (ver `34`). La matriz de cuadrantes solo tiene sentido si alguien va a actuar
distinto según el cuadrante.

---

## Paso 1 · La fórmula

```
PQL = Perfil ideal  +  Setup completo  +  First Strike  +  Umbral de uso (KUI)
```

| Componente | Mi definición | Dónde se mide |
|---|---|---|
| **Perfil ideal** (quién es, no qué hizo) | | |
| **Setup completo** (terminó la línea recta) | | |
| **First Strike** (experimentó el valor central) | | |
| **KUI** — el umbral de uso que predice conversión (el ejemplo canónico: Slack = 2.000 mensajes del equipo) | | |

Señales complementarias si el volumen lo permite: frecuencia de retorno semanal · profundidad de funciones
· velocidad de adopción tras el registro.

**Fuera del SaaS, la señal se fabrica** (`33`): tarea entregada, asistencia a los vivos, formulario de
diagnóstico completado, resultado subido. Sin confirmación activa no hay PQL — hay corazonada.

---

## Paso 2 · La matriz — quién contacta a quién

Cruzá **uso real × encaje con el perfil ideal**:

| Cuadrante | Definición | Quién actúa | Cuándo | Qué se hace |
|---|---|---|---|---|
| **SQL** | Uso alto + encaje alto | Vendedor-coach | **< 24 h** | Contacto consultivo basado en telemetría: *"tu equipo ya completó X esta semana — ¿vemos cómo consolidar Y?"* |
| **PQL support** | Uso alto + encaje bajo | Nadie de ventas | — | Autoservicio y soporte automatizado. **No se asigna vendedor: infla el CAC** |
| **Heartbreakers** | Encaje alto + uso CERO | Especialista de onboarding | Esta semana | **White-glove: se la configuran.** La cuenta soñada que no arrancó no necesita que la vendan — necesita que se la pongan en marcha |
| **Ignore** | Bajo + bajo | Nadie | — | Se ignora para concentrar energía |

Mis cuentas de esta semana: SQL ______ · Heartbreakers ______

---

## Paso 3 · Los disparadores del contacto humano

**Hand-raisers** (levantan la mano — responder **en minutos**, como experto, no como vendedor):
☐ pidió hablar / cotización para equipo ☐ preguntó por el chat ☐ pidió ayuda con una prueba de concepto

**Campañas proactivas** (las inicia la empresa):

| Momento | Disparador | Acción |
|---|---|---|
| Cuenta ideal recién registrada que requiere configuración pesada | Registro + perfil | Ofrecerse a liderar la puesta en marcha |
| Celebrar la victoria | `First_Strike_Achieved` | Felicitar + demo corta de lo avanzado |
| Movimiento top-down | Varios usuarios del mismo dominio/empresa por separado | Contactar al decisor: **no se vende el producto — se vende el orden sobre algo que ya pasa adentro de su empresa** |

---

## Paso 4 · Lo que el humano NO hace

El vendedor product-led actúa como **coach**: resuelve bloqueos de implementación, re-encuadra el valor
según el interlocutor (al usuario, tiempo ahorrado; al ejecutivo, ROI y seguridad), usa el comportamiento
real para personalizar. **No persigue, no acosa, no hace demos genéricas en frío, no mete formularios ni
llamadas obligatorias al que quiere explorar solo.**

Y la advertencia de caja antes de contratar al primer vendedor: a Slack, sumar ventas enterprise le subió
el gasto comercial **66%**. El híbrido no es gratis — se justifica por el tamaño del contrato, no por
preferencia.

**Control final:** ¿definiste el PQL para llamar más — o para llamar MENOS y mejor? La meta es que el
producto haga el trabajo pesado y el humano entre solo donde mueve la aguja.
