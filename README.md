# Kit de clones — referentes de negocio y YouTube

Siete skills de [Claude Code](https://claude.com/claude-code): seis clonan el modo de pensar de referentes reales para usarlos como consultores on-demand sobre tu propio caso (ofertas y pricing, growth y product-led, YouTube, sistemas/operaciones), y una séptima (`youtube-scout`) trae datos reales de YouTube para que los clones de YouTube opinen sobre tu canal de verdad, no en abstracto.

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

## La herramienta de datos

| Skill | Qué hace | Para qué lo usás |
|---|---|---|
| `youtube-scout` | Extrae títulos, vistas, fechas, thumbnails y transcripciones reales de cualquier canal de YouTube, local con `yt-dlp` (sin API keys, sin servidores de terceros) | Darle datos reales a `clon-eloisa-wolf` / `clon-paddy-galloway` / `mesa-youtube` para auditar un canal en base a su historial real, no a lo que el usuario recuerda |

## Instalación

```bash
npx skills add francotadeoh/kit-clones-referentes
```

Instala los siete skills en tu carpeta de skills local. También podés copiar solo la carpeta de uno puntual (`skills/clon-hormozi/`, `skills/youtube-scout/`, etc.) si no querés todo el set.

## Cómo se activan

Cada `SKILL.md` describe sus frases gatillo. En general alcanza con nombrar el problema de negocio ("no sé qué cobrar", "quiero armar una oferta", "no vendo aunque tengo vistas") o pedirlo directo ("usá el clon de Hormozi para esto", "mesa de YouTube sobre mi canal").

## Estructura de cada skill

Los clones:

```
skills/<clon>/
  SKILL.md              # instrucciones de activación y comportamiento
  references/
    INDEX.md             # mapa de los extractos
    extract/*.md          # síntesis temática destilada de la fuente
  assets/                 # plantillas/checklists que el skill usa (cuando aplica)
```

No se versiona el material crudo de construcción (transcripciones originales, logs de harvesting, notas de reconciliación) — solo el resultado destilado que cada skill usa en runtime.

`youtube-scout` es distinto — es una herramienta, no un clon:

```
skills/youtube-scout/
  SKILL.md              # instrucciones de uso
  scripts/
    channel_report.py    # arma el reporte de un canal (títulos + vistas + fechas + duración)
```

Tampoco se versiona su cache local (`data/`: TSVs, thumbnails y transcripciones ya descargadas) — se regenera con cada corrida.
