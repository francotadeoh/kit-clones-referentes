# 09 · Made For You: de Batch & Queue a Just-in-Time

> Capa 2 — Diseño del sistema. Fuente: notebook `a8275ed3`. Extraído 2026-07-24.
> **El caso de estudio más honesto del notebook:** un rediseño que resolvió un problema y creó otro.
> Base de `disenar-estacion` y de `diagnostico` (qué pasa cuando optimizás una variable a costa de otra).

---

## 1. El modelo anterior: Batch & Queue

*Make-to-stock*: predecir la demanda y **cocinar por adelantado**.

**Cómo funcionaba.** La parrilla la operaban entre 1 y 5 personas según el volumen. Las parrillas de carne
regular acomodaban **hasta 48 carnes a la vez** (se cocinaba en lotes de 1-2 docenas); las más calientes,
para Cuarto de Libra, **hasta 20**. Una vez cocinada la carne y **ensamblado el sándwich completo con todos
sus condimentos**, los *bin workers* lo envolvían y lo colocaban en bandejas o **toboganes térmicos
(chutes)**. El empleado de mostrador simplemente tomaba la hamburguesa lista: **pedidos en menos de un
minuto**.

> "Extraño los toboganes y ver cómo cargaban tus hamburguesas y se deslizaban hacia abajo; si era especial,
> bajaba por su propio tobogán."

**Los tres problemas.**

**a) Desperdicio masivo.** El sándwich ensamblado podía permanecer en el tobogán **10 a 12.5 minutos**. Se
controlaba con **marcadores de aluminio en forma de "L" numerados del 1 al 12** (como las horas del reloj),
que se invertían para marcar intervalos de ~2 min 30 s. Pasados los 10 minutos, **a la basura**.

Si el local pasaba de lleno a vacío de golpe, "la cantidad de desperdicio de comida era irreal". Un empleado
relata llevarse a casa **"una bolsa de más de 20 hamburguesas con queso"**. Un analista llegó a concluir que
**era más barato fabricar todas las hamburguesas posibles y cerrar la línea temprano que pagar a alguien
para limpiar después del cierre**.

**b) Producto frío y deteriorado.** Las lámparas de calor resecaban la comida: la exposición prolongada
"convierte el pan en un ladrillo".

**c) Imposibilidad de personalizar.** "Recibías la hamburguesa de la forma en que la preparaban, o no la
recibías". Un pedido especial era **una excepción disruptiva**: el cliente se hacía a un lado y esperaba el
siguiente lote. Tan ineficiente que los clientes aprendieron el truco de **pedir una modificación solo para
conseguir una hamburguesa fresca**, y los padres pedían hamburguesas normales para **raspar los condimentos**
e intercambiarlos por panes vacíos.

---

## 2. La presión competitiva

**No vino de adentro.** Burger King se diferenció con flexibilidad y personalización, con su jingle de los 70:

> "Hold the pickles, hold the lettuce / Special orders don't upset us / All we ask is that you let us /
> Serve it your way"

Su sistema ensamblaba en el momento usando un **asador de cadena continua que cocinaba en 80 segundos**.
Y Subway ya se basaba en personalizar frente al cliente en tiempo real. **La personalización se estaba
volviendo la norma.**

---

## 3. Cuándo se implementó y qué costó

Comenzó a fines de los 90; en el **año 2000** McDonald's inició formalmente la transición de sus tiendas de
EE.UU.

> ⚠️ **El notebook no trae el costo financiero exacto ni la duración total de la transición.** No inventar
> esa cifra.

Sí detalla que la implementación exigió: **rediseñar por completo el sistema informático** (agregando el
**Kitchen Video System**), **reemplazar las tostadoras** por modelos de alta eficiencia térmica, e instalar
los costosos **gabinetes UHC**. El propósito declarado: **ahorrar plata a largo plazo minimizando el
desperdicio** — "fue hecho para ahorrarle dinero a McDonald's y hacerlos más rentables".

---

## 4. El JIT aplicado a la cocina

**Lo que sí se prepara por anticipado (make-to-stock parcial):** la carne. Se usa **estadística predictiva**
alimentada por tráfico diario y eventos locales (el fin de un partido de rugby) para pronosticar cuántas
hamburguesas se necesitan en franjas específicas (p. ej. 18:15). La carne se asa en lotes y se guarda en los
**UHC a 200°F en entorno sellado** para retener humedad: hasta **20 minutos** (o 15 según producto) antes de
descartarse.

**Lo que se hace solo con el pedido (make-to-order):** el pan y el ensamblaje. Nada arranca hasta que la
orden entra al **POS** y aparece en el **KVS**. Recién ahí se tuesta el pan y se construye el sándwich con
las modificaciones del cliente, sacando la carne del UHC.

---

## 5. Los roles y sus capacidades

**Batch Cook** — mantiene el inventario intermedio del UHC. Carga las carnes congeladas en **cuatro parrillas
clamshell**: dos de 10:1 (**18 carnes en total, 9 por plancha**) y dos de 4:1 (**12 carnes**). **Producción
máxima simultánea: 30 carnes.** Transfiere a las bandejas del UHC.

**Initiator** — vigila el KVS y arranca la línea. Toma un pan del carrito y lo mete en la tostadora de alta
eficiencia que alcanza **255 grados** y tuesta en **11 a 15 segundos**. Apoya el pan sobre la **envoltura
codificada por color** y aplica condimentos con dispensadores de dosis pre-medida.

**Assembler** — recibe el pan, agrega pepinillos, lechuga y queso, saca la carne caliente del UHC, cierra,
envuelve y coloca en la **heated landing zone**. **En horas pico se suma una "UHC person"** que se dedica
exclusivamente a sacar la carne y envolver, mientras el ensamblador solo pone vegetales.

**Papas (en paralelo):** la máquina **RAM** recibe bolsas de **6 libras** de papas congeladas en la tolva y
dispensa lotes exactos de **1.5 libras** por cesta; se descartan si no se embolsan y venden en **7 minutos**.

---

## 6. Resultados — y el costo que trajo

### Lo que mejoró
- **Desperdicio mucho menor:** al guardar la carne sola en vez del sándwich completo, los tiempos de
  retención se alargaron. Aun tirando carnes vencidas a los 20 minutos, era "mucho más barato que tirar
  hamburguesas completas con todos los aderezos".
- **Calidad y temperatura:** pan fresco, no resecado bajo lámparas.
- **Personalización fluida:** las órdenes especiales entraron al flujo normal sin retrasos excepcionales, y
  se habilitó la expansión del menú.

### Lo que empeoró
**El tiempo de servicio subió.** MFY "se produjo a expensas del tiempo de servicio al cliente". Para el año
2000:

| Cadena | Tiempo promedio de servicio |
|---|---|
| Wendy's | **2 min 30 s** |
| **McDonald's** | **2 min 47 s** |
| Burger King | **2 min 51 s** |

McDonald's quedó **detrás de Wendy's** y perdió gran parte de su ventaja histórica sobre Burger King.

**Y la promesa era parcialmente ilusoria.** Como dijo un empleado:
> "No te dejes engañar… no fue para tener artículos más frescos… fue para evitar que los trabajadores
> tiraran demasiada comida."

Los clientes sabían que la carne seguía pre-cocinada reposando en bandejas y que el sándwich solo se armaba
al final.

---

## 7. Los principios Lean que encarna

| Principio | Cómo se materializa |
|---|---|
| **JIT + reducción de WIP** | Al eliminar los toboganes llenos de hamburguesas terminadas se redujo masivamente el inventario en proceso. Ya no se fabrica "por si acaso": **el inventario intermedio se limita a las proteínas del UHC** |
| **Kanban (sistema pull)** | La producción dejó de ser **empujada** por expectativas para ser **jalada** por demanda real: el ensamblaje no arranca hasta que **la señal visual del KVS** indica que alguien compró |
| **One Piece Flow** | En vez de asar, vestir y envolver 12 hamburguesas a la vez, **cada sándwich fluye individualmente** por la línea con el mínimo inventario entre operaciones |
| **Eliminación de MUDA** | En Lean, **la sobreproducción es "el peor de todos los desperdicios"**. MFY atacó exactamente eso |

---

## Lo que este archivo aporta al clon

1. **Es el mejor ejemplo de trade-off del material, y hay que usarlo así.** Ganaron desperdicio y
   personalización; perdieron velocidad y quedaron terceros. **Todo rediseño mueve la carga a otro lado:
   el clon debe nombrar qué se sacrifica, no vender el cambio como puro upside.**
2. **La distinción make-to-stock / make-to-order es la pregunta clave al rediseñar un servicio:** ¿qué se
   puede tener listo de antemano (y con qué vida útil) y qué solo se puede hacer con el pedido en mano?
3. **Inventario intermedio, no producto terminado.** Guardá el componente genérico (la carne), no el
   entregable armado — así absorbés variabilidad sin tirar trabajo completo.
4. **Pull, no push:** nada arranca sin señal de demanda real. La señal tiene que ser visible y automática.
5. **Sobreproducción = el peor desperdicio.** En un negocio de servicios: propuestas, informes y materiales
   preparados "por si acaso".
6. **La motivación real puede no ser la comunicada.** MFY se vendió como frescura y era reducción de
   pérdida. Cuando el clon proponga un cambio, que el motivo declarado y el real coincidan.
