import os
import sys
import asyncio
from pathlib import Path
from dotenv import load_dotenv
from anthropic import AsyncAnthropic, DefaultAioHttpClient

load_dotenv(Path(__file__).parent.parent / ".env")
sys.stdout.reconfigure(encoding="utf-8")

# ---------------------------------------------------------------------------
# Use case: Job Application Screener — Narrow vs. Better Coordinator Prompts
#
# Same pattern as narrow_task_decomposition/main.py, run on a real CV and a
# real job description (AI Engineer, energy sector).
#
# NARROW coordinator: runs a fixed list of three checks.
# BETTER coordinator: drafts a screening plan, audits it for gaps, and only
# then delegates to the screening_agent spoke.
# ---------------------------------------------------------------------------

model = "claude-haiku-4-5-20251001"

# ---------------------------------------------------------------------------
# Input data
# ---------------------------------------------------------------------------

JOB_POSTING = """\
Title: AI Engineer (Strategic Staffing Solutions, for a multinational energy provider)

The role: design, develop and deploy agentic AI solutions that improve data quality,
business processes and operational efficiency. Build full-stack AI applications,
agent-based workflows and a foundational AI Core platform with reusable services,
tools and orchestration capabilities. Work with business and technical teams to deliver
scalable, production-ready solutions on Microsoft Azure, integrated with enterprise
platforms such as SAP and Maximo.

Responsibilities:
- Design, develop and deploy AI-powered applications, agents and automated workflows.
- Build full-stack solutions: user interfaces, APIs, backend services, data pipelines.
- Develop agent orchestration, multi-agent workflows and human-in-the-loop processes.
- Build reusable AI platform components: agent frameworks, tool libraries, prompt
  management, knowledge retrieval and monitoring services.
- Develop RAG, vector search, semantic search and knowledge management solutions.
- Build data pipelines for ingestion, transformation, cleansing, enrichment, validation.
- Integrate AI solutions with SAP, Maximo, Documentum and Azure services.
- Maintain secure, reliable, scalable applications following enterprise architecture
  and Responsible AI practices.
- Implement testing, monitoring, observability and CI/CD for AI solutions.
- Work with stakeholders, architects and developers from initial design to production.
- Participate in Agile planning, technical reviews, documentation, improvement.

Must have:
- Bachelor's degree in Computer Science, Data Science, Software Engineering or related.
- 5+ years of software engineering, including 2+ years building AI-enabled applications.
- Hands-on experience with AI agents, orchestration frameworks, AI workflows or LLM apps.
- Strong Python and modern frontend frameworks such as React or Angular.
- Full-stack applications, APIs and backend services.
- RAG, vector search, semantic retrieval or knowledge management.
- Vector databases, plus good understanding of graph databases and knowledge graphs.
- Data engineering: ETL, data quality, profiling, cleansing, metadata management.
- Microsoft Azure, ideally AI Foundry, App Services, Functions, Storage, Data Factory
  or Databricks.
- Integrating AI applications with enterprise systems and data sources.
- Application security, enterprise governance and Responsible AI principles.
- Ability to independently drive work from design through delivery.
- Good communication with business and technical stakeholders.

Nice to have:
- Multi-agent systems and enterprise AI platforms.
- LangChain, LangGraph, Semantic Kernel, CrewAI or AutoGen.
- Azure OpenAI, custom agent tools, skills, plugins or MCP integrations.
- LLM evaluation, prompt testing, monitoring and performance optimisation.
- GitHub Enterprise, GitHub Copilot, Azure DevOps, CI/CD, IaC, DevSecOps.
- Ansible.
- SAP, Maximo, Documentum, Predix or other industrial platforms.
- Master data, asset management, maintenance and reliability processes.
- Energy, manufacturing, supply chain or other asset-intensive industries.

Terms: 50-60 EUR/hour, 12-month B2B or FTE contract with extension,
fully remote inside Lithuania, flexible hours."""

RESUME = """\
Michal Buczek — AI Engineer (Agentic AI, RAG & Enterprise Integration). Based in Poland.

SUMMARY
AI engineer building production agentic and RAG solutions (Python, Azure OpenAI,
Copilot Studio, n8n) integrated with enterprise systems such as SAP, with
human-in-the-loop controls, cost telemetry and error handling. 2 years in a Fortune
Global 500 insurance group. Strengths: business discovery, solution design and delivery
from design to production, AI training for non-technical teams.

TECHNICAL SKILLS
Agents & LLM: agent design, HITL, MCP, LangChain, LangGraph, prompt engineering,
Claude / OpenAI API, Azure OpenAI, Copilot Studio
RAG & Data: RAG, vector search (LanceDB, ChromaDB, Azure AI Search), Python data
pipelines (ingestion, normalization, cleansing), SQL
Azure & Dev: Azure AI Foundry, Entra ID, APIM, n8n, Python, JavaScript, Docker Compose,
Git / GitHub, Postman, Linux
Enterprise Integration: SAP (PI/PO, CPI / Integration Suite, FS-CD, FI), IDoc / RFC /
BAPI, REST / SOAP / OData / JDBC, ServiceNow, Jira, Tricentis Tosca

PROFESSIONAL EXPERIENCE
02.2026 – Present: AI Automation Architect, Amiri Systems
- Built B2B Smart Outreach on self-hosted n8n: Claude cascade (Haiku → Sonnet),
  per-call cost telemetry, compliance linting, HITL approval gate, 4-layer error
  handling across 58 integrations, delivered under milestone SoW.
- Generated outreach for 1,000+ leads: scraping, filtering, personalization
  (n8n, JavaScript).
- Ran SME discovery and process mapping; designed and delivered AI trainings for
  non-technical teams (BUR / PARP-listed provider).

11.2024 – Present: SAP Integration Consultant, Ergo Technology & Services / Ergo Hestia
- Built RAG assistant for SAP support teams: Python pipeline normalizing ITSM tickets
  (1.5k incidents, 7.3k problems, 11k links), cites ticket IDs, never guesses.
  50+ users, ~50% less incident resolution time.
- Built SOC alert-triage AI agent: QRadar / SAP ETD alerts to Excel report, AlertId
  deduplication, anti-hallucination guards.
- Built KSeF e-invoicing compliance chatbot: Copilot Studio on Teams, user interviews,
  testing, knowledge base.
- Deployed and tested external AI documentation tool (Entra ID / APIM, MCP, Confluence,
  Jira) used to verify SAP FS-CD design documents.
- Trained 30+ employees on practical AI tooling.
- Maintain PI/PO integrations, contribute to PI/PO to CPI migration (iFlows, mappings,
  XSLT) in a regulated insurance landscape (FS-CD, FI).

09.2025 – 04.2026: Co-Founder, OKO Global (B2B SaaS, AI)
- Co-founded AI supplier-verification SaaS: product scope, MVP, accelerator pitching.
  Top 4 of 30 at Unicorn Hub.
- Led 50+ customer interviews in Poland and China.

Earlier: Supplier Procurement, Mal-Sped (2025) | Web Developer, 1flowww (2023–24) |
Logistics Specialist, Müller Pneus, DE (2023)

KEY PROJECTS
- B2B Smart Outreach (n8n, Claude API, ElevenLabs API, JavaScript, Docker Compose,
  Caddy, Linux VPS, Git): deployed on Linux VPS with SPF / DKIM / DMARC, domain
  warm-up and inbox rotation.
- SAP Support RAG Assistant (Python, LanceDB, Copilot Studio, SharePoint).
- OKO Global (API-first architecture, MCP servers, RAG): EU–China trade risk analysis
  platform, RAG risk scoring exposed via MCP servers.

EDUCATION
- MSc Information Security, Rzeszów University of Technology (2025–2027, in progress)
- MSc Project Management (2022–2024) and BSc Internal Security (2019–2022),
  Rzeszów University of Technology
- Erasmus+ Porto (2023–24); HUST Wuhan, AI Robotics course (2024)

CERTIFICATIONS & LANGUAGES
SAP Certified Integration Developer (C_CPI_2506); SAP Certified Generative AI Developer
(C_AIG_2604); Claude Certified Architect – Foundations (in progress); Google Project
Management Certificate; TOEIC C1.
Polish native, English C1, German basic, Chinese HSK2.

ADDITIONAL INFORMATION FROM THE CANDIDATE (not all of it is in the CV)
- SAP support RAG assistant: deployed on GitHub and reusable by other teams. Creates
  Jira / ServiceNow tickets from within the agent with human-in-the-loop confirmation,
  so no ticket is created without approval. Used by ~50 people across 3–4 teams,
  ~50% shorter incident resolution time.
- SOC alert-triage agent: end-to-end solution in Power Apps, with Python for file
  processing and normalization. Extracts alert data from emails (QRadar, SAP ETD),
  maps and converts it to CSV, deduplicates by AlertId, produces an Excel report.
- Smart Outreach: lead-handling system with a triage step and model cascade to save
  tokens; dashboard with live preview and token usage measurement; hard-stop gates and
  HITL approval gates (sending is a hard-coded function that requires confirming data
  in the relevant tables); regression tests after each new function, automated scenario
  tests, 100+ test cases run on the state machine before handover.
- OKO Global: co-founded with other developers; platform for supplier management and
  verification (reliability, legitimacy, industry certificates), focused on companies
  from China; multiple data sources and AI scoring; 50+ companies interviewed; reached
  MVP; the candidate no longer works on it; a China-sourcing company uses the solution.
- Hands-on: requirements gathering, solution design, implementation, deployment and
  testing, including guardrails and approval gates. Manages Jira and ServiceNow tickets,
  documents in Confluence, manages changes, resolves production incidents and problems,
  often together with other teams.
- SAP: agents work on SAP-related data (FS-CD incident and problem history, SAP ETD
  alerts, FS-CD design documentation via an MCP-connected tool). Uses SAP GUI scripting
  to extract monitoring logs. Has built AI solutions in SAP AI Core and AI Launchpad
  on BTP. Maintains PI/PO integrations and contributes to the CPI migration.
- Azure: has built simple solutions, handles AI model deployments, and exposes APIs
  from Azure AI Foundry to attach to agents."""

# ---------------------------------------------------------------------------
# Spoke system prompts — same for both coordinators
# ---------------------------------------------------------------------------

SCREENING_AGENT_PROMPT = """You are a specialist hiring analyst. You will be given a specific
screening question about a candidate along with the job posting and resume.

Answer the question in 2-4 focused sentences. Be concrete and specific to this candidate.
Use only facts stated in the resume. If there is no evidence for a requirement, say so
instead of assuming it. Refer to the person as "the candidate"."""

# ---------------------------------------------------------------------------
# Tool schema — a single flexible spoke both coordinators use
# ---------------------------------------------------------------------------

tools = [
    {
        "name": "screening_agent",
        "description": (
            "Runs a specialist screening agent on one specific angle of candidate fit. "
            "Call once per screening dimension with a focused question. "
            "Each call receives the full job posting and resume."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "question": {
                    "type": "string",
                    "description": "The specific screening question to evaluate",
                }
            },
            "required": ["question"],
        },
    }
]


async def call_screening_agent(client, question: str, job_posting: str, resume: str) -> str:
    r = await client.messages.create(
        model=model,
        max_tokens=400,
        system=SCREENING_AGENT_PROMPT,
        messages=[{"role": "user", "content": (
            f"QUESTION: {question}\n\n"
            f"JOB POSTING:\n{job_posting}\n\n"
            f"RESUME:\n{resume}"
        )}],
    )
    return r.content[0].text


# ---------------------------------------------------------------------------
# NARROW coordinator — fixed checklist, no gap-checking
# ---------------------------------------------------------------------------

NARROW_COORDINATOR = """You are a job application screening coordinator.

Screen this candidate by running the following checks using the screening_agent tool:
1. Keyword match — do required skills appear in the resume?
2. Experience depth — does the candidate's background match the seniority level?
3. Red flags — are there disqualifying signals (gaps, job hopping, seniority mismatch)?

After all checks, synthesize a final HIRE / MAYBE / PASS recommendation."""

# ---------------------------------------------------------------------------
# BETTER coordinator — self-reflection step + domain checklist
# ---------------------------------------------------------------------------

BETTER_COORDINATOR = """You are a job application screening coordinator.

When screening a candidate:

1. Generate an initial list of screening angles
2. Ask yourself: what perspectives, stakeholders, or dimensions are missing?
3. Add screening angles to cover those gaps
4. Only then begin delegating to the screening_agent tool

For hiring decisions specifically, consider:
- technical skills AND soft skills / working style
- hard requirements AND nice-to-haves — and the trade-off between them
- what the candidate has done AND how they've grown over time
- fit for the role today AND potential to grow into expanded scope
- risks and red flags AND compensating strengths that offset them
- the candidate's perspective — compensation expectations, motivations, timeline
- team and culture fit, not just individual contributor capability
- eligibility — location, contract terms, degree and other formal requirements

After all screening angles are covered, synthesize a final HIRE / MAYBE / PASS
recommendation, then list the most useful honest improvements to the CV for this role."""


async def run_coordinator(
    client, coordinator_prompt: str, label: str,
    job_posting: str, resume: str
) -> list[str]:
    print(f"\n{'='*60}")
    print(label)
    print(f"{'='*60}")
    print("Screening angles delegated:\n")

    messages = [{"role": "user", "content": (
        f"Please screen this application.\n\n"
        f"JOB POSTING:\n{job_posting}\n\n"
        f"RESUME:\n{resume}"
    )}]

    delegated: list[str] = []
    step = 0

    while step < 30:
        step += 1
        response = await client.messages.create(
            model=model,
            max_tokens=4096,
            system=coordinator_prompt,
            tools=tools,
            messages=messages,
        )

        if response.stop_reason == "tool_use":
            tool_results = []
            for block in response.content:
                if block.type == "tool_use" and block.name == "screening_agent":
                    question = block.input["question"]
                    delegated.append(question)
                    print(f"  [{len(delegated):2d}] {question}")

                    result = await call_screening_agent(client, question, job_posting, resume)
                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": result,
                    })

            messages += [
                {"role": "assistant", "content": response.content},
                {"role": "user",      "content": tool_results},
            ]
            continue

        final = "\n".join(b.text for b in response.content if b.type == "text")
        print(f"\nFinal recommendation:\n{final}")
        if response.stop_reason != "end_turn":
            print(f"[WARN] Stopped early: {response.stop_reason}")
        break
    else:
        print("[WARN] Reached step limit.")

    return delegated


def coverage_report(narrow_qs: list[str], better_qs: list[str]) -> None:
    # Rough keyword match on the delegated questions, not a semantic evaluation.
    dimensions = [
        ("technical / hard skill match",           ["skill", "python", "react", "azure", "rag", "technical", "required"]),
        ("experience depth / seniority",           ["depth", "senior", "experience", "level", "scope"]),
        ("red flags / disqualifiers",              ["red flag", "gap", "hop", "disqualif", "concern"]),
        ("location / contract / degree",           ["location", "lithuania", "contract", "degree", "eligib"]),
        ("soft skills / working style",            ["soft", "communication", "collaborat", "working style", "team"]),
        ("growth trajectory / potential",          ["growth", "trajectory", "potential", "progression", "future"]),
        ("nice-to-haves and trade-offs",           ["nice", "trade", "bonus", "preferred", "optional"]),
        ("compensation / motivation / timeline",   ["compensation", "salary", "motiv", "timeline", "expectation"]),
        ("team / culture fit",                     ["culture", "team fit", "team dynamic", "environment"]),
        ("compensating strengths for gaps",        ["compensating", "offset", "strength", "despite", "mitigat"]),
    ]

    def covered(qs: list[str], keywords: list[str]) -> bool:
        combined = " ".join(qs).lower()
        return any(kw in combined for kw in keywords)

    print(f"\n{'='*60}")
    print("COVERAGE COMPARISON")
    print(f"{'='*60}")
    print(f"\n  Narrow coordinator:  {len(narrow_qs):2d} screening angles")
    print(f"  Better coordinator:  {len(better_qs):2d} screening angles\n")
    print(f"  {'Dimension':<45} {'Narrow':>8} {'Better':>8}")
    print(f"  {'-'*45} {'-'*8} {'-'*8}")

    missed_narrow = 0
    missed_better = 0
    for label, keywords in dimensions:
        in_narrow = covered(narrow_qs, keywords)
        in_better = covered(better_qs, keywords)
        missed_narrow += not in_narrow
        missed_better += not in_better
        print(f"  {label:<45} {'✓' if in_narrow else '✗':>8} {'✓' if in_better else '✗':>8}")

    print(f"\n  Narrow coordinator missed {missed_narrow}/{len(dimensions)} dimensions.")
    print(f"  Better coordinator missed {missed_better}/{len(dimensions)} dimensions.")


async def main() -> None:
    async with AsyncAnthropic(
        api_key=os.environ.get("ANTHROPIC_API_KEY"),
        http_client=DefaultAioHttpClient(),
    ) as client:

        print("Candidate: Michal Buczek — AI Engineer application")
        print()
        print("Both coordinators use the same screening_agent spoke.")
        print("The only difference is the coordinator system prompt.")
        print("Watch which angles each one thinks to cover.")

        narrow_qs = await run_coordinator(
            client, NARROW_COORDINATOR,
            "NARROW COORDINATOR  (fixed checklist, no gap-checking)",
            JOB_POSTING, RESUME,
        )

        better_qs = await run_coordinator(
            client, BETTER_COORDINATOR,
            "BETTER COORDINATOR  (self-reflection + domain checklist)",
            JOB_POSTING, RESUME,
        )

        coverage_report(narrow_qs, better_qs)


asyncio.run(main())
