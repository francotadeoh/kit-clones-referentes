# 15 · Estándares de servicio y recuperación del cliente

> Capa 3 — Control y auditoría. Fuente: notebook `a8275ed3`. Extraído 2026-07-24.
> Cómo se estandariza **la parte menos mecanizable**: el trato humano.

---

## 1. Los tiempos exigidos

| Métrica | Objetivo | Nota |
|---|---|---|
| Estándar histórico (1948) | **30 segundos** | Meta original del Speedee |
| Toma del pedido | **< 45 segundos** | |
| Experiencia completa en drive-thru | **≤ 300 s (5 min)** | Desde el ingreso del vehículo al carril |
| **OEPE** (fin del pedido → entrega de la bolsa) | **≤ 120 segundos** | Por encima, **el local es penalizado** |
| **R2P** (recibo → presentación) | **≤ 90 segundos** | Superarlo **penaliza** |

**Velocidad real a lo largo del tiempo**
- **1980:** promedio **2 min 03 s**.
- **2000** (con Made For You): sube a **2 min 47 s**.
- **2023** (datos QSR): drive-thru **291.04 s**, tiempo total de espera y servicio **413.06 s**.

*(El sistema reduce la calidad del servicio a calculabilidad: asume que servicio rápido = buen servicio.)*

---

## 2. Quién mide y cómo

**Automático (POS y DTS).** "El promedio de OEPE debe ser registrado desde el POS" durante las horas de
evaluación; el R2P se extrae igual. Los Shift Leaders usan el **DTS (Drive-Thru Timing System)** y los
tiempos del **KVS** para detectar cuellos de botella **en tiempo real**.

**Auditoría corporativa.** PACE, **6-10 visitas anuales**, ejecutadas por **Gerentes de Distrito y asesores
corporativos o de terceros**.

**Compras misteriosas.** El sistema **GROIP** hace **compras misteriosas mensuales**, evaluando drive-thru y
mostrador contra QSC&V.

---

## 3. El protocolo LAST

Ante una falla o queja, **la reacción no se deja al azar**: "ejecución obligatoria del protocolo de
recuperación estructurado en cuatro fases".

| Paso | Qué exige textualmente |
|---|---|
| **L**isten | "Escuchar atentamente el problema del cliente de manera activa **y sin interrumpir** para comprender la causa de su queja" |
| **A**pologize | "Expresar una disculpa sincera en nombre de la corporación por el inconveniente ocasionado, **validando la frustración** del usuario" |
| **S**olve | "Ofrecer una resolución **práctica inmediata** (por ejemplo, reemplazar el sándwich erróneo entregando una porción fresca y caliente al momento)" |
| **T**hank | "Agradecer al cliente por compartir su queja de forma abierta, **ya que proporciona retroalimentación valiosa** para el restaurante" |

**Autorización:** el formulario instruye a los auditores a "observar que **el crew y los gerentes estén
empoderados para resolver los problemas de los clientes en tiempo real**".

> ⚠️ **El notebook NO especifica** un monto máximo autorizado para resolver, ni una lista de palabras
> prohibidas. Solo establece que la resolución debe ser **práctica, inmediata y ejecutada por personal
> empoderado**. No inventar un límite.

---

## 4. El guion de atención

**Saludo.** Obligación de decir *"Welcome to McDonald's. May I take your order?"* u otro saludo prescrito.
En la era digital, la auditoría exige **saludar por su nombre al cliente que usa la app** en el drive-thru.
El manual subraya la actitud física:
> "Sonreí con un saludo y causá una primera impresión positiva… Mostrales que estás **CONTENTO DE VERLOS**.
> Incluí contacto visual con un saludo alegre."

**Toma del pedido — "Ask, Ask, Tell"** (para 100% de precisión):
1. **First Ask:** confirmar verbalmente el pedido completo en la ventanilla de cobro, preguntando si lo que
   se ve en pantalla es correcto.
2. **Second Ask:** confirmar **cualquier producto modificado** ("sin cebolla") antes de empacar.
3. **Tell:** informar clara y afirmativamente el producto principal y los complementos que se entregan.

**Venta sugerida.** La caja la dicta: "los botones se iluminan y sugieren otros elementos del menú que se
pueden agregar. A los trabajadores se les dice que **aumenten el tamaño del pedido** recomendando
promociones especiales, empujando el postre, señalando la **lógica financiera** detrás de comprar una
bebida más grande". También deben saber explicar la app y el programa de lealtad (**USD 1 = 100 puntos**).

**Cierre.** Regla auditable: los clientes deben ser "agradecidos cortésmente" y recibir una **"despedida
genuina/personalizada"**.

---

## 5. Cómo se entrena el servicio

Es la faceta **menos mecanizable** — no hay máquina que la haga. Cinco palancas:

1. **La Biblia y Hamburger University:** desde 1958 el manual documenta "instrucciones precisas sobre… cómo
   los empleados deben saludar a los clientes"; los gerentes se certifican en liderazgo y servicio.
2. **SOC:** el entrenamiento se **valida por observación**, evaluando "eficiencia y servicio al cliente",
   durante la primera semana y hasta llegar a "satisfactorio".
3. **Liberación tecnológica:** como la cocina está guiada por poka-yokes, un ejecutivo lo resume así:
   **"El restaurante puede concentrarse en el servicio al cliente y no en la puerta trasera."**
4. **El Shift Leader:** se lo audita específicamente para que "sea **modelo a seguir** en gestos de
   hospitalidad" y "**entrene (coach)** a los empleados en comportamientos de hospitalidad".
5. **"Stroking":** los manuales promueven "una forma de refuerzo positivo, elogio deliberado y
   reconocimiento… **[que] es mucho menos costoso que aumentar los salarios o pagar horas extras**".

> ⚠️ El punto 5 está en el material como técnica **y** como crítica. Ver `05` y `26`: usar reconocimiento
> **en lugar de** condiciones es el antipatrón, no el modelo a copiar.

---

## 6. Qué se mide de la satisfacción y cómo vuelve al local

**Los 7 atributos.** Encuestas continuas rastrean la percepción de la visita más reciente, calificando
satisfacción general más:
**valor por el dinero · velocidad de servicio · personal amable · sabor de la comida · limpieza · comida
caliente · pedido completado correctamente.**

**Volumen de contacto:** en **2011** el departamento de servicio al cliente recibió **88.163 contactos**, de
los cuales **36.706 fueron quejas formales**.

**El retorno al local — CSAT.** PACE verifica que "el restaurante tenga un sistema CSAT/recuperación
**utilizando la retroalimentación de los clientes para desarrollar un plan de acción del restaurante**".

**Y penaliza no usarla:** si el auditor detecta que "el sistema de recuperación no utiliza los comentarios
de los clientes" o que el gerente "no está usando los comentarios para desarrollar un plan de acción", el
local pierde **3 puntos** en Liderazgo de Turno.

El gerente está obligado a revisar las comunicaciones de transición de turno y las prioridades de quejas,
**asegurando que la queja de un cliente a la mañana dicte el foco de atención del personal a la tarde**.

---

## Lo que este archivo aporta al clon

1. **Se puede estandarizar el trato sin robotizarlo — pero hay que elegir dónde.** Guion de apertura,
   confirmación y cierre: sí. El contenido de la conversación: no.
2. **"Ask, Ask, Tell" es transferible tal cual:** confirmar el pedido, confirmar lo modificado, informar lo
   entregado. Mata la mayoría de los errores de expectativa en cualquier servicio.
3. **LAST es el protocolo de queja listo para usar**, y su paso más olvidado es el cuarto: agradecer.
4. **Empoderar a quien atiende para resolver en el momento** es un requisito auditado, no una gentileza.
5. **Medir la satisfacción sin plan de acción resta puntos.** Si el feedback no cambia el foco del turno
   siguiente, la encuesta es decorativa.
6. **Los 7 atributos son una plantilla de encuesta lista** para adaptar a cualquier servicio.
