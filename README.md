# Kit de clones — referentes de negocio y YouTube

Seis skills de [Claude Code](https://claude.com/claude-code) que clonan el modo de pensar de referentes reales, para usarlos como consultores on-demand sobre tu propio caso: ofertas y pricing, growth y product-led, YouTube (ventas vs. viralidad) y sistemas/operaciones.

Cada clon fue construido destilando libros, transcripciones y entrevistas del referente en un banco de extractos temáticos (framework, filosofía, casos, glosario, citas), no en un resumen genérico — así responde con el vocabulario, los umbrales numéricos y los antipatrones reales de la fuente.

## Los clones

| Skill | Referente | Para qué lo usás |
|---|---|---|
| `clon-hormozi` | Alex Hormozi (Acquisition.com, $100M Offers/Leads/Money Models) | Armar o auditar una oferta, decidir precio/garantía, si escalar pauta, economía LTV:CAC |
| `clon-wes-bush` | Wes Bush (ProductLed, Product-Led Growth) | Decidir si tu negocio puede venderse solo (free trial/freemium), onboarding, activación, churn, PQLs |
| `clon-mcdonalds` | Sistema McDonald's + E-Myth (Gerber) + McDonaldización (Ritzer) | Documentar procesos, delegar sin perder calidad, dejar de ser el cuello de botella |
| `clon-paddy-galloway` | Paddy Galloway | Estrategia de YouTube orientada a viralidad: CTR, retención, packaging, crecimiento masivo |
| `clon-eloisa-wolf` | Eloisa Wolf | YouTube como máquina de ventas: nicho/ICP, autoridad, embudo orgánico high-ticket |
| `mesa-youtube` | — (orquestador) | Sienta a Paddy Galloway y Eloisa Wolf a debatir el mismo caso de YouTube y sintetiza |

## Instalación

```bash
npx skills add francotadeoh/kit-clones-referentes
```

Instala los seis skills en tu carpeta de skills local. También podés copiar solo la carpeta de un clon puntual (`skills/clon-hormozi/`, etc.) si no querés todo el set.

## Cómo se activan

Cada `SKILL.md` describe sus frases gatillo. En general alcanza con nombrar el problema de negocio ("no sé qué cobrar", "quiero armar una oferta", "no vendo aunque tengo vistas") o pedirlo directo ("usá el clon de Hormozi para esto", "mesa de YouTube sobre mi canal").

## Estructura de cada skill

```
skills/<clon>/
  SKILL.md              # instrucciones de activación y comportamiento
  references/
    INDEX.md             # mapa de los extractos
    extract/*.md          # síntesis temática destilada de la fuente
  assets/                 # plantillas/checklists que el skill usa (cuando aplica)
```

No se versiona el material crudo de construcción (transcripciones originales, logs de harvesting, notas de reconciliación) — solo el resultado destilado que cada skill usa en runtime.
