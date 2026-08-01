# 34 · Equipo mínimo: qué aplica de verdad con una o pocas personas

> **Capa 8 — Aplicación.** Fuentes: las tres. Notebook `cffe45c5`. Extraído 2026-07-29.
> **El subtítulo del *Playbook* es literal:** *"How to Unlock Self-Serve Revenue and Dominate Your Market
> (With a Tiny Team)"*. Ver `20` (componente Equipo) y `33` (traducción fuera del SaaS).

> ✅ **Confirmación cruzada:** este raw atribuye correctamente el 3T a **Mike Michalowicz (*Clockwork*)** —
> segunda fuente que lo confirma, contra el glosario (`31`) que se lo adjudicaba a Bush. Queda cerrado.

---

## 1. La filosofía

> "In a product-led business, your product is the machine, not your team." — Bush
> "Your product should be your best employee, salesperson, and customer service rep." — Bush
> "You can afford to hire as a last resort." — Bush

En sales-led, escalar exige duplicar linealmente la fuerza de ventas y soporte. Acá **el crecimiento se
desacopla del headcount**.

**La aritmética que ordena todo (RPE):**

| Nivel | Rango | Nombre |
|---|---|---|
| 1 | US$0 – 100k | *Treading Water* — sin apalancamiento |
| 2 | US$100 – 300k | *Streamlined Company* |
| 3 | US$300 – 700k | *Prolific Performers* |
| 4 | US$1 – 2M+ | *Ace Team* — el 4% mundial |

> "A high RPE is a hallmark of great product-led companies." — Bush

**Por debajo de la línea de apalancamiento, las personas —y no el producto— están haciendo el trabajo de
venta y soporte.**

💡 Para un negocio de una sola persona esto es liberador: **US$300.000 de facturación con vos solo ya te pone
en el nivel 3.** No hace falta escala, hace falta que el producto trabaje.

---

## 2. Qué sigue siendo 100% válido con una sola persona

**Todo lo conceptual y de arquitectura — porque se decide en papel o con herramientas no-code, sin
ingeniería.**

| Pieza | Por qué sigue valiendo |
|---|---|
| **Strategy** (Bullseye) | Define el nicho exacto y evita dispersar los pocos recursos que hay |
| **User** (Endgame) | Clarifica la transformación **sin gastar en desarrollo** |
| **Model** (DEEP) | Decide qué se regala y qué se cobra **antes de construir nada** |
| **Offer** (5 estrellas) | Estructura el copy de la web |
| **Onboarding** (línea recta) | Diseña la ruta más corta para que se active solo |
| **Pricing** (Value Ladder) | Define la matriz y la métrica de valor |

**El argumento de fondo:** si el fundador no diseña la línea recta ni una oferta clara, **termina atrapado en
llamadas de venta y soporte manual** — se convierte él mismo en el cuello de botella y destruye su RPE.

---

## 3. Qué NO aplica a esta escala — sin suavizar

| Pieza | Por qué no |
|---|---|
| **Tests A/B y el Triple A a escala** | Exigen volumen para significancia. **Con pocos registros semanales, un A/B da ruido aleatorio** |
| **Scoring de PQL complejo** (Sherlock, Mixpanel estructurado) | Requiere telemetría avanzada que una sola persona **no puede mantener sin perder tiempo de negocio** |
| **Auditoría completa de equipo y SAMs** | No se puede auditar motivación, habilidad y capacidad de 10 roles **cuando los ejecuta la misma persona** |
| **Freemium con Cost of Proof alto** | Sin respaldo financiero, el costo por usuario **destruye la caja** |
| **Matriz de calificación de ventas** (cuadrantes SQL/heartbreakers) | **No tiene sentido si no hay vendedores** a quienes asignar |

⚠️ Éste es el archivo más honesto del corpus: **dice explícitamente qué partes del sistema no son para vos.**
El clon debe usarlo para no recetar aparato que no se puede sostener.

---

## 4. La versión mínima, sin equipo de ingeniería

| Pieza | Implementación no-code |
|---|---|
| **Strategy** | El **OPE Canvas completado a mano**, con un solo perfil ideal hiperespecífico (el ejemplo: Paubox — *"profesionales de salud mental de una sola sede en EE.UU."*) |
| **User** | **Entrevistas JTBD directas** + el User Success Canvas en Notion |
| **Model** | **Trial basado en uso** o funciones avanzadas detrás del cobro — **no un freemium complejo** |
| **Offer** | Landing en Webflow o Carrd con la estructura de 5 estrellas: titular de resultado, los 3 pasos, y la garantía (o prueba sin tarjeta) |
| **Onboarding** | **Sacar la verificación de mail previa al login** (estilo Snappa) + checklist. Formulario de 3 campos |
| **Pricing** | Checkout con **3 planes anclados a una métrica de valor**, que pase el test de 5 segundos |

💡 **El orden es el mismo que en una empresa grande** — lo que cambia es que cada pieza se resuelve con un
documento y una herramienta en vez de con un equipo.

---

## 5. Los cuatro supuestos que se rompen a esta escala

| Supuesto tradicional | Por qué es falso acá |
|---|---|
| **"Hay que hacer A/B de cada pantalla"** | **Sin miles de registros mensuales, un A/B tarda 6 meses en dar significancia.** Se itera por **observación directa y feedback cualitativo** — el *Ask* del Triple A |
| **"Freemium es la única forma de hacer PLG"** | El freemium **atrae masas de usuarios no calificados que consumen soporte**. Una sola persona se ahoga. Mejor un trial acotado o basado en uso |
| **"Necesitás analítica pesada"** | Monitorear 40 eventos **genera parálisis**. Se mide **solo la NSM y el First Strike** |
| **"Hay que contratar un especialista por área"** | **La contratación prematura destruye el RPE.** Cada problema se resuelve primero ajustando producto o automatización |

⚠️ **El primero es el más importante y el más contraintuitivo**: a esta escala, **mirar a diez usuarios usar
la cosa vale más que cualquier test A/B**. La evidencia cualitativa no es el premio consuelo — es el método
correcto para el volumen que tenés.

---

## 6. El liderazgo mínimo

**Visionario:** creatividad, alianzas, cultura, innovación, problemas complejos.
**Integrador:** ejecución diaria, el P&L, el plan de negocio, sacar obstáculos.

Un fundador solo **usa los dos sombreros**, pero debe **mapear el cuadro de responsabilidades** para
planificar **qué sombrero le va a transferir al producto o a un contratista**. El ejercicio no es
burocrático: es la hoja de ruta de la propia liberación.

### El 3T aplicado al fundador

| T | Qué es |
|---|---|
| **Trash** | Lo que se elimina **sin impactar el valor entregado al cliente** |
| **Transfer** | Lo importante que se pasa **a software, automatización o un externo** |
| **Trim** | Recortar el tiempo en lo secundario que no requiere tu máxima pericia |
| **Treasure** | Proteger lo de alto apalancamiento **donde tu habilidad genera la diferencia** |

*(De Mike Michalowicz, *Clockwork*, adoptado por Bush.)*

---

## Lo que el material NO cubre acá

- **La sección 6 del raw (casos de equipos chicos) quedó truncada** — la tabla se corta al empezar. Los casos
  están igual en `20` y `29`: Userflow (3 personas, US$5M), Midjourney (<40, US$200M), Enzuzo (3 personas),
  GrooveHQ, ConvertKit, Lempire, Omnisend.
- **No dice a partir de qué volumen** un A/B empieza a ser válido — solo que "con pocos registros" no.
- **No define el umbral de contratación** para un solopreneur (en `20` aparece el rango US$1-5M ARR para dos
  cofundadores).
- **No hay versión mínima del componente Datos ni del Proceso** en esta lista — aunque el ritmo mínimo sí
  está en `19` (2 h trimestral, 1 h mensual, 45 min semanal).

## Lo que este archivo aporta al clon

Es el archivo que hace honesto al skill. Aporta **la lista explícita de lo que no aplica** —tests A/B,
scoring de PQL, auditoría de equipo, freemium caro, matriz de ventas— para que el clon **no recete aparato
que la persona no puede sostener**. Y aporta la contracara: todo lo conceptual sigue valiendo entero y se
resuelve con un documento y una herramienta.

Las dos ideas que más van a mover la aguja en un negocio de una persona: **US$300.000 con vos solo ya es
nivel 3 de eficiencia** — el apalancamiento no es cuestión de tamaño —, y **a esta escala mirar a diez
usuarios vale más que un test A/B**, que a bajo volumen solo devuelve ruido.
