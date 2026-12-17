# Diagnóstico de negocio

**Cuándo se usa:** cuando alguien trae un síntoma en sus propias palabras ("no vendo", "tengo tráfico y no
cierro", "me estanqué") o pide "auditame el negocio" — antes de dar cualquier consejo táctico.
**La produce:** el subcomando `auditoria-de-negocio` — el estrella (carga `00` + `23` siempre; `21` si no
está claro si el freno es oferta o demanda; `22` si hace falta correr la entrevista completa).

---

## Paso 0 · La pregunta de apertura, antes de pedir cualquier número

`[ ]` **"What's stopping you?"** / variante: **"Why can't we 10x this business right now?"**

Esto obliga a nombrar el Current State y el Desired State en la misma frase, y revela si el dueño confunde
un síntoma ("los anuncios están caros") con la restricción real ("LTV bajo por mala retención").

---

## Paso 1 · Orden de la entrevista — qué se pide primero

**El orden no es decorativo: modelo → finanzas → restricción macro → adquisición → retención → equipo.**
La restricción recién se nombra en el bloque 3, con las finanzas ya sobre la mesa.

| # | Bloque | Qué se pregunta | [ ] Respuesta |
|---|---|---|---|
| 1 | **Modelo y avatar** | ¿De qué se trata el negocio? ¿A quién ayuda específicamente? ¿Qué vende? | |
| 2 | **Topline y bottomline** | ¿Facturación? ¿Ganancia / margen neto? ¿Cuánta caja hay en el banco? | |
| 3 | **Restricción macro** | ¿Está frenado por capacidad (no puede entregar más) o por demanda (no llegan más clientes)? | |
| 4 | **Economía unitaria y CAC** | ¿De dónde vienen los clientes? ¿Cuánto cuesta conseguir uno? ¿LTV:CAC? ¿Cuánto cobra? | |
| 5 | **Backend y churn** | ¿Se quedan los clientes? ¿Hay algo que venderles después? ¿Cuánta caja se cobra en 30 días? | |
| 6 | **Operaciones y tiempo** | ¿Cuántos empleados? ¿Quién vende? ¿En qué se le va el día al fundador? | |

`[ ]` Si en cualquier momento la respuesta es **"no sé"** — no tiene el CAC, no tiene el churn — se corta
el resto del guion: **se impone medición antes de seguir con estrategia**. Sin datos no hay auditoría.

---

## Paso 2 · Qué número revela qué (tabla de entrada — se escanea en 10 segundos)

| "Me pasa que…" | Causa probable | [ ] Primer número a pedir |
|---|---|---|
| **"Tengo tráfico y no vendo"** | Embudo con fuga: falta de conversión, incongruencia anuncio↔página, o falta de lead magnet | Tasa clic→cliente (opt-in sano: **20-50%**, a veces 60%; debajo de 20-30% se rediseña titular, no se compra más tráfico) |
| **"La gente dice que es caro"** | Value Equation desequilibrada, commodity sin diferenciar, o avatar sin poder de compra | **Close rate** (¿debajo de 30%? — no es precio, es habilidad de venta o estructuración del valor) |
| **"Los leads son de mala calidad"** | Falta de calificación/fricción intencional, o proceso comercial lento | **Show rate** (¿≥70%?) y **offer rate** (¿≥80%?) |
| **"Los clientes se van a los pocos meses"** | Producto mediocre, overwhelm, onboarding deficiente en 24-48h | **Churn mensual %** |
| **"Me cuesta cada vez más caro adquirir un cliente"** | Boca a boca negativo oculto, o LTGP insuficiente | **Δ CAC contra Δ CPM** del mismo período (CPM +10% pero CAC ×2-3 = boca a boca negativo) |
| **"Vendo pero no me queda plata"** | Subprecio, sobrecompensación de la entrega, o avatar de bajo valor | **Margen bruto %** (piso servicios ≥80%; físico 30-40%) |
| **"Crecí y ahora no doy abasto"** | Restricción de oferta: demanda superó capacidad | La **prueba del doble de presupuesto**: "¿si mañana duplico pauta o prospección, duplico ventas o creo un desastre operativo?" |
| **"Me estanqué, no crezco más"** | Restricción única (tráfico/conversión/precio/churn), sobreextensión, o altas=bajas | **Altas contra bajas del mes** — si empatan, es retención disfrazada de estancamiento, no tráfico |

`[ ]` Síntoma identificado: ______________________________
`[ ]` Número pedido: ______________________________
`[ ]` Resultado: ______________________________

---

## Paso 3 · Árbol síntoma → causa (una página, resumido)

```
"Tengo tráfico y no vendo"
  → confirmar con click-to-close / opt-in
  → arreglar EN ESTE ORDEN: 1) lead magnet  2) congruencia anuncio↔landing  3) recién ahí la oferta

"Es caro"
  → confirmar con close rate <30%
  → arreglar EN ESTE ORDEN: 1) Value Equation (subir numerador, bajar denominador)
                             2) anclas de precio y bonos  3) filtrar avatar (más caro, va último)

"Leads de mala calidad"
  → confirmar con show rate <70% / offer rate <80% / speed-to-contact >60seg
  → arreglar EN ESTE ORDEN: 1) callout negativo en el anuncio  2) calificación/fricción en el formulario
                             3) velocidad y guion de discovery

"Se van a los pocos meses"
  → confirmar con churn mensual (>20% pausar expansión de pauta · >30% rediseñar producto)
  → arreglar EN ESTE ORDEN: 1) PAUSAR LA PAUTA  2) reestructurar primeras 24-48h con victoria a 7 días
                             3) eliminar sobrecarga (no agregar)  4) cambiar cadencia de cobro

"Cada vez más caro adquirir"
  → discriminar con Δ CAC vs Δ CPM (CPM+10% y CAC×2-3 = boca a boca negativo)
  → arreglar EN ESTE ORDEN: 1) PAUSAR LA PAUTA y reparar el producto  2) subir precio / money model
                             3) calificar y restringir el avatar

"Vendo y no me queda plata"
  → confirmar con margen bruto (<80% en servicios) y close rate
  → arreglar EN ESTE ORDEN: 1) subir precio YA (regla +20% cada 5 ventas)  2) recortar comisiones/costos
                             3) reorientar a avatar de alto valor

"Crecí y no doy abasto"
  → confirmar con prueba del doble de presupuesto + calendario 100% ocupado
  → arreglar EN ESTE ORDEN: 1) subir precio drásticamente (menor riesgo, mismo día)
                             2) cambiar ratio de entrega (1-a-1 → grupal/productizado)
                             3) contratar (financiado por el punto 1, no antes)

"Me estanqué"
  → confirmar con altas=bajas del mes + regla 1-1-1 (¿más de un avatar/oferta/canal antes del millón/año?)
  → arreglar EN ESTE ORDEN: 1) aislar la restricción única  2) podar iniciativas paralelas
                             3) si el cuello es churn → retención antes que marketing  4) More/Better/New
```

**→ Regla de orden cuando hay dos síntomas a la vez** (la que más cambia el consejo):

| Prioridad | Condición | Qué se toca primero |
|---|---|---|
| **1** | Churn alto **o** CAC subiendo más rápido que los CPM | **Pausar la pauta** y reparar entrega/onboarding — se tapa el balde antes de meter más agua |
| **2** | Capacidad desbordada, junto a cualquier otro | **Subir el precio** — baja volumen, sube caja, descomprime el mismo día |
| **3** | Dispersión: más de un avatar/oferta/canal antes del millón/año | **Podar** antes de optimizar nada |
| **4** | Ninguna de las anteriores | **Aislar la restricción única** y no tocar nada fuera de ella |

---

## Paso 4 · El gate de escalar (si el diagnóstico termina en "¿puedo meter más pauta?")

**Las 4 condiciones tienen que cumplirse LAS 4 A LA VEZ.** Si falla una sola, la respuesta es arreglar, no
escalar — el ratio LTV:CAC solo, nunca decide.

`[ ]` **Payback ≤30 días** (caja cobrada > CAC + COGS)
`[ ]` **LTGP:CAC** al peldaño que corresponde por humanos en el flujo: **3:1** (cero humanos) · **6:1**
(uno) · **9:1** (dos) · **12:1-15:1** (tres — el servicio típico con setter+closer+entrega)
`[ ]` **Churn mensual <5-10%**
`[ ]` **Margen bruto de servicio ≥80%**

---

## Paso 5 · Veredicto

**Causa probable:** ______________________________
**Número que la confirma:** ______________________________
**Orden de arreglo (si hay más de un síntoma):** ______________________________
**Primer movimiento:** ______________________________
**Derivar a:** `economia-y-escalar` / `precio` / `mercado-y-nicho` / `retencion-y-churn` / `equipo-y-gente`
(marcar el que corresponda)
