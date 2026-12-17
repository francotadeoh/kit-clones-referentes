# 08 · Estaciones, flujo, posicionamiento y tiempos

> Capa 2 — Diseño del sistema. Fuente: notebook `a8275ed3`. Extraído 2026-07-24.
> Cómo se organiza el trabajo para que nadie tenga que coordinar en el momento.
> Base de `disenar-estacion`.

---

## 1. Las estaciones

Cocina dividida en **estaciones de una sola tarea (monotarea)**, bajo principios de línea de ensamblaje.

| Estación | Qué hace |
|---|---|
| **Grill** | Planchas de doble contacto (**clamshell**) controladas por microprocesador. Res 10:1 y 4:1, pollo, desayuno. Gaps y temperaturas exactos para cocinar ambos lados a la vez |
| **Fry Station** | Dividida para **evitar mezcla de sabores**: unidad **Fryvet** exclusiva para papas, **Multivet** para McNuggets y pollo. Tolvas robotizadas **RAM** dispensan porciones congeladas a las cestas |
| **Assembly / Prep Table** | **El corazón de Made For You.** Mesa de doble cara: tostadoras de impacto vertical en un extremo, pistolas dosificadoras en el centro, **gabinetes UHC** en el otro. Acá se construye y envuelve |
| **Beverage & Dessert Cell** | Bebidas frías y calientes (McCafé), batidos, helados. **ABS** (sistema automatizado de bebidas) llena los vasos según el pedido del cajero |
| **Front Counter** | Pedidos en persona o por **kiosco digital**, y entrega |
| **Drive-Thru** | Frecuentemente **dos carriles de pedido que convergen en uno**, con hasta **tres ventanas**: pagar · retirar · **pull-forward** (espera, para no bloquear la fila si un pedido no está listo) |
| **HLZ / OAT** | *Heated Landing Zone* / mesa de ensamblaje de órdenes: donde convergen los productos terminados para empacarse y presentarse |

---

## 2. Los dos recorridos

**El de la persona: casi nulo.** Taylorismo aplicado — en el diseño original sobre la cancha de tenis se
configuró para que **"nadie se moviera más de unos pocos pasos"**. Los operarios permanecen **estacionarios
en sus puestos (One-Piece Flow)**, sin tiempo perdido en caminar ni cruzarse.

**El del producto: lineal y unidireccional.**

1. Cámara frigorífica → congeladores de línea (*reach-in*) junto a las estaciones.
2. Planchas o freidoras.
3. La proteína cocinada se almacena temporalmente en los **gabinetes UHC**.
4. Entra el pedido: se tuesta el pan y viaja por la mesa de preparación recibiendo aderezos, vegetales y por
   último la proteína del UHC.
5. Se envuelve y **se desliza físicamente por la rampa caliente (HLZ)** hacia mostrador o drive-thru.

> **El producto viaja hacia el cliente, no el empleado.**

---

## 3. Posicionamiento del crew según volumen

**Bajo volumen:** un solo operario cubre parrilla y frituras; el frente gestiona pedidos y ensamblaje. Se
agrupan funciones y se cocina en **lotes mínimos**.

**Picos:** el **Shift Leader** desdobla funciones y **prohíbe que el personal abandone su posición**. Se
implementa **"Pick n' Go"** para aumentar la capacidad de ensamblaje, y se introducen roles móviles —
**"floater"** o **"chaser"** — para acelerar líneas y descomprimir cuellos de botella (*danger zones*)
**sin que los operarios clave se muevan**.

El Shift Leader evalúa permanentemente los tiempos del POS y los monitores del drive-thru para reasignar
gente (**People Positioning**) si cambian las condiciones del turno.

---

## 4. Los tiempos objetivo

**Servicio**
| Métrica | Objetivo |
|---|---|
| **OEPE** (fin del pedido → entrega, drive-thru) | **≤ 120 segundos** |
| **R2P** (recibo → presentación) | **≤ 90 segundos** |
| Toma del pedido | **< 45 segundos** |
| Experiencia completa | **≤ 300 segundos (5 min)** |

**Cocción**
| Producto | Tiempo | Parámetro |
|---|---|---|
| Res 10:1 | **38 s** | gap **0.255"** (6.47 mm) |
| Res 4:1 (cuarto de libra) | **95 s** | gap **0.425"** (10.79 mm) |
| Pan | **15 s** | ciclo automático |
| Papas | **3 min 05 s** | agitar a los **30 s**, escurrir **5-10 s** |
| McNuggets | **3 min 30 s** (agitar a 30 s) o **4 min 10 s** (agitar a 20 s) | según proveedor |
| Ensamblaje del sándwich | **< 20 s** | |

**Vida útil e inocuidad**
- UHC a **200°F** (93°C): **20 min** pollo/huevos · **15 min** carne 10:1.
- Papas: descarte a los **7 min** bajo lámpara. Hash browns: **10 min**.
- Temperaturas internas: res congelada **>155°F** · Best Burger **175-190°F** · pollo/plantas **>165°F**.

---

## 5. Preparación previa y manejo de picos

**Prep — nada se improvisa en el pico:**
- Panes: **4 horas** de descongelado, uso obligatorio dentro de **24 horas**.
- Ingredientes frescos de la mesa (lechuga, etc.): usarse **antes de 30 minutos**.
- Queso: atemperado a **60-65°F** para que se derrita al contacto con la carne.
- Todo producto lleva **etiqueta de vida útil secundaria**.

**La cocina no adivina el volumen.** Usa gráficas de producción — **eProduction charts (R2D2)** —
alimentadas por datos del POS, que analizan el tráfico histórico y **predicen cuántos lotes de carne deben
estar listos en el UHC en franjas específicas** (por ejemplo, sabiendo que a las 18:15 sale un partido de
rugby).

---

## 6. Cómo se sincronizan las estaciones sin coordinarse

Se **reemplaza la comunicación verbal por un ecosistema de control tecnológico**.

> "una cocina de McDonald's está llena de timbres y luces intermitentes que dicen a los empleados qué hacer"

**Nadie necesita gritar órdenes:**
- El cajero carga el pedido en el POS → aparece **instantáneamente** en el monitor **KVS** de la mesa de
  preparación.
- Las clamshell **se levantan solas** a los 38 o 95 segundos.
- Las freidoras emiten **alarmas acústicas automáticas** para agitar y retirar canastas.
- Los **UHC tienen temporizador individual por bandeja**: al cumplirse los 15 o 20 minutos, una **alerta
  visual y sonora exige tirar la carne**.
- Dispensadores volumétricos (kétchup exacto con un clic) y la **RAM** que vierte **1.5 libras** de papas —
  se elimina el "a ojo".

---

## 7. Los tres roles de Made For You

Made For You (hacia el año 2000) eliminó el modelo de armar sándwiches en lote y dejarlos secándose en un
tobogán. Introdujo **Just in Time** con tres roles interdependientes:

**Batch Cook** — no hace hamburguesas completas: **mantiene el inventario intermedio de proteínas**. Mira
las pantallas de producción, cocina en parrilla o freidora, y deposita en los cajones deslizantes del UHC.
**No toca el pan ni arma pedidos.**

**Initiator** — arranca la línea. Mira el **KVS y debe responder en menos de 5 segundos**. Toma el pan, lo
mete en la tostadora vertical (15 s) y al salir lo apoya sobre **la envoltura con el código de color
correcto**. Aplica kétchup y mostaza con las pistolas. **No debe adelantar armado más allá de lo que le jala
el ensamblador.**

**Assembler** — **jala** el pan y la envoltura de manos del iniciador. Agrega vegetales y queso atemperado.
Usa **pinzas dedicadas con código de color** (contra contaminación cruzada) para sacar la proteína del cajón
UHC. Corona, envuelve con la técnica **"roll wrap"** (retiene el calor) y lo desliza por el **HLZ**. En
tráfico alto, **avisa al Batch Cook** si algún cajón del UHC está bajo.

---

## Lo que este archivo aporta al clon

1. **El diseño busca cero coordinación en el momento.** Si un proceso necesita que alguien esté
   preguntando "¿ya está?", falta una señal automática. Reemplazá la reunión por el disparador.
2. **One-Piece Flow: se mueve el trabajo, no la persona.** En un negocio de servicios, si tu gente salta
   entre tareas y herramientas todo el día, el flujo está mal diseñado.
3. **"No adelantar más allá de lo que jala el siguiente"** es el principio pull en una frase. Evita el
   inventario de trabajo a medio hacer.
4. **El posicionamiento cambia con el volumen, la estación no.** En picos se agregan roles móviles
   (floater/chaser) para que los puestos clave nunca se muevan.
5. **La demanda se predice con datos históricos, no con intuición** (eProduction). Todo pico recurrente
   debería tener su preparación calculada de antemano.
6. **Cada estación necesita: entrada definida, señal de arranque, tiempo objetivo y descarte.** Esa es la
   plantilla mínima cuando el clon rediseñe un proceso.
