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

    w, h = 1280, 320
    accent = C["cyan"]

    bracket = (
        '<path d="M0 0H96L84 12H28V68L12 84H0Z" fill="url(#gr)"/>\n'
        '    <path d="M0 0H96L84 12H28V68L12 84H0Z" fill="none" '
        'stroke="#8A8A8A" stroke-opacity=".55" stroke-width="1"/>\n'
        f'    <rect x="38" y="20" width="34" height="4" rx="2" fill="{accent}"/>'
    )

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Nishan Roy: AI systems, distributed backends, RAG &amp; evals, open source.">
  <defs>
    <linearGradient id="gr" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#1E1E1E"/>
      <stop offset=".5" stop-color="#606060"/>
      <stop offset="1" stop-color="#3A3A3A"/>
    </linearGradient>
    <pattern id="cb" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <rect width="6" height="6" fill="#0F0F0F"/>
      <rect width="3" height="6" fill="#202020" fill-opacity=".55"/>
    </pattern>
    <radialGradient id="vg" cx=".72" cy=".5" r=".75">
      <stop offset="0" stop-color="#202020" stop-opacity="0"/>
      <stop offset="1" stop-color="#000000" stop-opacity=".55"/>
    </radialGradient>
    <filter id="gl" x="-10%" y="-10%" width="120%" height="120%">
      <feGaussianBlur stdDeviation="14"/>
    </filter>
  </defs>

  <rect width="{w}" height="{h}" fill="#0F0F0F"/>
  <rect width="{w}" height="{h}" fill="url(#cb)"/>
  <rect width="{w}" height="{h}" fill="url(#vg)"/>

  <ellipse cx="1075" cy="160" rx="185" ry="115" fill="{accent}" fill-opacity=".10" filter="url(#gl)"/>

  <rect x="36" y="76" width="8" height="176" fill="{accent}"/>

  <text x="72" y="102" font-family="{MONO}" font-size="16" font-weight="700" letter-spacing="2.2" fill="{accent}">AI SYSTEMS  /  BACKENDS  /  RAG &amp; EVALS  /  OPEN SOURCE</text>
  <text x="72" y="182" font-family="{SANS}" font-size="74" font-weight="900" letter-spacing="4" fill="#FFFFFF">NISHAN ROY</text>

  <rect x="72" y="206" width="380" height="4" fill="{accent}"/>
  <rect x="462" y="206" width="24" height="4" fill="{accent}"/>
  <rect x="496" y="206" width="10" height="4" fill="{accent}"/>

  <text x="72" y="248" font-family="{SANS}" font-size="21" font-weight="500" fill="#E6EDF3">Building AI systems, distributed backends, and tools that ship.</text>

  <polygon points="999,60 1151,60 1175,84 1175,236 1151,260 999,260 975,236 975,84" fill="#141414" stroke="{accent}" stroke-width="2"/>
  <polygon points="1005,70 1145,70 1165,90 1165,230 1145,250 1005,250 985,230 985,90" fill="none" stroke="#3A3A3A" stroke-width="1"/>
  <text x="1075" y="176" text-anchor="middle" font-family="{SANS}" font-size="78" font-weight="900" letter-spacing="4" fill="#FFFFFF">N<tspan fill="{accent}">R</tspan></text>
  <text x="1075" y="226" text-anchor="middle" font-family="{MONO}" font-size="13" font-weight="700" letter-spacing="4" fill="#8A8A8A">561</text>

  <rect x="150" y="14" width="980" height="2" fill="{accent}"/>
  <rect x="300" y="20" width="680" height="2" fill="{accent}" fill-opacity=".7"/>
  <rect x="150" y="304" width="980" height="2" fill="{accent}"/>
  <rect x="300" y="298" width="680" height="2" fill="{accent}" fill-opacity=".7"/>

  <g transform="translate(10 10) scale(1 1)">
    {bracket}
  </g>
  <g transform="translate(1270 10) scale(-1 1)">
    {bracket}
  </g>
  <g transform="translate(10 310) scale(1 -1)">
    {bracket}
  </g>
  <g transform="translate(1270 310) scale(-1 -1)">
    {bracket}
  </g>
</svg>
'''
    out.write_text(svg, encoding="utf-8")


def write_bar_svg() -> None:
    out = ROOT / "profile" / "brand" / "bar.svg"
    out.parent.mkdir(parents=True, exist_ok=True)
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="6" height="22" '
        'viewBox="0 0 6 22">\n'
        f'  <rect width="6" height="22" rx="1" fill="{C["cyan"]}"/>\n'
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
