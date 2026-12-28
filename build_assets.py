# -*- coding: utf-8 -*-
"""Generate Swiss-editorial SVG assets for nishanroy561's GitHub profile README."""
import html
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent

C = {
    "bg": "#0d1117",
    "surface": "#161b22",
    "border": "#30363d",
    "hairline": "#21262d",
    "text": "#f0f6fc",
    "body": "#c9d1d9",
    "muted": "#8b949e",
    "subtle": "#6e7681",
    "cyan": "#56b6c2",
    "green": "#98c379",
    "yellow": "#e5c07b",
    "blue": "#61afef",
}

SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "'JetBrains Mono','Cascadia Code','Fira Code',Consolas,monospace"


def write_header_svg() -> None:
    out = ROOT / "profile" / "brand" / "header.svg"
    out.parent.mkdir(parents=True, exist_ok=True)
    w, h = 900, 210
    specs = [
        ("NOW", "AI Engineer Intern · FschoolAI"),
        ("PREV", "SWE Intern · Deep Duo (Best Intern)"),
        ("OSS", "ECWoC'27 Admin · SWoC S7"),
        ("BASE", "Kolkata, IN · B.Tech ECE '27"),
    ]
    spec_rows = []
    for idx, (k, v) in enumerate(specs):
        y = 48 + idx * 38
        spec_rows.append(
            f'  <text x="588" y="{y}" font-family="{MONO}" font-size="10.5" '
            f'font-weight="700" fill="{C["cyan"]}">{html.escape(k)}</text>\n'
            f'  <text x="640" y="{y}" font-family="{SANS}" font-size="12.5" '
            f'fill="{C["body"]}">{html.escape(v)}</text>'
        )
        if idx < len(specs) - 1:
            ly = y + 18
            spec_rows.append(
                f'  <line x1="588" y1="{ly}" x2="868" y2="{ly}" '
                f'stroke="{C["hairline"]}" stroke-width="1"/>'
            )
    specs_block = "\n".join(spec_rows)

    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" '
        'aria-label="Nishan Roy — AI Engineer, Distributed Systems, Full-Stack">\n'
        f'  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="6" '
        f'fill="{C["bg"]}" stroke="{C["border"]}"/>\n'
        f'  <rect x="32" y="34" width="3" height="14" rx="1" fill="{C["cyan"]}"/>\n'
        f'  <text x="43" y="45" font-family="{MONO}" font-size="11" '
        f'font-weight="700" letter-spacing="1.2" fill="{C["cyan"]}">'
        'NISHANROY561 · PORTFOLIO</text>\n'
        f'  <text x="32" y="90" font-family="{SANS}" font-size="36" '
        f'font-weight="800" fill="{C["text"]}">Nishan Roy</text>\n'
        f'  <text x="32" y="118" font-family="{SANS}" font-size="14" '
        f'font-weight="600" fill="{C["body"]}">'
        'AI Engineer · Distributed Systems · Full-Stack</text>\n'
        f'  <text x="32" y="150" font-family="{SANS}" font-size="12.5" '
        f'fill="{C["muted"]}">'
        '<tspan x="32" dy="0">Building deterministic AI systems, production backends,</tspan>'
        '<tspan x="32" dy="19">and real-time retrieval pipelines that ship.</tspan>'
        '</text>\n'
        f'  <line x1="564" y1="24" x2="564" y2="186" stroke="{C["hairline"]}" '
        'stroke-width="1"/>\n'
        f'{specs_block}\n'
        '</svg>\n'
    )
    out.write_text(svg, encoding="utf-8")


def write_links_svgs() -> None:
    links = [
        ("link-portfolio.svg", "Portfolio", "nishanroy.dev"),
        ("link-linkedin.svg", "LinkedIn", "in/nishanroy"),
        ("link-huggingface.svg", "Hugging Face", "@nishanroy561"),
        ("link-email.svg", "Email", "nishanroy561@gmail.com"),
    ]
    w, h = 216, 48
    for filename, title, sub in links:
        out = ROOT / "profile" / "brand" / "links" / filename
        out.parent.mkdir(parents=True, exist_ok=True)
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}">\n'
            f'  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="6" '
            f'fill="{C["bg"]}" stroke="{C["border"]}"/>\n'
            f'  <text x="14" y="20" font-family="{SANS}" font-size="12" '
            f'font-weight="700" fill="{C["text"]}">{html.escape(title)}</text>\n'
            f'  <text x="202" y="20" text-anchor="end" font-family="{MONO}" '
            f'font-size="11" fill="{C["cyan"]}">↗</text>\n'
            f'  <text x="14" y="36" font-family="{MONO}" font-size="10.5" '
            f'fill="{C["muted"]}">{html.escape(sub)}</text>\n'
            '</svg>\n'
        )
        out.write_text(svg, encoding="utf-8")


def write_section_headers() -> None:
    headers = [
        ("h-01-badges.svg", "01", "OPEN SOURCE & RECOGNITION"),
        ("h-02-capabilities.svg", "02", "WHAT I BUILD"),
        ("h-03-flagship.svg", "03", "FLAGSHIP SYSTEMS"),
        ("h-04-projects.svg", "04", "SELECTED PROJECTS"),
        ("h-05-stack.svg", "05", "ENGINEERING STACK"),
        ("h-06-telemetry.svg", "06", "GITHUB TELEMETRY"),
    ]
    w, h = 900, 38
    for filename, num, title in headers:
        out = ROOT / "profile" / "brand" / filename
        out.parent.mkdir(parents=True, exist_ok=True)
        rule_x = 30 + int(len(title) * 9.8) + 14
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}">\n'
            f'  <text x="0" y="25" font-family="{MONO}" font-size="12" '
            f'font-weight="700" fill="{C["cyan"]}">{num}</text>\n'
            f'  <text x="28" y="25" font-family="{SANS}" font-size="13" '
            f'font-weight="700" letter-spacing="1.8" fill="{C["text"]}">'
            f'{html.escape(title)}</text>\n'
            f'  <line x1="{rule_x}" y1="21" x2="{w}" y2="21" '
            f'stroke="{C["border"]}" stroke-width="1"/>\n'
            '</svg>\n'
        )
        out.write_text(svg, encoding="utf-8")


def write_capabilities_svg() -> None:
    out = ROOT / "profile" / "brand" / "capabilities.svg"
    out.parent.mkdir(parents=True, exist_ok=True)
    w, h = 900, 208
    items = [
        (
            24,
            34,
            "01 · AGENTIC AI & EVALS",
            "Bounded tool harnesses, Pydantic contracts, CI-gated LLM regression suites, and prompt caching.",
        ),
        (
            474,
            34,
            "02 · RETRIEVAL & NLP",
            "Hybrid BM25 + HNSW vector search, MinHash+LSH clustering, and fine-tuned DistilBERT classifiers.",
        ),
        (
            24,
            132,
            "03 · PRODUCTION BACKENDS",
            "FastAPI, Express, Django REST, PostgreSQL/MongoDB/Redis, and Twilio SIP + LiveKit voice systems.",
        ),
        (
            474,
            132,
            "04 · FULL-STACK & MOBILE",
            "Next.js, React, TypeScript, ReactFlow visual DAG editors, Flutter Android apps, Docker & AWS.",
        ),
    ]
    blocks = []
    for x, y, title, desc in items:
        lines = textwrap.wrap(desc, width=56)
        assert len(lines) <= 2, f"Capability {title} wrapped to {len(lines)} lines"
        tspans = "\n".join(
            f'    <tspan x="{x}" dy="{0 if i == 0 else 18}">{html.escape(ln)}</tspan>'
            for i, ln in enumerate(lines)
        )
        blocks.append(
            f'  <text x="{x}" y="{y}" font-family="{MONO}" font-size="11" '
            f'font-weight="700" letter-spacing="0.8" fill="{C["cyan"]}">'
            f'{html.escape(title)}</text>\n'
            f'  <text x="{x}" y="{y + 24}" font-family="{SANS}" font-size="12.5" '
            f'fill="{C["muted"]}">\n{tspans}\n  </text>'
        )
    cells = "\n".join(blocks)

    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}">\n'
        f'  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="6" '
        f'fill="{C["bg"]}" stroke="{C["border"]}"/>\n'
        f'  <line x1="450" y1="16" x2="450" y2="{h - 16}" '
        f'stroke="{C["hairline"]}" stroke-width="1"/>\n'
        f'  <line x1="16" y1="104" x2="{w - 16}" y2="104" '
        f'stroke="{C["hairline"]}" stroke-width="1"/>\n'
        f'{cells}\n'
        '</svg>\n'
    )
    out.write_text(svg, encoding="utf-8")


def write_showcase_svgs() -> None:
    showcases = [
        (
            "showcase-notizz.svg",
            "Notizz AI",
            "FLAGSHIP · LIVE",
            "Cross-platform AI news aggregator on a dual Express + FastAPI backend with DistilBERT bias detection, MinHash+LSH clustering, TextRank summaries, and HNSW fact-checking.",
            ["FastAPI", "Express", "DistilBERT", "MinHash+LSH", "HNSW", "Flutter"],
        ),
        (
            "showcase-qevrith.svg",
            "QEVRITH",
            "OPEN SOURCE · AGENT HARNESS",
            "Bounded 4-tool Python coding-agent harness built with strict Pydantic contracts, workspace guardrails, Tier-0 eval suites, interactive CLI, and Ollama/Docker support.",
            ["Python", "Pydantic", "Tier-0 Evals", "Ollama", "Docker"],
        ),
        (
            "showcase-anvil.svg",
            "Anvil",
            "ECWOC'27 PROJECT ADMIN · LIVE",
            "Self-hosted LLM observability and evaluation platform that traces AI requests, turns user complaints into structured test datasets, and gates CI pull requests on quality scores.",
            ["Python", "LLM Observability", "Eval Datasets", "CI/CD"],
        ),
    ]
    w, h = 900, 136
    for filename, title, status, desc, tags in showcases:
        out = ROOT / "profile" / "brand" / filename
        out.parent.mkdir(parents=True, exist_ok=True)
        lines = textwrap.wrap(desc, width=108)
        assert len(lines) <= 2, f"Showcase {title} wrapped to {len(lines)} lines"
        tspans = "\n".join(
            f'    <tspan x="20" dy="{0 if i == 0 else 18}">{html.escape(ln)}</tspan>'
            for i, ln in enumerate(lines)
        )
        stack_line = " · ".join(tags)
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}">\n'
            f'  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="6" '
            f'fill="{C["bg"]}" stroke="{C["border"]}"/>\n'
            f'  <rect x="20" y="20" width="3" height="18" rx="1" fill="{C["cyan"]}"/>\n'
            f'  <text x="32" y="34" font-family="{SANS}" font-size="17" '
            f'font-weight="700" fill="{C["text"]}">{html.escape(title)}</text>\n'
            f'  <text x="880" y="33" text-anchor="end" font-family="{MONO}" '
            f'font-size="11" letter-spacing="0.8" fill="{C["cyan"]}">'
            f'{html.escape(status)}</text>\n'
            f'  <text x="20" y="60" font-family="{SANS}" font-size="13" '
            f'fill="{C["muted"]}">\n{tspans}\n  </text>\n'
            f'  <line x1="20" y1="98" x2="880" y2="98" '
            f'stroke="{C["hairline"]}" stroke-width="1"/>\n'
            f'  <text x="20" y="118" font-family="{MONO}" font-size="11" '
            f'fill="{C["subtle"]}">{html.escape(stack_line)}</text>\n'
            f'  <text x="880" y="118" text-anchor="end" font-family="{MONO}" '
            f'font-size="11" fill="{C["cyan"]}">Inspect →</text>\n'
            '</svg>\n'
        )
        out.write_text(svg, encoding="utf-8")


def write_tile_svg(
    filename: str,
    title: str,
    status: str,
    desc: str,
    tags: list[str],
) -> None:
    out = ROOT / "profile" / "brand" / "tiles" / filename
    out.parent.mkdir(parents=True, exist_ok=True)

    w, h = 436, 128
    lines = textwrap.wrap(desc, width=56)
    assert len(lines) <= 2, f"Tile {title} wrapped to {len(lines)} lines"

    desc_tspans = "\n".join(
        f'    <tspan x="18" dy="{0 if i == 0 else 18}">{html.escape(ln)}</tspan>'
        for i, ln in enumerate(lines)
    )
    stack_line = " · ".join(tags)

    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}">\n'
        f'  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="6" '
        f'fill="{C["bg"]}" stroke="{C["border"]}"/>\n'
        f'  <rect x="18" y="20" width="3" height="16" rx="1" fill="{C["cyan"]}"/>\n'
        f'  <text x="29" y="33" font-family="{SANS}" font-size="15" '
        f'font-weight="700" fill="{C["text"]}">{html.escape(title)}</text>\n'
        f'  <text x="418" y="32" text-anchor="end" font-family="{MONO}" '
        f'font-size="10.5" letter-spacing="0.8" fill="{C["cyan"]}">'
        f'{html.escape(status)}</text>\n'
        f'  <text x="18" y="57" font-family="{SANS}" font-size="12.5" '
        f'fill="{C["muted"]}">\n{desc_tspans}\n  </text>\n'
        f'  <line x1="18" y1="94" x2="418" y2="94" stroke="{C["hairline"]}" '
        'stroke-width="1"/>\n'
        f'  <text x="18" y="113" font-family="{MONO}" font-size="11" '
        f'fill="{C["subtle"]}">{html.escape(stack_line)}</text>\n'
        '</svg>\n'
    )
    out.write_text(svg, encoding="utf-8")


def write_stack_svg() -> None:
    out = ROOT / "profile" / "brand" / "stack.svg"
    out.parent.mkdir(parents=True, exist_ok=True)
    w, h = 900, 204
    rows = [
        ("LANGUAGES", "Python · TypeScript · JavaScript · Dart · C++"),
        ("BACKEND & VOICE", "FastAPI · Express · Node.js · Django REST · Twilio SIP · LiveKit"),
        ("AI, AGENTS & ML", "LangChain · LangGraph · TensorFlow · DistilBERT · RAG · BM25 · HNSW · MinHash+LSH · OpenCV"),
        ("FRONTEND & MOBILE", "Next.js · React · Tailwind CSS · ReactFlow · Flutter"),
        ("DATA & INFRA", "PostgreSQL · MongoDB · Redis · Docker · AWS · GitHub Actions · n8n"),
    ]
    elems = []
    for idx, (cat, items) in enumerate(rows):
        y = 34 + idx * 38
        elems.append(
            f'  <text x="24" y="{y}" font-family="{MONO}" font-size="10.5" '
            f'font-weight="700" letter-spacing="0.8" fill="{C["cyan"]}">'
            f'{html.escape(cat)}</text>\n'
            f'  <text x="185" y="{y}" font-family="{SANS}" font-size="12.5" '
            f'fill="{C["body"]}">{html.escape(items)}</text>'
        )
        if idx < len(rows) - 1:
            ly = y + 16
            elems.append(
                f'  <line x1="24" y1="{ly}" x2="876" y2="{ly}" '
                f'stroke="{C["hairline"]}" stroke-width="1"/>'
            )
    rows_block = "\n".join(elems)
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}">\n'
        f'  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="6" '
        f'fill="{C["bg"]}" stroke="{C["border"]}"/>\n'
        f'{rows_block}\n'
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

  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="8" fill="{C["bg"]}" stroke="{C["hairline"]}"/>

  <text x="22" y="28" font-family="{MONO}" font-size="11" font-weight="700" fill="{C["cyan"]}" letter-spacing="0.8">NOTIZZ AI — REAL-TIME NEWS &amp; FACT-CHECK PIPELINE</text>
  <line x1="22" y1="38" x2="{w - 22}" y2="38" stroke="{C["hairline"]}" stroke-width="1"/>

  <!-- Column 1: Sources -->
  <rect x="22" y="102" width="118" height="76" rx="6" fill="{C["surface"]}" stroke="{C["hairline"]}"/>
  <text x="81" y="128" text-anchor="middle" font-family="{SANS}" font-size="12" font-weight="700" fill="{C["text"]}">News Sources</text>
  <text x="81" y="146" text-anchor="middle" font-family="{SANS}" font-size="10.5" fill="{C["muted"]}">RSS Feeds &amp;</text>
  <text x="81" y="161" text-anchor="middle" font-family="{SANS}" font-size="10.5" fill="{C["muted"]}">Live Scrapers</text>

  <line x1="140" y1="140" x2="168" y2="140" stroke="{C["cyan"]}" stroke-width="1.5" marker-end="url(#arrow)"/>

  <!-- Column 2: FastAPI ML Pipeline -->
  <rect x="172" y="52" width="198" height="186" rx="6" fill="{C["surface"]}" stroke="{C["hairline"]}"/>
  <text x="271" y="72" text-anchor="middle" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{C["green"]}">FastAPI NLP Pipeline</text>

  <rect x="184" y="84" width="174" height="42" rx="5" fill="{C["bg"]}" stroke="{C["hairline"]}"/>
  <text x="271" y="102" text-anchor="middle" font-family="{SANS}" font-size="11.5" font-weight="700" fill="{C["text"]}">MinHash + LSH</text>
  <text x="271" y="117" text-anchor="middle" font-family="{SANS}" font-size="10" fill="{C["muted"]}">Near-Duplicate Clustering</text>

  <rect x="184" y="134" width="174" height="42" rx="5" fill="{C["bg"]}" stroke="{C["hairline"]}"/>
  <text x="271" y="152" text-anchor="middle" font-family="{SANS}" font-size="11.5" font-weight="700" fill="{C["text"]}">DistilBERT (Fine-Tuned)</text>
  <text x="271" y="167" text-anchor="middle" font-family="{SANS}" font-size="10" fill="{C["muted"]}">Sentiment &amp; Media Bias</text>

  <rect x="184" y="184" width="174" height="42" rx="5" fill="{C["bg"]}" stroke="{C["hairline"]}"/>
  <text x="271" y="202" text-anchor="middle" font-family="{SANS}" font-size="11.5" font-weight="700" fill="{C["text"]}">TextRank + HNSW</text>
  <text x="271" y="217" text-anchor="middle" font-family="{SANS}" font-size="10" fill="{C["muted"]}">Summary &amp; Fact-Checking</text>

  <line x1="370" y1="140" x2="398" y2="140" stroke="{C["cyan"]}" stroke-width="1.5" marker-end="url(#arrow)"/>

  <!-- Column 3: Express API & Storage -->
  <rect x="402" y="72" width="136" height="146" rx="6" fill="{C["surface"]}" stroke="{C["hairline"]}"/>
  <text x="470" y="92" text-anchor="middle" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{C["yellow"]}">Core Backend</text>

  <rect x="412" y="104" width="116" height="46" rx="5" fill="{C["bg"]}" stroke="{C["hairline"]}"/>
  <text x="470" y="124" text-anchor="middle" font-family="{SANS}" font-size="11.5" font-weight="700" fill="{C["text"]}">Express API</text>
  <text x="470" y="139" text-anchor="middle" font-family="{SANS}" font-size="10" fill="{C["muted"]}">Auth &amp; Feed Sync</text>

  <rect x="412" y="160" width="116" height="46" rx="5" fill="{C["bg"]}" stroke="{C["hairline"]}"/>
  <text x="470" y="180" text-anchor="middle" font-family="{SANS}" font-size="11.5" font-weight="700" fill="{C["text"]}">Data Layer</text>
  <text x="470" y="195" text-anchor="middle" font-family="{SANS}" font-size="10" fill="{C["muted"]}">DB &amp; Vector Index</text>

  <!-- Split arrows to Clients -->
  <path d="M 538 127 L 554 127 L 554 106 L 566 106" fill="none" stroke="{C["cyan"]}" stroke-width="1.5" marker-end="url(#arrow)"/>
  <path d="M 538 153 L 554 153 L 554 176 L 566 176" fill="none" stroke="{C["cyan"]}" stroke-width="1.5" marker-end="url(#arrow)"/>

  <!-- Column 4: Clients -->
  <rect x="570" y="78" width="128" height="56" rx="6" fill="{C["surface"]}" stroke="{C["hairline"]}"/>
  <text x="634" y="102" text-anchor="middle" font-family="{SANS}" font-size="12" font-weight="700" fill="{C["text"]}">Web Platform</text>
  <text x="634" y="119" text-anchor="middle" font-family="{MONO}" font-size="9.5" fill="{C["blue"]}">notizzai.ddfrl.com</text>

  <rect x="570" y="148" width="128" height="56" rx="6" fill="{C["surface"]}" stroke="{C["hairline"]}"/>
  <text x="634" y="172" text-anchor="middle" font-family="{SANS}" font-size="12" font-weight="700" fill="{C["text"]}">Android App</text>
  <text x="634" y="189" text-anchor="middle" font-family="{SANS}" font-size="10" fill="{C["muted"]}">Flutter Client</text>
</svg>
'''
    out.write_text(svg, encoding="utf-8")


def main() -> None:
    write_header_svg()
    write_links_svgs()
    write_section_headers()
    write_capabilities_svg()
    write_showcase_svgs()

    tiles = [
        (
            "tile-shipintern.svg",
            "ShipIntern",
            "250+ USERS",
            "Real-time AI internship search translating plain English into BM25-ranked, deduplicated listings.",
            ["Next.js", "TypeScript", "Gemini", "BM25"],
        ),
        (
            "tile-priya-voice-ai.svg",
            "Priya Voice AI",
            "VOICE AI",
            "Outbound multilingual telephony agent on Twilio SIP and LiveKit for Hindi, Telugu, and English calls.",
            ["LiveKit", "Twilio SIP", "Python"],
        ),
        (
            "tile-vectorshift-dag.svg",
            "VectorShift DAG",
            "VISUAL RAG",
            "Node-based AI workflow editor connecting knowledge bases, LLMs, and branches into executable RAG pipelines.",
            ["ReactFlow", "FastAPI", "RAG"],
        ),
        (
            "tile-redrob-ranker.svg",
            "Redrob Ranker",
            "100K · CPU",
            "Adversarial-resistant ranker scoring 100k profiles offline on CPU with vectorized NumPy scoring.",
            ["Python", "NumPy", "NLP"],
        ),
    ]
    for tile in tiles:
        write_tile_svg(*tile)

    write_stack_svg()
    write_notizz_diagram()
    print("Generated all Swiss-editorial SVG assets.")


if __name__ == "__main__":
    main()
