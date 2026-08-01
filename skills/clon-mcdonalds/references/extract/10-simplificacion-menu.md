# 10 · Simplificación radical del scope

> Capa 2 — Diseño del sistema. Fuente: notebook `a8275ed3`. Extraído 2026-07-24.
> El ciclo completo: recorte → inflación → purga. Base de `simplificar-menu`.

---

## 1. El recorte original (25 → 9)

En **1940**, "McDonald's Bar-B-Q" en San Bernardino: **25 artículos**, volcado a la barbacoa, carhops en
patines y vajilla de metal. **USD 200.000 al año** de facturación — y los hermanos exhaustos por la
complejidad operativa, la rotación y los márgenes finos.

> "We were getting really tired of it all." — Richard McDonald

**El criterio fue contable, no intuitivo:** al revisar los libros descubrieron que **el 87% de los ingresos
venía exclusivamente de hamburguesas, papas fritas y bebidas**. Con esa evidencia, en **1948 cerraron tres
meses**, despidieron al personal y recortaron.

- **Eliminado:** toda la barbacoa · las carhops · platos y cubiertos (para no lavar vajilla).
- **Quedó (9 ítems):** hamburguesas · hamburguesas con queso · **tres sabores de refresco en un único tamaño
  de 12 onzas** · leche · café · papas fritas (originalmente chips) · pastel.

---

## 2. Por qué el menú corto habilita todo lo demás

La simplificación no era el fin: era **el medio para viabilizar el Speedee**.

> "Our whole concept was based on speed, lower prices, and volume." — Richard McDonald

**Velocidad.** Con 9 ítems, la entrega cayó de **20-30 minutos a 30 segundos**. Meta: tomar la orden en
**menos de 45 s** y servir en **menos de 3 minutos**.

**Calidad constante.** Un menú corto permite estandarizar geometría y termodinámica: carne de **1.6 oz**
(<19% grasa), diámetro **3.875"**, pan tostado en **15 s**, carne asada en **150 s**. Sin opciones, la
calidad es inquebrantable — y el cliente no puede alterarla:
> "You got the burger the way they made it, or you didn't get it."

**Menor costo de entrenamiento y menos error.** Al limitar los ítems, el trabajo se divide en **estaciones
de una sola tarea**: uno solo en la parrilla, otro solo en la freidora. Eso **elimina la necesidad de
cocineros expertos costosos** y persigue el "cero entrenamiento".

> "If the equipment only allows one process, there's very little to train."
> — John Reckert, director de operaciones estratégicas

---

## 3. Cómo se evalúa si un producto nuevo entra

Meter un ítem nuevo en una cadena de ensamblaje rígida exige una validación larguísima **para que no
destruya la eficiencia**.

**Caso documentado:** la hamburguesa de cordero en Australia (2012 — *The Serious Lamb Burger* y *The
Serious Lamb Taster*). Antes de llegar al local, **"se desarrollaron después de 18 meses de planificación"**.

Los tres ejes del protocolo:
1. **Investigación del consumidor:** ¿la demografía local demanda ese perfil de sabor?
2. **Viabilidad de la cadena de suministro:** trabajar con proveedores locales para **"asegurar el
   suministro continuo"** a hiper-escala, sin desabastecer.
3. **Pruebas organolépticas:** *"significant testing to develop the right flavour profile"* — que además sea
   **estandarizable y replicable a la velocidad de la línea**.

---

## 4. La inflación del menú y lo que costó

La presión de Burger King ("Hold the pickles… serve it your way") forzó a abandonar la austeridad original.

McDonald's infló su oferta para capturar segmentos nuevos:
> "many menu additions from pizza and veggie burgers to popcorn and pasta (**all flops**)"

Para **2015**, el menú de EE.UU. tenía **casi 200 ítems**.

**Las consecuencias operativas.** Sumado a la personalización de Made For You (2000), la velocidad colapsó.
El estudio del año 2000: **McDonald's 2 min 47 s**, detrás de **Wendy's 2 min 30 s**, y peligrosamente cerca
de **Burger King 2 min 51 s** — se evaporó su ventaja histórica.

---

## 5. Las purgas posteriores

| Año | Movimiento |
|---|---|
| **2015** | Steve Easterbrook asume y **"racionalizó el menú que en Estados Unidos contenía casi 200 artículos"** |
| **2021** | **"cut value meals and cheaper items from its menu"** — eliminó combos económicos y los ítems más baratos, enfocando en artículos de mayor precio, para mejorar márgenes y agilizar el servicio |
| **2020 en adelante** | **"Commit to the Core"** dentro de *Accelerating the Arches*: dejar de inventar productos extraños y concentrarse en **"favoritos familiares como papas fritas, Chicken McNuggets y 17 'activos de marca' clave que representaron cada uno más de mil millones de dólares en ventas"** — Big Mac, McMuffin |

**El patrón es cíclico:** simplificar → crecer → inflar por presión competitiva → perder velocidad → purgar.

---

## 6. Qué se gana diciendo que no

Limitar opciones es un **mecanismo de control ambiental**:

> "Customers are also controlled, albeit subtly, by environmental design elements like lines, limited menus,
> few options… all intended to encourage diners to eat quickly and leave."

Decir que no a la complejidad (barbacoa, platos, pizza, pasta) **elimina fricción operativa**:

> "Every decision removed friction and increased speed. They didn't optimize the restaurant. They reinvented
> it."

Y la simplificación extrema es **la única garantía de la Predictibilidad global** — que el producto sea
idéntico en Tokio, Londres o Chicago.

> "The McDonald brothers didn't win by making better food. They won by making a better system."

---

## Lo que este archivo aporta al clon

1. **La regla del 87% es el instrumento de `simplificar-menu`:** pedir el número real antes de opinar sobre
   la oferta. ¿Qué porcentaje de la facturación viene de qué servicios? Ahí está el recorte.
2. **"Todos fracasos" es el dato honesto:** pizza, hamburguesas vegetarianas, pop, pasta. Ampliar oferta
   para capturar segmentos nuevos **es el movimiento que más veces falló** en este material.
3. **El costo de un ítem nuevo no es su costo: es lo que le hace al sistema.** 18 meses de validación en tres
   ejes — demanda, suministro sostenible y **replicabilidad a la velocidad de la línea**. Si un servicio
   nuevo no se puede entregar al ritmo del resto, no entra.
4. **Los 17 "activos de marca" de mil millones cada uno** son el modelo de `Commit to the Core`: identificar
   lo poco que sostiene todo y volver ahí.
5. **El ciclo se repite.** Un negocio que ya simplificó va a volver a inflarse por presión competitiva; la
   purga es mantenimiento periódico, no un evento único.
