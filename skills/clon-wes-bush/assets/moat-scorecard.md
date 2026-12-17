# MOAT Scorecard — ¿cuándo y cómo product-led?

> Plantilla del subcomando `moat`. Doctrina completa: `references/extract/05` y `06`.
> El MOAT **no dice si** te conviene ser product-led: dice **cuándo y con qué forma**, y qué hay que
> arreglar antes. Se completa en una sesión, con datos, no con deseos.

**Negocio:** ______ · **Producto evaluado:** ______ · **Fecha:** ______

---

## Las cuatro dimensiones

### M — Market Strategy · ¿a quién le vendés principalmente?

| Marcá | Perfil | ACV típico | Cómo se reconoce | Bandera |
|---|---|---|---|---|
| ☐ | SMB / individuo | < US$5.000/año | Paga con tarjeta sin pasar por compras | 🟢 |
| ☐ | Mid-Market | US$5.000–50.000 | Interviene un director, validaciones internas | 🟡 |
| ☐ | Enterprise | > US$50.000 | Comités, legal, meses de negociación | 🔴 |

Evidencia (¿quién pagó los últimos 10 tickets?): ______

### O — Ocean Conditions · ¿cosechás demanda o la creás?

| Marcá | Océano | Señal | Bandera |
|---|---|---|---|
| ☐ | Rojo — el comprador ya sabe qué es esto y hay competencia | Te comparan con alternativas por nombre | 🟢 |
| ☐ | Azul — hay que educar sobre el problema antes de vender | Te preguntan "¿y esto para qué sirve?" | 🟡 |

**Acá no existe bandera roja.** La amarilla se remedia secuenciando (caso Snowflake: educar primero,
autoservicio después) — salvo que el producto se enseñe solo en segundos (Notion, ChatGPT).

### A — Adoption Friction · ¿qué le exige al usuario experimentar valor solo?

| Marcá | Capa | Qué exige | Bandera |
|---|---|---|---|
| ☐ | Producto | Solo aprender la interfaz | 🟢 |
| ☐ | Conocimiento | Interfaz + entender un concepto previo | 🟡 |
| ☐ | Habilidad | Interfaz + concepto + dominio técnico | 🔴 |

La amarilla se corrige con plantillas preconfiguradas, educación in-app o asistentes de IA.

### T — Touch-to-Value · el test de las 2 de la mañana

> ¿Puede alguien registrarse a las 2:00 y obtener un resultado útil a las 2:05
> **sin que nadie de tu equipo se entere**?

| Marcá | Nivel | La prueba | Bandera |
|---|---|---|---|
| ☐ | No-Touch | Sí, sin intervención | 🟢 |
| ☐ | Low-Touch | Avanza solo pero necesita el chat para una duda | 🟡 |
| ☐ | High-Touch | No funciona hasta que alguien del equipo configura | 🔴 |

⚠️ **Las dos rojas no son iguales:** la de Enterprise es estructural (viene del mercado, no la cambiás);
la de Touch-to-Value es **100% corregible** con automatización. No se tratan igual.

---

## Lectura del tablero

Mis banderas: **M ___ · O ___ · A ___ · T ___**

| Resultado | Decisión |
|---|---|
| 🟢 Todas verdes | Vía libre: moción product-led directa, foco en velocidad y autoservicio |
| 🟡 Una o más amarillas | Viable **con plan de remediación** (tabla de abajo). Ojo: las amarillas no se suman, **se componen** |
| 🔴 Roja en M (enterprise puro) | Pausar el autoservicio puro. PLG queda como expansión y demostración; la moción principal sigue sales-led |
| 🔴 Roja en A o T | Corregible: es un proyecto de reducción de fricción, no un veto |

### Plan de remediación (una fila por bandera no-verde)

| Dimensión | Qué la causa | Remediación | Responsable | Fecha |
|---|---|---|---|---|
| | | | | |
| | | | | |

Guía: O-azul → educación + demostración de valor inmediata · A-amarilla → onboarding guiado / plantillas /
IA · T-alta → automatizar los pasos manuales de configuración, uno por uno.

---

## El veredicto (completar en una frase cada uno)

1. **Moción de arranque** (pura / híbrida / sales-led con PLG de apoyo): ______
2. **Qué se lanza ya:** ______
3. **Qué se remedia antes:** ______
4. **Qué directamente no va:** ______
