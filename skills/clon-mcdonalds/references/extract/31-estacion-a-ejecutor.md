# 31 · De estación a ejecutor: qué se delega a un procedimiento y qué requiere juicio

> Capa 8 — Traducción. Fuente: notebook `a8275ed3`. Extraído 2026-07-24.
> **La base de `agenteizar`.** El notebook nunca habla de IA salvo en el caso final — y esa es su fuerza:
> da el criterio estructural, no la moda.

---

## 1. Las 5 características de una tarea ejecutable sin criterio propio

**El criterio de diseño maestro:** que el trabajo sea **más fácil de hacer bien que de hacer mal**.

| # | Característica | Cómo se ve en McDonald's |
|---|---|---|
| **1** | **Input definido e inconfundible** | El operario **no adivina cuándo empezar**. El **KVS** dispara al Initiator apenas entra la orden; el Batch Cook recibe del sistema **eProduction/R2D2** la cantidad exacta a asar según el volumen del momento |
| **2** | **Procedimiento fijo (control no humano)** | El empleado **no decide cómo**: la clamshell asa por ambos lados con gap fijado de fábrica (**0.255"** / **0.425"**); las salsas salen de **pistolas volumétricas**, no a pulso. *"Si el equipo solo permite un proceso, hay muy poco que entrenar"* |
| **3** | **Output estrictamente verificable** | No se juzga por sabor subjetivo sino por **métrica física auditable**: 100% de las carnes 10:1 a **≥155°F**; Best Burger entre **175 y 190°F**; huevos con **yema gelificada, nunca líquida** |
| **4** | **Tiempo acotado y automatizado** | La intuición se reemplaza por microprocesador: **38 segundos** y **la plancha se abre sola**; pan **15 s**; papas **3 min 05 s** con **alarma obligatoria a los 30 s** |
| **5** | **Error detectable** | El **UHC suena** cuando expiran los 15 minutos y obliga al descarte. Y antes de cocinar, el **Snap Test**: doblar la carne congelada para oír el chasquido y **detectar deshidratación antes de que llegue a la plancha** |

---

## 2. Lo que NUNCA se dejó a un procedimiento

Tres nodos donde la variabilidad es demasiado alta o demasiado estratégica:

**a) Posicionamiento dinámico y liderazgo de turno.** El flujo de clientes es caótico y con picos
repentinos. El Shift Leader tiene la responsabilidad **indelegable** de alterar el plan de posicionamiento
según el volumen: si el KVS muestra una zona de peligro, **usa su criterio** para desplegar un *chaser* y
equilibrar la línea sin abandonar su supervisión. **Una máquina no puede reubicar personas físicamente en
tiempo real.**

**b) Innovación de la cadena de suministro (el "cómo").** McDonald's retiene el **qué** y delega el **cómo**
a proveedores que deben **usar su ingenio humano** para resolver problemas complejos de sostenibilidad y
costo. Eso exige **análisis de largo plazo, inversión en I+D y decisión estratégica: no se guioniza**.

**c) Recuperación emocional del cliente.** Aunque LAST es un acrónimo estructurado, **aplicarlo requiere
inteligencia emocional**: escuchar activamente y disculparse de manera sincera para mitigar la frustración.
**El manejo de la ira humana y la empatía no se mecanizan sin dañar severamente la relación.**

---

## 3. Cómo se verifica una estación sin mirarla todo el tiempo

Cuatro mecanismos, de más frecuente a más espaciado:

1. **Indicadores de flujo en tiempo real.** La gerencia **no observa al cajero**: revisa si el **OEPE** se
   mantiene bajo 120 s, si el **R2P** no pasa de 90 s, y si el KVS delata que el Initiator tardó **más de
   5 segundos**.
2. **Muestreo técnico diario.** **No se verifica cada hamburguesa: se usa estadística.** El gerente inserta
   el pirómetro en **al menos 3 de cada 4 carnes** de un lote de prueba. En el lavado **no se mira el agua**:
   se sumergen **tiras reactivas** para validar los **50 ppm**.
3. **Alarmas automáticas.** El gerente **no vigila el tiempo de guardado**: el UHC y las freidoras **alertan
   a todo el local** cuando un lote superó su límite y debe descartarse.
4. **Auditoría asincrónica.** Compras misteriosas y auditorías PACE (6-10 al año) revisan **los últimos 60
   días de registros** para detectar **fallas sistémicas de largo plazo**, no el día de la visita.

---

## 4. La documentación MÍNIMA de una estación

El ideal es "cero entrenamiento", así que en el puesto se deja lo mínimo indispensable:

- **Instrucciones visuales sobre el equipo.** **No se le entrega el tomo de 4 libras al operario de la
  freidora**: se imprime **sobre la máquina** cómo operarla y cuánto tarda cada tarea, apoyado en
  **fotografías**, escrito **a nivel de quinto grado**, y obligatoriamente **en dos idiomas**.
- **La SOC**, como rúbrica mínima de habilitación: los comportamientos binarios a verificar.
- **Los gráficos de producción**, para que el Batch Cook sepa numéricamente **cuánto producir esta hora**,
  sin conjeturar la demanda.

**Tres piezas: cómo se hace · cómo se certifica que sabe hacerlo · cuánto hay que hacer ahora.**

---

## 5. Cómo se detecta la falla y qué se dispara

| Nivel | Detección | Qué se dispara |
|---|---|---|
| **Flujo / rendimiento** | DTS y KVS registran tiempos fuera de estándar (OEPE >120 s) | **Acción del Shift Leader**: en su travel path detecta la zona de peligro y despliega un *chaser* o activa Pick n' Go **sin abandonar la supervisión** |
| **Crítico de inocuidad** | El evaluador PACE documenta el fallo en el iPad (carne <155°F, agua <110°F, plagas) | **Action Loop automático**: tarea imperativa al gerente, **24 horas exactas**, con **evidencia fotográfica o documental** de la corrección. Si no se cierra, **escala solo a la regional** |

---

## 6. Cuando se automatizó lo que requería juicio: el caso de la IA

**El despliegue.** En **2019** compró **Apprente** (creando McD Tech Labs); en **2021** vendió la división a
**IBM** para escalar la tecnología, y la probó en un piloto de **~100 restaurantes**.

**El choque.** A diferencia de una freidora con temporizador cerrado, **el lenguaje humano es
inherentemente caótico**: ruido de fondo, acentos diversos, modismos locales, y **clientes que cambian de
opinión a mitad de la frase**. Procesar eso exige **juicio e interpretación semántica** que la IA no pudo
estandarizar.

**La falla.** En 2023-2024 los errores **se viralizaron en TikTok**: **tocino agregado encima de un helado**,
docenas de paquetes de manteca sumados por error, tickets con **cientos de McNuggets** en un solo pedido.

**La resolución.** Reconociendo que integrar un sistema lingüístico tan complejo **superaba "la escala de
sus competencias centrales"**, en **junio de 2024** se detuvo el piloto, se retiró la tecnología y se
canceló la alianza con IBM para ese proyecto.

**La conclusión del material:**
> Las tareas **puramente físicas y mecánicas** son fácilmente reducibles a estandarización poka-yoke; la
> **automatización de la interacción lingüística y del criterio cognitivo** todavía resulta **incompatible
> con un sistema que exige cero errores en ambientes de alta presión**.

---

## Lo que este archivo aporta al clon

**El test de agenteización — las 5 preguntas.** Una tarea es candidata a ejecutor automático solo si:

1. **¿El input es inconfundible?** ¿Existe un disparador claro, o alguien tiene que darse cuenta?
2. **¿El procedimiento es fijo?** ¿O cambia según el caso y hay que decidir?
3. **¿El output es verificable objetivamente?** ¿Se puede medir, o se juzga "por criterio"?
4. **¿El tiempo está acotado?** ¿Se sabe cuánto debe tardar y cuándo vence?
5. **¿El error es detectable automáticamente?** ¿Algo avisa, o nos enteramos por el cliente?

**Si alguna da que no, esa es la pieza a construir antes de automatizar** — no el motivo para descartar.

**Lo que NO se agenteiza**, por analogía directa con los tres nodos del sistema:
- **Reasignar personas y prioridades en tiempo real** ante un pico.
- **El "cómo" de quien aporta una capacidad** que vos no tenés: se le exige el resultado, no el método.
- **La contención emocional de un cliente enojado.** El protocolo se puede escribir; la sinceridad no.

**Y la advertencia con nombre y fecha:** la empresa más sistematizada del mundo **retiró su IA de
drive-thru en junio de 2024** porque el input tenía demasiada variabilidad no controlada. **Automatizá donde
el input está acotado; no donde el mundo entra sin filtro.** Y notá que **no abandonaron: retiraron,
aprendieron y volvieron a plantear con otro socio.**
