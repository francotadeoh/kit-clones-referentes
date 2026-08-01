# 11 · Poka Yoke, Kanban, Kaizen: el toolkit Lean

> Capa 2 — Diseño del sistema. Fuente: notebook `a8275ed3`. Extraído 2026-07-24.
> **El archivo más accionable del skill.** Base de `a-prueba-de-personas`.

---

## 1. POKA YOKE — el inventario completo de dispositivos

Cada uno con el error que previene y qué reemplazó.

| Dispositivo | Qué error previene | Qué reemplazó |
|---|---|---|
| **Pistolas dosificadoras** — "expulsan porciones volumétricas calibradas de kétchup, mostaza o salsa especial **con un solo clic**" | Salsa de más o de menos: sabor inconsistente y costo de inventario descontrolado | Botellas exprimibles o cucharas, donde la porción dependía de **la presión de la mano** |
| **Máquina RAM** — tolva robótica que vierte **1.5 libras exactas** de papas congeladas por cesta; más el *French fry scoop* de dimensiones exactas | Porción corta (cliente insatisfecho) o larga (papas al piso, margen perdido) | Llenado manual "a ojo" |
| **Espátulas a medida** — coinciden milimétricamente con el diámetro del pan (**3.875"**); herramientas de un solo propósito como la *"yellow hutzler spatula… only used to break egg yolks"* | Romper la carne al voltear, arruinar la yema, usar la misma espátula para distintos alimentos | Espátulas genéricas de cocina |
| **Timers y alarmas** — los UHC emiten **"alerta acústica y visual indicando que el producto debe ser descartado"** al superar el límite (15 min para 10:1). **Temporizadores acústicos automáticos** exigen lavado de manos cada **30 minutos** por **40 segundos** | Servir comida caducada; olvidar lavarse las manos en el caos del pico | **Los marcadores de aluminio en forma de "L" numerados del 1 al 12** que se colocaban a mano en los toboganes para calcular la expiración de memoria |
| **Clamshell y freidoras con límite físico** — gap inalterable de **0.255"** con cocción automática de **38 s** (10:1) y **0.425"** por **95 s** (4:1). Freidoras con **3 min 05 s** y alarma para **"agitar la cesta enérgicamente a los primeros 30 segundos"** | Carne cruda (violación crítica: no llegar a 155°F) o quemada; papas pegadas | El cocinero artesanal que volteaba con intuición y reloj visual |
| **Gabinetes UHC** — **entorno sellado que conserva la humedad natural a 200°F** | El pan convertido en "un ladrillo" seco y el desperdicio de hamburguesas ensambladas sin vender | Los toboganes térmicos donde el sándwich completo se secaba bajo lámparas |
| **Código de color** — pinzas con **"mangos de código de color para prevenir la contaminación cruzada"**: **blanco para res, naranja para pollo**. Envoltura de papel cuyo color **identifica visualmente el tipo de hamburguesa** | Intoxicación por contaminación cruzada; entregar el sándwich equivocado | Confiar en la memoria del empleado sobre qué pinza tocó qué |
| **Equipos que solo operan de una forma** | *"There are many different ways today that employees can abuse our product, mess up the flow"* | **La libertad de acción humana** |

> "We can develop equipment that only works one way… If the equipment only allows one process, there's very
> little to train."

---

## 2. KANBAN — el sistema pull

Control visual de inventario basado en **jalar**, no empujar. Antes se asaban docenas de carnes "por si
acaso" según previsiones ciegas.

**En el producto final (Made For You):** el ensamblaje arranca solo cuando existe un **Kanban electrónico**
— la orden aparece en el **KVS** y esa pantalla es la señal que jala la acción. El **Initiator tiene 5
segundos** para reaccionar; el **Assembler jala** el pan del iniciador y después **jala la carne del UHC**.

> "managed by the pull/Kanban process that goes step by step process continuously and is circulated by the
> supply production"

**En la reposición intermedia (UHC):** la **"tarjeta Kanban" del Batch Cook es el nivel de inventario en los
cajones**. Cuando ve que el Assembler retira carnes y un cajón baja, **esa es la señal visual** para poner
otra tanda exacta en la clamshell. Se asiste con los gráficos predictivos **eProduction (R2D2)** para
ajustar el tamaño de la reposición al tráfico y no cocinar de más.

---

## 3. KAIZEN — mejora continua institucionalizada

> "Kaizen is a daily process that teaches the workers how to perform the overly hard work and eliminate
> waste in the workplace."

**Cómo se captura:** a nivel macro, por las auditorías **PACE** (ex QSC) y **GROIP**, con 6-10 visitas
anuales anunciadas y no anunciadas, midiendo cada desviación **en segundos o en grados Fahrenheit**.

**Cómo se implementa — la rueda de Gerber:**

| Paso | Qué es |
|---|---|
| **Innovación** | Encontrar una mejor forma de hacer las cosas (rediseñar una estación o un flujo) |
| **Cuantificación** | **Medir empíricamente si funciona** (¿baja el OEPE del drive-thru?) |
| **Orquestación** | Si la mejora es real, **se institucionaliza**: se convierte en el nuevo Estándar de Oro y **se actualiza obligatoriamente el manual (SOP) y las SOC** |

**Quién propone la mejora — es multidireccional, no solo de la cúpula:**
- **Proveedores:** se les exige innovación continua vía el **SPI**. *"McDonald's relies on us to constantly
  question how we can do things better for the System."*
- **Franquiciados:** Herb Peterson y el Egg McMuffin, que cambió el horario operativo de toda la red.
- **Empleados y clientes:** **CSAT** para los protocolos de recuperación de quejas, y la **encuesta anual de
  empleados** que alimenta el EVP.

---

## 4. JIT — más allá de la cocina

> "Kanban process is derived from just in time methodological process. It makes the preparation of food not
> much later than a few minutes after taking order."

**En la cocina:** el inventario de producto terminado se redujo a cero; el sándwich fluye como **One Piece
Flow** desde el tostador hasta el empaque, eliminando la caducidad por sobreproducción.

**En la cadena de suministro ("Farm to Fork"):** los locales tienen **almacenamiento limitado**, lo que
obliga a los centros de distribución (Martin Brower) a entregas precisas. Las **vidas útiles secundarias
cortísimas** — panes usables **24 h después de sus 4 h de descongelado**, vegetales frescos **30 minutos**
sobre la mesa — obligan a que todo el ecosistema abastezca con entregas calculadas, apoyado en contratos
Vested que evitan la interrupción **"without supply interruption"**.

---

## 5. El principio: cambiar la herramienta antes que exigir memoria

> "Make the equipment intuitive, make it so that the job is easier to do right than to do wrong. **The
> easier it is for him to use, the easier it is for us not to have to train him.**"
> — Jerry Sus, ingeniero principal de sistemas de equipos de McDonald's, conferencia de la industria, **1999**

> "If the equipment only allows one process, there's very little to train." — John Reckert

**Por qué:** la industria está diseñada alrededor de la **alta rotación** y los salarios bajos, y todos los
ejecutivos coincidieron en que el **"zero training" era el ideal de la industria**.

Pedirle a alguien que recuerde presiones, tiempos, temperaturas microbiológicas, volúmenes de aderezo y
secuencias de armado es **un riesgo sistémico**: la memoria y el criterio introducen variabilidad, y la
variabilidad destruye la Predictibilidad.

Si la herramienta se diseña como un **Poka Yoke cerrado** — una tolva que solo tira 1.5 libras, una freidora
que pita a los 30 segundos —, **el sistema transfiere el "talento" desde el cerebro del empleado hacia la
arquitectura del microprocesador y del metal**. Así, cualquier persona **en su primer día** sostiene el
throughput de una fábrica hiper-racionalizada.

---

## Lo que este archivo aporta al clon

1. **La tabla de poka-yokes es una plantilla, no una anécdota.** Para cada error recurrente en el negocio
   del usuario: *¿qué error es · qué herramienta lo hace imposible · qué reemplaza?* Esa es la salida de
   `a-prueba-de-personas`.
2. **La jerarquía de intervención:** primero cambiá la herramienta, después la señal automática, y solo al
   final escribí un procedimiento que dependa de la memoria.
3. **La rueda Innovación → Cuantificación → Orquestación es el motor de mejora continua**, y su paso más
   olvidado es el tercero: **si la mejora no se escribe en el manual y en el checklist, no existe**.
4. **El código de color es el poka-yoke más barato y más portable** a cualquier negocio: separar por color
   lo que no debe mezclarse.
5. **La señal de reposición es un nivel visible, no un aviso verbal.** El Batch Cook mira el cajón, no
   espera que le pidan.
6. **La mejora viene de las tres patas.** Un sistema que solo mejora desde arriba pierde el Egg McMuffin.
