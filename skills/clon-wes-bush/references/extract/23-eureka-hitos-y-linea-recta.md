# 23 · EUREKA R+E: hitos de éxito y Straight-Line Onboarding

> **Capa 6 — Onboarding táctico.** Fuente: *Product-Led Onboarding*, **Ramli John con Wes Bush** — caps. 6
> y 7. Notebook `cffe45c5`. Extraído 2026-07-29.
> Etapas 3 y 4 del EUREKA (mapa en `21`). Continúa `22`. La línea recta también aparece, en versión macro,
> en `14`.

> "If you do not know where you are going, every road will get you nowhere." — Ramli John

---

# R · REFINE — los hitos de éxito

## Los tres hitos medibles

| Hito | Momento | Acción medible |
|---|---|---|
| **1 · The Signup** | MVP — percepción del valor | Completar el formulario de registro |
| **2 · The First Strike** | MVR — realización del valor | **Experimentar el beneficio por primera vez** |
| **3 · PAI** | MVA — adopción del valor | Alcanzar el umbral de uso habitual |

**Ejemplos de First Strike:** en **Wave** (facturación), emitir la primera factura profesional. En **Zoom**,
alojar la primera videollamada.

## Ajá ≠ activación ≠ hábito

Los equipos los usan como sinónimos y **no lo son**:

| Concepto | Qué tipo de hito es | Cuándo ocurre |
|---|---|---|
| **Momento "ajá"** (MVP) | **Cognitivo** — entiende cómo le resuelve el dolor | Aún **no ejecutó nada** en la app: vio un video, navegó una plantilla |
| **Activación** (MVR / First Strike) | **De ejecución funcional** | Completó el trabajo primario para el que alquiló el software |
| **Hábito** (MVA / PAI) | **De comportamiento repetido** | La frecuencia de uso **superó la inercia del método viejo** |

💡 Esta distinción es la que evita el error más común: **celebrar el "ajá" como si fuera activación.**
Alguien puede entender perfectamente tu producto y no haberlo usado nunca.

## El PAI en profundidad

Es el *"canary in the coal mine"* del crecimiento: **un indicador adelantado de la retención futura**.

### Las cinco características de un buen PAI

1. **Es indicador adelantado de retención** — predice con confianza si seguirá activo a los 6 o 12 meses.
2. **Se enfoca en repetir una acción clave** — no basta hacerla una vez.
3. **Está acotado en el tiempo** — dentro de una ventana lógica (7, 10 o 30 días).
4. **Es simple de entender y comunicar** — toda la empresa puede recordar la cifra.
5. **Ocurre temprano** — **antes de que venza la prueba o llegue la primera factura**.

⚠️ La quinta es la que más se viola: un PAI que se alcanza después del vencimiento del trial **no sirve para
nada**, porque cuando lo detectás el usuario ya se fue.

### Los PAI del libro

| Producto | PAI | Resultado |
|---|---|---|
| **Slack** | **2.000 mensajes** enviados por el equipo | **93% de probabilidad de retención a largo plazo** |
| **Facebook** | **7 amigos en los primeros 10 días** | Consolidación del hábito social |
| **Twitter** | Seguir a **30 usuarios** al crear la cuenta | Feed activo |

### Cómo encontrar el propio — cinco pasos

1. **Medir la línea base:** graficar la curva de retención general de todos los registrados.
2. **Formular hipótesis:** listar acciones repetidas de valor (¿crear 3 proyectos? ¿exportar 5 archivos?
   ¿invitar 2 colegas?).
3. **Extraer telemetría:** filtrar en la herramienta de analítica el comportamiento de retenidos vs.
   abandonados.
4. **Comparar curvas:** contrastar la retención de quienes alcanzaron la hipótesis contra los que no.
   **La métrica cuya curva se aplana sustancialmente más alta es el PAI.**
5. **Comunicarlo:** que sea el objetivo cuantitativo primario del equipo de onboarding.

---

# E · EVALUATE — auditar el camino

## El procedimiento, paso a paso

```
1 · Registrarse desde cero, como visitante 100% nuevo
2 · Mapear clic por clic: cada formulario, campo, botón, modal
3 · Captura de pantalla de cada pantalla
4 · Ensamblar la secuencia en un tablero visual
5 · Evaluar cada paso: necesidad, facilidad, simplicidad
```

**Detalles que cambian el resultado:**

- **Perspectiva de principiante.** El equipo se registra en su propio producto como si fuera la primera vez.
  **La mayoría de los ejecutivos lleva años sin hacer este ejercicio.**
- **El punto de inicio se extiende hacia atrás.** La auditoría **no empieza en el primer campo del
  formulario**: empieza en el primer anuncio, artículo o búsqueda de Google donde se formó la percepción.
- **La regla de conteo:** un formulario con **10 campos equivale a 11 pasos** (10 campos + 1 clic de envío).
  Sin esta regla el mapa subestima la fricción real.
- **Herramientas:** sticky notes de colores en una pared para equipos presenciales; **Miro, Trello o Notion**
  para remotos.

---

# Straight-Line Onboarding

> "Straight-Line Onboarding is the minimum number of steps… to achieve their First Strike." — Ramli John
> "50% of required user onboarding steps are rubbish." — Wes Bush

```
RUTA ACTUAL INFLADA (30 a 50 pasos)
   ├─ 🔴 ROJOS      30-40%  →  ELIMINAR
   └─ 🟡 AMARILLOS  ~20%    →  POSTERGAR tras el First Strike
        ↓
LÍNEA RECTA (5 a 8 pasos verdes)  →  2x a 3x menos Time-to-Value
```

| Color | Criterio | Ejemplos |
|---|---|---|
| 🟢 **Verde** | Sin esto **el software no puede técnicamente** entregar el resultado | Pedir el mail para crear la cuenta; conectar la fuente de datos primaria |
| 🟡 **Amarillo** | Importante a futuro, **no necesario para el primer resultado** | Personalizar la firma, invitar a todo el departamento, integraciones secundarias |
| 🔴 **Rojo** | Redundante, decorativo o burocrático | Pedir teléfono fijo, pedir un apodo, **exigir confirmar el mail antes de entrar** |

---

## Fricción mala vs. fricción intencional

**No toda fricción es mala.** La clave es distinguirlas.

### Fricción destructiva

Se detecta en los puntos de fuga de la analítica. **El ejemplo más infame: la verificación obligatoria de
correo antes de entrar.**

**📊 El caso Snappa — el mejor número del capítulo:**
- Exigía verificar el correo antes de ver la interfaz.
- **El 27% de los registrados nunca activaba el mail** y se iba para siempre.
- Al eliminar la barrera y dar acceso directo: **+20% de MRR en una sola semana.**

### Fricción intencional

Agregar pasos **puede subir la conversión** si aumentan la motivación o dan sentido de propiedad
(*efecto IKEA*).

| Caso | Qué agrega | Por qué funciona |
|---|---|---|
| **Monday.com** | 1-2 preguntas de perfil (¿para tu equipo o uso personal? ¿tu rol?) | Cataloga al usuario directo **a la plantilla relevante**, salteando menús |
| **Wave** | Pide subir el logo de la empresa | Lo usa para **preconfigurar los colores de la factura en tiempo real**. Ver su propia marca aplicada produce deleite y lo entusiasma a terminar |

💡 Wave es el mejor ejemplo del principio: **el mismo campo puede ser fricción o deleite según lo que hagas
con el dato.** Pedir el logo "para el perfil" es rojo; pedirlo y **mostrárselo aplicado al instante** es
verde.

### El Test DAD — para decidir si un paso dudoso se queda

| Letra | La pregunta |
|---|---|
| **D — Direct** | ¿Dirige directamente al siguiente paso hacia el First Strike? |
| **A — Add** | ¿Suma, personalizando la experiencia según sus necesidades reales? |
| **D — Delight** | ¿Lo deleita y lo entusiasma con el potencial del producto? |

**Con que responda sí a UNA de las tres, se conserva.** Si no, es rojo y se elimina.

### Revelación progresiva

Contra la sobrecarga cognitiva: mostrar **solo las funciones indispensables** para el trabajo básico, y
**ocultar menús avanzados, configuraciones y análisis secundarios** hasta que domine la interfaz inicial.

---

## Los cinco patrones de interfaz

| Patrón | Función | Mejor práctica |
|---|---|---|
| **Empty states** | Un panel en blanco genera *"¿y ahora qué hago?"* | CTA obvio, botón de importar o plantilla sugerida |
| **Dummy data** | Datos de muestra que enseñan el funcionamiento | **Que sean activos e instructivos** — **Basecamp** carga un proyecto de prueba con mensajes y tareas ficticias, y el usuario **aprende leyendo los propios mensajes de prueba** |
| **Plantillas** | Matar la parálisis del lienzo en blanco | **Canva** obliga a elegir una plantilla (póster, presentación, tarjeta). **Userlist** entrega mails completos para copiar y pegar |
| **Checklists y barras de progreso** | Dividir lo grande en pasos chicos | **Precargar la primera tarea ya tildada** (✓ cuenta creada) → **efecto de progreso otorgado**, que sube la probabilidad de terminar el resto |
| **Tours y tooltips** | Guiar por lo clave | **Máximo 3 o 4 pasos**, solo sobre los verdes de la línea recta, y **con opción visible de saltear**. No "ahogar al usuario en un océano de pop-ups" |

---

## Los casos con números

| Empresa | Antes | Cambio | Resultado |
|---|---|---|---|
| **Snappa** | Activación de mail obligatoria antes del login | Eliminarla | **+20% de MRR en una semana**; rescató al **27%** que se perdía |
| **UserGuiding** | Abrumaba con información secundaria antes de mostrar el valor | Enfocar el flujo en la extensión de Chrome | *"conversion rates almost double"* — **Osman Koc** |
| **Slack** | Definición vaga de "usuario activado" | PAI en 2.000 mensajes | **93%** de retención en equipos que lo cruzan |
| **HubSpot Sidekick** | Onboarding pasivo en la semana 1 | Soporte enfocado en W1 | **+15% en W1 → +50% en W10** |
| **InnerTrends** | Flujos con fricción | Onboarding completo guiado al valor | **+38% de retorno en W2; ~3x de retención en W12** |

### PartyParrot — el antes/después completo (caso ilustrativo del libro)

| Antes | Después |
|---|---|
| **15 pasos**: confirmar correo, volver a iniciar sesión, cargar dirección física, agregar los mails de los amigos uno por uno | **5 pasos**: nombre → plantilla → hora y fecha → **link listo para compartir por WhatsApp o redes** |

**Resultado: First Strike en menos de 2 minutos.** La carga de mails uno por uno —el paso que parecía
imprescindible— se eliminó por completo reemplazándola con un link compartible.

💡 La lección de PartyParrot: **el paso que parece obligatorio muchas veces se elimina cambiando el
mecanismo, no optimizándolo.**

### La palanca final

> "Segmentation is conversion steroids for user onboarding." — Ramli John

---

## Lo que el material NO cubre acá

- **La regla de segmentación** ("conversion steroids") aparece nombrada como cierre del capítulo 7 pero
  **vino sin desarrollo** en la cosecha: no dice cómo se segmenta ni con qué criterios.
- **Cuántos hitos debería haber en total** — se pregunta explícitamente; el material da los tres del marco
  (signup, First Strike, PAI) pero **no una regla sobre hitos intermedios**.
- **Cómo se valida estadísticamente el PAI**: el método de comparar curvas está, pero **sin criterio de
  significancia** ni tamaño mínimo de cohorte.
- **Los tres criterios del paso 5 de la auditoría** (necesidad, facilidad, simplicidad) se nombran pero **no
  se definen** — en la práctica quedan reemplazados por el semáforo y el test DAD.
- **PartyParrot es un caso ilustrativo, no una empresa real** — sus números no son evidencia de campo.

## Lo que este archivo aporta al clon

Es el archivo más ejecutable de la capa táctica. Aporta **el test DAD**, que resuelve en tres preguntas la
discusión eterna de "¿este campo va o no va?", y **la distinción entre fricción destructiva e intencional**,
que impide el error opuesto de recortar todo: el caso Wave muestra que el mismo campo es basura o deleite
según qué hagas con el dato. Aporta **el número más contundente de todo el corpus para justificar un cambio
chico** —Snappa: sacar la verificación de mail, +20% de MRR en una semana— y **las cinco características del
PAI**, sobre todo la quinta: si tu hito de hábito se alcanza después de que vence la prueba, no te sirve.
Para traducir fuera del software, lo que se lleva es el método completo: recorrer tu propio proceso de
entrada como si fueras nuevo, contar cada paso (formulario de 10 campos = 11 pasos), pintarlos de tres
colores y borrar los rojos.
