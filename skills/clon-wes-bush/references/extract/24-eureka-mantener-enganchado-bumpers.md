# 24 · EUREKA K: mantener al usuario enganchado — bumpers, in-app y correo

> **Capa 6 — Onboarding táctico.** Fuente: *Product-Led Onboarding*, **Ramli John con Wes Bush** — cap. 8,
> *Keep New Users Engaged*. Notebook `cffe45c5`. Extraído 2026-07-29.
> Etapa 5 del EUREKA (mapa en `21`). Es la ejecución fina de los bumpers que `14` describe en macro.

> "When users get sidetracked or leave the product, bump them back." — Wes Bush
> "40% to 60% of users will sign up once and never come back." — Ramli John

---

## 1. El modelo de BJ Fogg como herramienta de diagnóstico

```
Comportamiento = Motivación × Habilidad × Prompt        (B = MAP)
```

Los tres tienen que converger **simultáneamente** por encima de la **línea de acción**. Si falta uno, no
pasa nada — por eso el modelo sirve para diagnosticar, no solo para explicar.

### Cómo se identifica cuál falta

| Falla | Síntoma en la telemetría | Causa raíz |
|---|---|---|
| **Habilidad** | Caída masiva en pantallas con formularios o configuración técnica pesada | Sobrecarga cognitiva |
| **Motivación** | **El paso es simple** y aun así no lo hace: no le ve utilidad | Copy centrado en funciones, sin beneficio |
| **Prompt** | Alta intención, pero se distrae y no vuelve | No hay aviso oportuno ni contextual |

💡 **La clave del diagnóstico está en la segunda fila:** si el paso es fácil y igual no lo hacen, **no es un
problema de UX — es de motivación**, y agregar tooltips no lo arregla.

### Qué se hace en cada caso

**Falta habilidad.** *Primero se baja la dificultad, antes de intentar subir la motivación.*
> "If the information exceeds the user's ability to handle it" hay sobrecarga cognitiva. — Ramli John

Línea recta, plantillas, dummy data, guías visuales contextuales.

**Falta motivación.** Subirla es difícil y caro, así que **se amplifica la intrínseca en vez de comprarla**:
- Hablarle a los deseos reales — copy sobre la transformación, no sobre el producto.
- Mostrar progreso evidente (barras, checklists).
- Dar la bienvenida y **celebrar el logro** cuando llega al First Strike.
- Prueba social de clientes parecidos.

**Falta el prompt.** Instalar disparadores **basados en comportamiento**, in-app y externos, **activados
exactamente cuando el usuario se detiene**.

---

## 2. Product bumpers — señal, contenido, ubicación

| Bumper | Qué lo dispara | Qué muestra y dónde |
|---|---|---|
| **Welcome message** | `First_Login_Success` | Modal central: bienvenida, reafirmación de la promesa y qué va a pasar ahora |
| **Product tour** | Selección de caso de uso en el perfilamiento | Secuencia de **3-4 pasos** que aísla la zona relevante de la pantalla |
| **Tooltips** | Foco (hover o clic) en un botón de la línea recta | Globo anclado al campo, explicando el formato del dato |
| **Hotspots** | Igual, pero **pasivo** | Animación pulsante sobre el botón. **Menos invasiva: no se abre sola y se puede ignorar** |
| **Progress bar / checklist** | Carga del panel principal | Widget lateral o superior con tareas y % |
| **Empty state / dummy data** | Navegar a una sección sin registros | CTA grande, botón de importar, o datos de ejemplo |
| **Content templates** | Elegir tipo de proyecto | Archivos prediseñados para editar, no lienzo en blanco |

**Detalles que hacen la diferencia:**

- **Welcome:** *Userlist* muestra **un video corto grabado por sus tres cofundadores** — vínculo humano
  inmediato.
- **Checklist:** cargarla con **la primera tarea ya tildada** (✓ cuenta creada) → **efecto de progreso
  otorgado**, sube fuerte la probabilidad de completar el resto.
- **Dummy data:** sirve *"when it actively instructs instead of merely being seen"*. Datos que enseñan, no
  que decoran.
- **Templates:** Canva obliga a elegir plantilla; Userlist entrega campañas de mail completas para
  personalizar en minutos.
- **Tours:** advertencia explícita — *"product tours can do more damage by disrupting the momentum for
  users"*.

---

## 3. Conversational bumpers

### La regla de oro: por comportamiento, no por calendario

> "trigger emails based on the actions users have or have not taken inside the product." — Ramli John

**El error más destructivo** es la secuencia lineal por tiempo: mail 1 el día 1, mail 2 el día 3, mail 3 el
día 5, **sin mirar qué hizo el usuario adentro**.

### La secuencia modelo — cinco piezas

| # | Pieza | **Disparador** | **Timing** | Objetivo |
|---|---|---|---|---|
| **1** | **Bienvenida** | `User_Signed_Up` | **Inmediato (0-5 min)** | Calidez humana, validar la decisión, reiterar la promesa. **Un solo CTA** al primer paso técnico |
| **2** | **Nudge de desbloqueo** | Registró pero **no ejecutó el paso verde #1** | **+24 h** | Resolver falta de habilidad: guía corta, GIF, plantilla o **video de 60 segundos** de ese paso puntual |
| **3** | **Valor y prueba social** | Inició sesión pero **no llegó al First Strike** | **+3 a 4 días** | Subir motivación: caso real de un cliente parecido, con los mismos dolores |
| **4** | **Celebración** | `First_Strike_Achieved` | **Instantáneo** | Reforzar: felicitar, **mostrarle el resultado obtenido** e invitar al paso siguiente hacia el PAI |
| **5** | **Conversión** | Prueba por vencer, **o 80% de la cuota consumida** | **-3 días del vencimiento** | Urgencia transparente: qué pierde si se corta. Si **no** llegó al First Strike, ofrece **extensión** en vez de cobro |

> "Value-based emails focus on communicating the functional, emotional, or social job." — Ramli John

💡 **Lo más fino de la secuencia es la pieza 5:** el disparador no es solo la fecha, es **el 80% de la cuota
consumida** — y la oferta cambia según si el usuario llegó al valor o no. Al que no llegó **no se le cobra:
se le extiende**.

### Las tres reglas del correo

1. **Un solo CTA primario por mail**, ligado a la etapa donde está el usuario.
2. **Personal e informal.** Nada de copy corporativo rígido; mensajes breves generan respuestas reales.
3. **Optimizado para móvil** — > *"Nowadays, the majority of emails (67%!) are opened on mobile"* — Ramli John

**El remitente importa:** desde la dirección de un fundador o del líder de onboarding, **nunca desde un
`noreply@`**.

### El Care Continuum

```
HANDS-OFF ◄─────────────────────────────────────────────► HANDS-ON
External messaging · Knowledge base · In-app chat · Foros · Training · Especialista VIP
```

---

## 4. El que se enfría y el que nunca activó

### El que se enfría

**Quién es:** creó la cuenta, exploró ~10 minutos y **no volvió a entrar en 5 a 7 días**.

1. **Diagnóstico:** distracción externa, falta de tiempo, o un obstáculo (brecha de producto o de
   conocimiento).
2. **Bumper de reenganche:** un mail que lo lleva **al punto exacto donde se quedó**, con un recurso listo
   para usar. El ejemplo del libro: *"¿No tuviste tiempo de diseñar tu formulario? Usá esta plantilla en
   1 clic."*

### El que nunca activó

**Quién es:** la masa del **40-60%** que se registró y **nunca alcanzó el First Strike**.

**a) Hacer lo que no escala.**
> "Start by rolling out the 'VIP experience'" — dale trato white-glove a un puñado de registros gratuitos. — Ramli John

Alguien del equipo le escribe personalmente y le ofrece **configurarle la cuenta, subirle los datos a mano o
una llamada de 15 minutos**.

**Por qué funciona (y ésta es la parte importante):** intervenir manualmente **le enseña a la empresa dónde
tropiezan los usuarios reales**. Cuando aparece el patrón, se codifica en el software y se automatiza. Es la
misma secuencia Turnbull de `06` y la casilla *White Glove* del DEEP (`12`).

**b) La extensión de prueba.** El error típico es mandar correos agresivos pidiendo la tarjeta. La
alternativa: **ofrecer 7 o 14 días más**. Un alto porcentaje de quienes aceptan la extensión terminan siendo
clientes pagos rentables, porque el tiempo extra les permite encontrar **el momento oportuno** para
implementarlo.

---

## 5. Los cinco errores de las secuencias de bienvenida

| Error | Consecuencia |
|---|---|
| **1 · Secuencias por calendario** | Mandar "cómo usar la función X" el día 3 a alguien que **ya la usó el día 1**. Molesta al activo y confunde al inactivo |
| **2 · Fatiga de tooltips** | 15 pop-ups seguidos al entrar → **ceguera de modales** y cierre de la app. Poner un tour como curita sobre una interfaz confusa no la arregla |
| **3 · Funciones en vez de deseos** | "Nuestra plataforma tiene un motor de analítica con IA" en vez de **"descubrí qué campañas te dan más plata en 2 clics"** |
| **4 · Incentivos externos** | Regalar stickers, insignias o gift cards por completar el perfil **atrae usuarios apáticos**: infla la activación y colapsa en retención |
| **5 · Cero humanidad** | Correos fríos desde `noreply@`. Entrar a un software sin bienvenida es como entrar a un restaurante donde nadie te saluda |

⚠️ **El error 4 es el más contraintuitivo** y el que más se comete con buena fe: premiar el avance con algo
externo produce métricas de activación infladas que **se caen en la retención**, porque motivaste por el
premio y no por el valor.

---

## Lo que el material NO cubre acá

- **Cuántos días exactos** definen a un usuario "enfriado": el rango 5-7 días es descriptivo, no un umbral.
- **Cuántos mails son demasiados** ni con qué frecuencia máxima; solo se dan las cinco piezas del modelo.
- **Qué porcentaje** de los que aceptan una extensión de prueba convierte: se dice "alto", **sin número**.
- **Cómo se decide a quiénes** se les da el tratamiento VIP más allá de "un número selecto".
- **No hay copy de ejemplo** de las piezas (fue deliberado en la consulta: se pidió estructura, no textos).
- La cita del **67% de mails abiertos en móvil** viene **sin fuente ni año**.

## Lo que este archivo aporta al clon

Aporta **la secuencia de cinco piezas con sus disparadores exactos**, que es lo más copiable de todo el
corpus y se traduce fuera del software sin cambiarle nada: bienvenida inmediata, empujón a las 24 h si no
arrancó, prueba social a los 3-4 días si no llegó al valor, celebración instantánea cuando llega, y aviso de
conversión a 3 días del vencimiento **con extensión en vez de cobro para el que no llegó**. Aporta también
**el diagnóstico de Fogg**, que le permite al clon distinguir tres problemas que se ven iguales en el
tablero: si el paso es difícil, si no le interesa, o si simplemente se olvidó. Y aporta dos advertencias que
corrigen prácticas muy instaladas: **los mails por calendario** y **los premios por completar pasos**.
