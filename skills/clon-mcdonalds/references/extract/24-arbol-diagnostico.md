# 24 · Árbol de diagnóstico: síntoma → causa raíz

> Capa 6 — Diagnóstico. Fuente: notebook `a8275ed3`. Extraído 2026-07-24.
> **La herramienta operativa de `diagnostico`.** Ordenado por frecuencia: de lo que pasa cada segundo a lo
> que pasa una vez en la vida del local.

**Premisa del sistema:** los errores **no son fallas de talento individual sino desviaciones de un proceso
cuantificable**. Por eso cada síntoma tiene instrumento, primer chequeo, causa raíz típica, corrección y
plazo.

---

# NIVEL 1 · Tiempo real (flujo y rendimiento)

## 1. El servicio se hace lento

| | |
|---|---|
| **Instrumento** | POS · **DTS** (Drive-Thru Timing System) · **KVS**. Umbrales rotos: **OEPE >120 s**, **R2P >90 s**, respuesta del Initiator **>5 s** |
| **Primero se revisa** | El **Plan de Posicionamiento** y la existencia de **"zonas de peligro"** (cuellos de botella) en la línea |
| **Causa raíz típica** | El Shift Leader **no ajustó el personal al volumen**; funciones mal divididas; o **el iniciador está amortiguando panes (*buffering buns*)** en vez de seguir el flujo de una sola pieza |
| **Corrección y plazo** | **En tiempo real.** El gerente hace **travel paths cada 15-30 minutos** para detectar atascos; suma un **"chaser"** o activa **Pick n' Go** |
| **Caso** | En 2000, tras Made For You, la velocidad cayó a **2 min 47 s**, detrás de Wendy's |

## 2. El desperdicio sube

| | |
|---|---|
| **Instrumento** | Descarte físico validado por los **temporizadores del UHC** y las lámparas de las papas |
| **Primero se revisa** | Si se respetan los **holding times**: 7 min papas, 10 min hash browns, y los del UHC |
| **Causa raíz típica** | **Sobreproducción** por no seguir los niveles de cocción por lotes de **eProduction**. El empleado **cocina "a ciegas"** en vez de seguir la demanda |
| **Corrección y plazo** | **Inmediata.** El producto vencido se tira sin excepción; el gerente obliga al Batch Cook a guiarse **estrictamente por el monitor** |
| **Caso** | Antes de MFY, con los toboganes y los marcadores del 1 al 12: si el local pasaba de lleno a vacío, el desperdicio era **"irreal"** |

---

# NIVEL 2 · Por turno (calidad, inocuidad, entorno)

## 3. La calidad cae / la temperatura no da

| | |
|---|---|
| **Instrumento** | **Pirómetro limpio y calibrado**, documentado en la **DFSC** (lista diaria de seguridad alimentaria). También prueba del producto final: sabor, textura, apariencia |
| **Primero se revisa** | **Calibración del equipo** (temperatura y timers de la clamshell); que las carnes congeladas **no muestren signos de descongelación previa**; que **no se haya excedido el tamaño máximo de lote** |
| **Causa raíz típica** | Falla técnica de la máquina · gap de plancha fuera de norma · **el operario retiró la carne fuera del tiempo** (más de 18 s de retiro para la 10:1) |
| **Corrección y plazo** | **Descarte inmediato.** Si ocurre en auditoría PACE → **Acción Correctiva obligatoria en 24 horas** |
| **Caso** | Res congelada cocida **≥155°F**; huevos del McMuffin con **yemas gelificadas, no líquidas** |

## 4. El local está sucio

| | |
|---|---|
| **Instrumento** | **Travel paths** del gerente + sección de Limpieza del formulario PACE (interna y externa) |
| **Primero se revisa** | El **Calendario de Mantenimiento Preventivo (PM)**. En cocina: fregadero trasero con agua **≥110°F** y desinfectante a **50 ppm**, verificado **con tiras reactivas** |
| **Causa raíz típica** | Falta de capacitación · **personal no programado** para tareas de mantenimiento · ignorar el proceso **WRS de 4 pasos** |
| **Corrección y plazo** | **En el mismo turno.** Inmersión del equipo **cada 4 horas**; hoja de teflón limpiada **≥4 veces por hora** |
| **Caso** | PACE busca específicamente que se raspen las parrillas tras cada lote de Best Burger **"para prevenir la acumulación de cebolla"** |

---

# NIVEL 3 · Mensual / estratégico (personal y ventas)

## 5. El equipo rota demasiado

> ⚠️ **Acá el material se contradice a sí mismo y hay que decirlo.** El corporativo romantiza (encuesta con
> **84% del crew** que recomendaría trabajar ahí, la EVP), mientras las fuentes sociológicas exponen una
> realidad precaria que el corporativo omite.

| | |
|---|---|
| **Instrumento** | **People Scorecard trimestral** que rastrea rotación y ausencias no programadas + encuestas anuales y de salida |
| **Primero se revisa** | Si los gerentes hacen **"Brown Bag Lunches"** para recibir feedback y si usan prácticas de reconocimiento |
| **Causa raíz real (Ritzer / Schlosser)** | Los **McJobs** son trabajos **descalificados, mal pagados y rutinarios**. El control absoluto de las máquinas **deshumaniza, despoja de iniciativa y produce degradación de estatus y estrés** |
| **"Corrección" del sistema** | **A largo plazo, y evadiendo la causa:** en vez de mejorar las condiciones estructurales de pago, **se exige a los gerentes aplicar elogios verbales porque es más barato que pagar horas extras** |
| **Caso** | Trabajadores del **Reino Unido fueron a la huelga por primera vez**, protestando por bajos salarios y **"contratos de cero horas"** que los ataban sin garantizarles un mínimo semanal |

**Nota del clon:** este es el único nodo del árbol donde **la corrección documentada no ataca la causa
raíz**. Es el ejemplo más claro de por qué copiar el sistema sin criterio reproduce el problema.

## 6. Las ventas del local caen

| | |
|---|---|
| **Instrumento** | POS · reportes financieros mensuales · caídas en **CSAT** |
| **Primero se revisa** | **Disponibilidad de producto** (*product outage*) y si el gerente **usa el feedback del CSAT para armar un plan de acción** |
| **Causa raíz típica** | Caída en la **Predictibilidad** y en el valor percibido: fallas de ejecución de QSC&V que empujan al cliente a la competencia |
| **Corrección y plazo** | **LAST** en tiempo real; estratégicamente, activar los pilares de crecimiento (**Accelerating the Arches**) |
| **Caso** | Ante caídas, la corporación **vuelve a los 17 activos de marca clave** (Big Mac, papas) en lugar de inflar el menú con productos que ralentizan el servicio |

---

# NIVEL 4 · Sistémico (franquicia y control)

## 7. La auditoría PACE reprueba

| | |
|---|---|
| **Instrumento** | Inspección PACE en iPad por **evaluadores corporativos o consultores externos**, **6-10 veces al año** |
| **Primero se revisa** | **El componente documental**: registros de los **últimos 60 días de la DFSC** y los **dos últimos meses de verificaciones mensuales (MFSPV)** |
| **Causa raíz típica** | **"Fallas sistemáticas" gerenciales.** Es inaceptable **más del 20% de omisiones o más de 6 fallos en 30 días** en los registros diarios: significa que **la gerencia abandonó la cultura de seguridad** |
| **Corrección y plazo** | **Action Loop automático: 24 horas exactas** para subir evidencia fotográfica o documental. Si no, **escala a gerencia regional** |
| **Caso** | Puntaje crítico (**−10**) y rechazo si la refrigeración supera **41°F** o si se observa **cualquier cucaracha viva o roedor sin atrapar en un radio de 10 pies** |

## 8. El franquiciado se desvía ("administración por abdicación")

| | |
|---|---|
| **Instrumento** | **GROIP**: revisiones continuas + puntajes agregados de PACE + **compras misteriosas mensuales** |
| **Primero se revisa** | La adherencia a **"la Biblia"** |
| **Causa raíz típica** | **Insubordinación económica:** el operador, como inversor independiente, **intenta maximizar márgenes recortando en limpieza, mantenimiento o alterando las fórmulas** — rompiendo la Predictibilidad |
| **Corrección y plazo** | **Ejecución fulminante vía la palanca inmobiliaria** |
| **Caso** | No se litiga por marca: se **cancela el contrato de arrendamiento** y se procede al **desalojo físico** |

---

## Lo que este archivo aporta al clon

1. **La estructura del árbol es el entregable, no solo su contenido.** Todo síntoma en un negocio debería
   poder llenar las cinco casillas: instrumento · primer chequeo · causa raíz · corrección · plazo. **Si no
   podés nombrar el instrumento, no lo estás midiendo; si no podés nombrar el plazo, no lo estás
   corrigiendo.**
2. **Los cuatro niveles ordenan la revisión por frecuencia:** tiempo real → turno → mes → sistémico. Mirar
   un síntoma de nivel 1 con instrumentos de nivel 3 es el error de diagnóstico más común.
3. **La causa raíz casi nunca es la persona.** Es posicionamiento, calibración, programación de tareas o
   ausencia de señal. El sistema está diseñado para **buscar el proceso antes que al culpable**.
4. **El primer chequeo ante una falla sistémica es el registro, no el piso.** "Más del 20% de omisiones o
   más de 6 fallos en 30 días" **es el síntoma de que la gerencia abandonó la cultura**, antes de que se vea
   en el producto.
5. **El nodo 5 es la excepción honesta:** el sistema diagnostica bien la rotación y **elige no corregir la
   causa**. Cuando el clon lo cite, cita también la elección.
