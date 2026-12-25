# -*- coding: utf-8 -*-
"""Generate brand, tile, and architecture SVG assets for nishanroy561's README."""
import html
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent

C = {
    "bg": "#0d1117",
    "surface": "#161b22",
    "border": "#21262d",
    "text": "#e6edf3",
    "muted": "#8b949e",
    "subtle": "#abb2bf",
    "cyan": "#56b6c2",
    "green": "#98c379",
    "yellow": "#e5c07b",
    "blue": "#61afef",
    "salmon": "#e06c75",
}

SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "'JetBrains Mono','Cascadia Code','Fira Code',Consolas,monospace"


def write_banner_svg() -> None:
    out = ROOT / "profile" / "brand" / "banner.svg"
    out.parent.mkdir(parents=True, exist_ok=True)

    w, h = 900, 200
    pills = [
        ("AI & Agents", C["cyan"]),
        ("RAG & Evals", C["green"]),
        ("Backends", C["yellow"]),
        ("Full-Stack", C["blue"]),
    ]
    pill_elems = []
    px = 60
    for label, dot_color in pills:
        pw = int(len(label) * 6.5 + 28)
        pill_elems.append(
            f'  <rect x="{px}" y="142" width="{pw}" height="24" rx="5" '
            f'fill="{C["surface"]}" stroke="{C["border"]}"/>\n'
            f'  <circle cx="{px + 12}" cy="154" r="3" fill="{dot_color}"/>\n'
            f'  <text x="{px + 21}" y="157.5" font-family="{MONO}" '
            f'font-size="10.5" fill="{C["subtle"]}">{html.escape(label)}</text>'
        )
        px += pw + 10
    pills_block = "\n".join(pill_elems)

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <clipPath id="banner-clip">
      <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10"/>
    </clipPath>
    <linearGradient id="top-accent" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{C["cyan"]}"/>
      <stop offset="100%" stop-color="{C["green"]}"/>
    </linearGradient>
    <linearGradient id="side-bar" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{C["cyan"]}"/>
      <stop offset="100%" stop-color="{C["green"]}"/>
    </linearGradient>
    <pattern id="dot-grid" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="12" cy="12" r="1" fill="{C["border"]}" fill-opacity="0.65"/>
    </pattern>
  </defs>

  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10" fill="{C["bg"]}" stroke="{C["border"]}"/>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10" fill="url(#dot-grid)" clip-path="url(#banner-clip)"/>
  <rect x="0.5" y="0.5" width="{w - 1}" height="3" fill="url(#top-accent)" clip-path="url(#banner-clip)"/>

  <rect x="36" y="42" width="6" height="118" rx="3" fill="url(#side-bar)"/>

  <text x="60" y="58" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{C["cyan"]}" letter-spacing="1.6">NISHANROY561 // KOLKATA, IN</text>
  <text x="60" y="102" font-family="{SANS}" font-size="38" font-weight="800" fill="{C["text"]}">Nishan Roy</text>
  <text x="60" y="128" font-family="{SANS}" font-size="14" fill="{C["muted"]}">AI Systems · Distributed Backends · Deterministic Evals · Open Source</text>
{pills_block}

  <rect x="676" y="42" width="188" height="118" rx="8" fill="{C["surface"]}" stroke="{C["border"]}"/>
  <circle cx="692" cy="55" r="4" fill="{C["salmon"]}"/>
  <circle cx="705" cy="55" r="4" fill="{C["yellow"]}"/>
  <circle cx="718" cy="55" r="4" fill="{C["green"]}"/>
  <text x="734" y="58.5" font-family="{MONO}" font-size="10" fill="{C["muted"]}">profile.sh</text>
  <line x1="676" y1="68" x2="864" y2="68" stroke="{C["border"]}" stroke-width="1"/>

  <text x="690" y="88" font-family="{MONO}" font-size="10.5" fill="{C["cyan"]}">role:<tspan x="742" fill="{C["text"]}">AI Engineer</tspan></text>
  <text x="690" y="107" font-family="{MONO}" font-size="10.5" fill="{C["cyan"]}">focus:<tspan x="742" fill="{C["green"]}">Agents &amp; RAG</tspan></text>
  <text x="690" y="126" font-family="{MONO}" font-size="10.5" fill="{C["cyan"]}">evals:<tspan x="742" fill="{C["yellow"]}">deterministic</tspan></text>
  <text x="690" y="145" font-family="{MONO}" font-size="10.5" fill="{C["cyan"]}">status:<tspan x="742" fill="{C["blue"]}">shipping</tspan></text>
</svg>
'''
    out.write_text(svg, encoding="utf-8")


def write_bar_svg() -> None:
    out = ROOT / "profile" / "brand" / "bar.svg"
    out.parent.mkdir(parents=True, exist_ok=True)
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="6" height="22" '
        'viewBox="0 0 6 22">\n'
        '  <defs>\n'
        '    <linearGradient id="bar-grad" x1="0" y1="0" x2="0" y2="1">\n'
        f'      <stop offset="0%" stop-color="{C["cyan"]}"/>\n'
        f'      <stop offset="100%" stop-color="{C["green"]}"/>\n'
        '    </linearGradient>\n'
        '  </defs>\n'
        '  <rect width="6" height="22" rx="3" fill="url(#bar-grad)"/>\n'
        '</svg>\n'
    )
    out.write_text(svg, encoding="utf-8")


def write_tile_svg(
    filename: str,
    title: str,
    status: str,
    accent: str,
    desc: str,
    tags: list[str],
) -> None:
    out = ROOT / "profile" / "brand" / "tiles" / filename
    out.parent.mkdir(parents=True, exist_ok=True)

    w, h = 276, 164
    pill_w = int(len(status) * 6.2 + 16)
    pill_x = w - 16 - pill_w

    lines = textwrap.wrap(desc, width=38)[:4]
    desc_tspans = []
    for idx, line in enumerate(lines):
        dy = 0 if idx == 0 else 16
        desc_tspans.append(
            f'    <tspan x="16" dy="{dy}">{html.escape(line)}</tspan>'
        )
    desc_block = "\n".join(desc_tspans)

    tag_elems = []
    tx = 16
    for tag in tags:
        tw = int(len(tag) * 6.4 + 14)
        tag_elems.append(
            f'  <rect x="{tx}" y="130" width="{tw}" height="20" rx="4" '
            f'fill="{C["surface"]}" stroke="{C["border"]}"/>\n'
            f'  <text x="{tx + tw / 2:.1f}" y="143.5" text-anchor="middle" '
            f'font-family="{MONO}" font-size="10" fill="{C["cyan"]}">'
            f'{html.escape(tag)}</text>'
        )
        tx += tw + 6
    tags_block = "\n".join(tag_elems)

    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}">\n'
        '  <defs>\n'
        '    <clipPath id="card-clip">\n'
        f'      <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="8"/>\n'
        '    </clipPath>\n'
        '  </defs>\n'
        f'  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="8" '
        f'fill="{C["bg"]}" stroke="{C["border"]}"/>\n'
        f'  <rect x="0.5" y="0.5" width="{w - 1}" height="3" fill="{accent}" '
        'clip-path="url(#card-clip)"/>\n'
        f'  <text x="16" y="29" font-family="{SANS}" font-size="14" '
        f'font-weight="700" fill="{C["text"]}">{html.escape(title)}</text>\n'
        f'  <rect x="{pill_x}" y="14" width="{pill_w}" height="20" rx="10" '
        f'fill="{C["surface"]}" stroke="{accent}" stroke-opacity="0.55"/>\n'
        f'  <text x="{pill_x + pill_w / 2:.1f}" y="27.5" text-anchor="middle" '
        f'font-family="{SANS}" font-size="10" font-weight="600" fill="{accent}">'
        f'{html.escape(status)}</text>\n'
        f'  <text x="16" y="54" font-family="{SANS}" font-size="11.5" '
        f'fill="{C["muted"]}">\n'
        f'{desc_block}\n'
        '  </text>\n'
        f'{tags_block}\n'
        '</svg>\n'
    )
    out.write_text(svg, encoding="utf-8")


def write_notizz_diagram() -> None:
    out = ROOT / "profile" / "diagrams" / "notizz-architecture.svg"
    out.parent.mkdir(parents=True, exist_ok=True)

    w, h = 720, 260
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="{C["cyan"]}"/>
    </marker>
  </defs>

  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="8" fill="{C["bg"]}" stroke="{C["border"]}"/>

  <text x="22" y="28" font-family="{MONO}" font-size="11" font-weight="700" fill="{C["cyan"]}" letter-spacing="0.8">NOTIZZ AI — REAL-TIME NEWS &amp; FACT-CHECK PIPELINE</text>
  <line x1="22" y1="38" x2="{w - 22}" y2="38" stroke="{C["border"]}" stroke-width="1"/>

  <!-- Column 1: Sources -->
  <rect x="22" y="102" width="118" height="76" rx="6" fill="{C["surface"]}" stroke="{C["border"]}"/>
  <text x="81" y="128" text-anchor="middle" font-family="{SANS}" font-size="12" font-weight="700" fill="{C["text"]}">News Sources</text>
  <text x="81" y="146" text-anchor="middle" font-family="{SANS}" font-size="10.5" fill="{C["muted"]}">RSS Feeds &amp;</text>
  <text x="81" y="161" text-anchor="middle" font-family="{SANS}" font-size="10.5" fill="{C["muted"]}">Live Scrapers</text>

  <line x1="140" y1="140" x2="168" y2="140" stroke="{C["cyan"]}" stroke-width="1.5" marker-end="url(#arrow)"/>

  <!-- Column 2: FastAPI ML Pipeline -->
  <rect x="172" y="52" width="198" height="186" rx="6" fill="{C["surface"]}" stroke="{C["border"]}"/>
  <text x="271" y="72" text-anchor="middle" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{C["green"]}">FastAPI NLP Pipeline</text>

  <rect x="184" y="84" width="174" height="42" rx="5" fill="{C["bg"]}" stroke="{C["border"]}"/>
  <text x="271" y="102" text-anchor="middle" font-family="{SANS}" font-size="11.5" font-weight="700" fill="{C["text"]}">MinHash + LSH</text>
  <text x="271" y="117" text-anchor="middle" font-family="{SANS}" font-size="10" fill="{C["muted"]}">Near-Duplicate Clustering</text>

  <rect x="184" y="134" width="174" height="42" rx="5" fill="{C["bg"]}" stroke="{C["border"]}"/>
  <text x="271" y="152" text-anchor="middle" font-family="{SANS}" font-size="11.5" font-weight="700" fill="{C["text"]}">DistilBERT (Fine-Tuned)</text>
  <text x="271" y="167" text-anchor="middle" font-family="{SANS}" font-size="10" fill="{C["muted"]}">Sentiment &amp; Media Bias</text>

  <rect x="184" y="184" width="174" height="42" rx="5" fill="{C["bg"]}" stroke="{C["border"]}"/>
  <text x="271" y="202" text-anchor="middle" font-family="{SANS}" font-size="11.5" font-weight="700" fill="{C["text"]}">TextRank + HNSW</text>
  <text x="271" y="217" text-anchor="middle" font-family="{SANS}" font-size="10" fill="{C["muted"]}">Summary &amp; Fact-Checking</text>

  <line x1="370" y1="140" x2="398" y2="140" stroke="{C["cyan"]}" stroke-width="1.5" marker-end="url(#arrow)"/>

  <!-- Column 3: Express API & Storage -->
  <rect x="402" y="72" width="136" height="146" rx="6" fill="{C["surface"]}" stroke="{C["border"]}"/>
  <text x="470" y="92" text-anchor="middle" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{C["yellow"]}">Core Backend</text>

  <rect x="412" y="104" width="116" height="46" rx="5" fill="{C["bg"]}" stroke="{C["border"]}"/>
  <text x="470" y="124" text-anchor="middle" font-family="{SANS}" font-size="11.5" font-weight="700" fill="{C["text"]}">Express API</text>
  <text x="470" y="139" text-anchor="middle" font-family="{SANS}" font-size="10" fill="{C["muted"]}">Auth &amp; Feed Sync</text>

  <rect x="412" y="160" width="116" height="46" rx="5" fill="{C["bg"]}" stroke="{C["border"]}"/>
  <text x="470" y="180" text-anchor="middle" font-family="{SANS}" font-size="11.5" font-weight="700" fill="{C["text"]}">Data Layer</text>
  <text x="470" y="195" text-anchor="middle" font-family="{SANS}" font-size="10" fill="{C["muted"]}">DB &amp; Vector Index</text>

  <!-- Split arrows to Clients -->
  <path d="M 538 127 L 554 127 L 554 106 L 566 106" fill="none" stroke="{C["cyan"]}" stroke-width="1.5" marker-end="url(#arrow)"/>
  <path d="M 538 153 L 554 153 L 554 176 L 566 176" fill="none" stroke="{C["cyan"]}" stroke-width="1.5" marker-end="url(#arrow)"/>

  <!-- Column 4: Clients -->
  <rect x="570" y="78" width="128" height="56" rx="6" fill="{C["surface"]}" stroke="{C["border"]}"/>
  <text x="634" y="102" text-anchor="middle" font-family="{SANS}" font-size="12" font-weight="700" fill="{C["text"]}">Web Platform</text>
  <text x="634" y="119" text-anchor="middle" font-family="{MONO}" font-size="9.5" fill="{C["blue"]}">notizzai.ddfrl.com</text>

  <rect x="570" y="148" width="128" height="56" rx="6" fill="{C["surface"]}" stroke="{C["border"]}"/>
  <text x="634" y="172" text-anchor="middle" font-family="{SANS}" font-size="12" font-weight="700" fill="{C["text"]}">Android App</text>
  <text x="634" y="189" text-anchor="middle" font-family="{SANS}" font-size="10" fill="{C["muted"]}">Flutter Client</text>
</svg>
'''
    out.write_text(svg, encoding="utf-8")


def main() -> None:
    write_banner_svg()
    write_bar_svg()

    tiles = [
        (
            "tile-notizz-ai.svg",
            "Notizz AI",
            "Live",
            C["cyan"],
            "Cross-platform AI news aggregator with DistilBERT bias detection, MinHash+LSH clustering, and HNSW fact-checking.",
            ["FastAPI", "Express", "Flutter"],
        ),
        (
            "tile-anvil.svg",
            "Anvil",
            "OSS",
            C["green"],
            "Self-hosted LLM observability and evaluation platform that turns user feedback into test datasets and gates CI PRs.",
            ["Python", "LLMs", "CI/CD"],
        ),
        (
            "tile-shipintern.svg",
            "ShipIntern",
            "250+ Users",
            C["yellow"],
            "AI internship-discovery engine translating plain-English queries into BM25-ranked, deduplicated search results.",
            ["Next.js", "TypeScript", "Gemini"],
        ),
        (
            "tile-priya-voice-ai.svg",
            "Priya Voice AI",
            "Voice AI",
            C["blue"],
            "Outbound multilingual telephony agent on Twilio SIP and LiveKit handling Hindi, Telugu, and English calls.",
            ["LiveKit", "Twilio", "Python"],
        ),
        (
            "tile-redrob-ranker.svg",
            "Redrob Ranker",
            "ML",
            C["salmon"],
            "Adversarial-resistant candidate ranker scoring 100k profiles offline on CPU with vectorized NumPy scoring.",
            ["Python", "NumPy", "NLP"],
        ),
        (
            "tile-qevrith.svg",
            "QEVRITH",
            "Agent",
            C["cyan"],
            "Bounded 4-tool Python coding-agent harness with strict Pydantic contracts, workspace guardrails, Tier-0 evals, and Ollama/Docker support.",
            ["Python", "Pydantic", "Evals"],
        ),
    ]
    for tile in tiles:
        write_tile_svg(*tile)

    write_notizz_diagram()
    print("Generated brand, tile, and diagram SVGs.")


if __name__ == "__main__":
    main()
