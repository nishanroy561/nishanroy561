<div align="center">

# Nishan Roy

**AI Engineer · Distributed Systems · Full-Stack Developer**

Building deterministic AI systems, production backends, and real-time retrieval pipelines that ship.

[Portfolio](https://nishanroy.dev) · [LinkedIn](https://linkedin.com/in/nishanroy) · [Hugging Face](https://huggingface.co/nishanroy561) · [Email](mailto:nishanroy561@gmail.com)

</div>

---

## Open Source & Recognition

<p align="center">
  <a href="https://github.com/nishanroy561/Anvil"><img src="./profile/badges/ecwoc27-project-admin.gif" alt="ECWoC'27 Project Admin — Nishan Roy" height="290"/></a>
  &nbsp;&nbsp;
  <img src="./profile/badges/swoc-s7-contributor.gif" alt="Social Winter of Code Season 7 Contributor — Nishan Roy" height="290"/>
</p>

<p align="center">
  <sub>Project Admin for <a href="https://github.com/nishanroy561/Anvil"><b>Anvil</b></a> at <b>ECWoC'27</b> · Contributor at <b>Social Winter of Code (SWoC Season 7)</b></sub>
</p>

---

## About & What I Build

Currently an **AI Engineer Intern at FschoolAI** working on prompt caching, LLM evaluation pipelines, and inference optimization; previously **SWE Intern at Deep Duo Foundation** (*Best Intern*) and B.Tech ECE `'27` at **Narula Institute of Technology**, Kolkata. I care about deterministic evals over vibes, fast retrieval under real hardware constraints, clean API boundaries, and shipping software people actually use.

| Domain | What I Build | Core Tools |
| :--- | :--- | :--- |
| **Agentic AI & Evals** | Bounded tool harnesses, Pydantic contracts, CI-gated LLM regression suites, prompt caching | `Python`, `LangGraph`, `LangChain`, `Pydantic` |
| **Retrieval & NLP** | Hybrid BM25 + HNSW vector search, MinHash+LSH clustering, fine-tuned classifiers | `DistilBERT`, `HNSW`, `BM25`, `NumPy`, `TensorFlow` |
| **Production Backends & Voice** | High-throughput APIs, async pipelines, multilingual outbound telephony agents | `FastAPI`, `Express`, `Django REST`, `Twilio SIP`, `LiveKit` |
| **Full-Stack & Mobile** | Production web apps, visual node-based DAG editors, cross-platform Android clients | `Next.js`, `React`, `TypeScript`, `ReactFlow`, `Flutter` |

---

## Flagship Work

### Notizz AI — [Live App](https://notizzai.ddfrl.com)

Cross-platform AI news aggregator (Web & Android) running on a dual **Express + FastAPI** backend. Ingests live news feeds, clusters near-duplicate stories, scores sentiment and media bias, and verifies factual claims in real time.

```mermaid
flowchart LR
  A["News Feeds & Scrapers"] --> B["MinHash + LSH Clustering"]
  B --> C["DistilBERT Bias & Sentiment"]
  C --> D["TextRank + HNSW Fact-Check"]
  D --> E["Express API & Data Layer"]
  E --> F["Web Platform"]
  E --> G["Flutter Android"]
```

### QEVRITH — [Repository](https://github.com/nishanroy561/QEVRITH)

Bounded 4-tool Python coding-agent harness built with strict Pydantic contracts, workspace guardrails, deterministic Tier-0 eval suites, an interactive CLI, and Ollama/Docker support.

### Anvil — [Live App](https://anvil-hazel.vercel.app) · [Repository](https://github.com/nishanroy561/Anvil) · `ECWoC'27`

Self-hosted LLM observability and evaluation platform that traces AI requests, turns user complaints into structured test datasets, and gates CI pull requests based on quality scores.

---

## Selected Projects

| Project | What it does | Stack | Links |
| :--- | :--- | :--- | :--- |
| **ShipIntern** | Real-time AI internship search serving 250+ users; parses plain English into BM25-ranked, deduplicated listings | `Next.js`, `TypeScript`, `Gemini`, `BM25` | [Repo](https://github.com/nishanroy561/ShipIntern) · [Live](https://ship-intern.vercel.app) |
| **Priya Voice AI** | Outbound multilingual telephony agent handling Hindi, Telugu, and English calls with intent tracking & WhatsApp follow-ups | `LiveKit`, `Twilio SIP`, `Python` | [Repo](https://github.com/nishanroy561/ElevateBox-Assignment-Outpero) |
| **VectorShift DAG** | Visual node-based AI workflow editor connecting knowledge bases, LLMs, and branches into executable RAG pipelines | `ReactFlow`, `FastAPI`, `RAG` | [Repo](https://github.com/nishanroy561/vectorshift-pipeline-builder) · [Live](https://vectorshift-pipeline-builder-inky.vercel.app) |
| **Redrob Ranker** | Adversarial-resistant candidate ranker scoring 100,000 profiles offline on CPU with vectorized NumPy scoring | `Python`, `NumPy`, `NLP` | [Repo](https://github.com/nishanroy561/Data-AI-Challenge) |

<details>
<summary><b>More shipped repositories (10)</b> — Full-stack apps, ML/vision/audio, and embedded hardware</summary>
<br/>

- **[SupportIQ](https://github.com/nishanroy561/SupportIQ)** — Containerized support ticket platform (`Django REST`, `React 19`, `PostgreSQL`, `Gemini`) with auto-triage and analytics.
- **[DropoutDash](https://github.com/nishanroy561/DropDash-test-version)** ([live](https://drop-dash-test-version.vercel.app)) — AI-powered student dropout prediction and mentoring system with role-based dashboards.
- **[CareerForge](https://github.com/nishanroy561/CareerForge)** — Automated job & internship aggregator (`FastAPI`, `MongoDB`, `React`) with deduplication and filtering.
- **[WebWhiz.AI](https://github.com/nishanroy561/WebWhiz.AI-Your-AI-Powered-Web-Assistant)** — Real-time web Q&A assistant using `LangChain`, `Ollama`, `Bright Data MCP`, and `Streamlit`.
- **[Video Genre Classifier](https://github.com/nishanroy561/Video_Genre_Classifier)** — Deep-learning video genre classification pipeline with frame extraction, CLI, and FastAPI server.
- **[Audio Classifier](https://github.com/nishanroy561/Audio_Classifier)** — MFCC feature extraction and deep-learning audio genre classifier shipped as CLI and FastAPI service.
- **[Real-Time Emotion Detector](https://github.com/nishanroy561/Real-Time-Emotion-Detector)** — Real-time computer-vision facial emotion recognition pipeline in `Python` and `OpenCV`.
- **[MITRA Legal Assistant](https://github.com/nishanroy561/MITRA-legal-assistant)** — Legal assistance web platform for navigating legal information and workflows.
- **[Firefighting Bot](https://github.com/nishanroy561/Firefighting-Bot)** — Autonomous Arduino robot with 3 IR flame sensors, dual H-bridge drive, and servo water pump.
- **[Hand-Gesture & Sound-Controlled LED System](https://github.com/nishanroy561/Hand-Gesture-and-Sound-Control-LED-System)** — Embedded `C++` controller combining gesture and acoustic input for real-time LED actuation.

</details>

---

## Tech Stack

- **Languages:** `Python` · `TypeScript` · `JavaScript` · `Dart` · `C++`
- **Backend & Voice:** `FastAPI` · `Express` · `Node.js` · `Django REST` · `Twilio SIP` · `LiveKit`
- **AI, Agents & ML:** `LangChain` · `LangGraph` · `TensorFlow` · `DistilBERT` · `RAG` · `BM25` · `HNSW` · `MinHash+LSH` · `OpenCV`
- **Frontend & Mobile:** `Next.js` · `React` · `Tailwind CSS` · `ReactFlow` · `Flutter`
- **Data & Infra:** `PostgreSQL` · `MongoDB` · `Redis` · `Docker` · `AWS` · `GitHub Actions` · `n8n`

---

<p align="center">
  <sub>Open to AI Engineering &amp; Distributed Systems roles — <a href="https://nishanroy.dev">nishanroy.dev</a> · <a href="mailto:nishanroy561@gmail.com">nishanroy561@gmail.com</a></sub>
</p>
