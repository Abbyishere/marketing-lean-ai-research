# Integrating Artificial Intelligence and Lean Management to Improve Customer Journeys and Customer Value

Initial version: **2026-12-25**. Separate project: **Journal-Marketing-Lean-AI**.
Repository: [Abbyishere/marketing-lean-ai-research](https://github.com/Abbyishere/marketing-lean-ai-research) (private).

<!-- REVIEW COMMENT: clone โครงสร้างการทำงาน แยกจาก Journal และโฟลเดอร์ Friend ทั้งหมด; เนื้อหาใหม่ตาม customer journey/customer value -->

This is a new research starter, not a completed literature review, verified research gap or empirical paper. The user selected **AI and Lean Management for customer journey/customer value**. Authorship, advisor, institution, industry partner and venue remain unconfirmed. Original Journal files, history and staged work remain in their original project.

## 0. Project configuration

README is the project-specific source of truth. The first YAML fence contains the same 16 keys in the same order/types as Journal; list sizes remain 5 research questions, 6 venue slots and 3 Thai-review rules. The supported syntax is double-quoted JSON strings and indented lists within a YAML fence, not arbitrary YAML.

```yaml
AUTHORS: "Researcher name pending confirmation"
AUTHOR_TH: "รอยืนยันชื่อผู้วิจัย"
THEORY_NAME: "UNSELECTED — compare evidence-supported customer journey, customer value and process-improvement explanations before adopting a framework; no newly validated theory claimed."
CORE_FUNCTIONAL_LAW: "NONE — no functional law, confirmed causal pathway, hypothesis or treatment effect is established. Distinguish operational efficiency, customer effort, perceived value, satisfaction and observed behavior."
RESEARCH_TOPIC: "Integrating Artificial Intelligence and Lean Management to Improve Customer Journeys and Customer Value"
RESEARCH_TOPIC_TH: "การบูรณาการ AI และ Lean Management เพื่อปรับปรุง Customer Journey และ Customer Value"
CHAPTER_AND_SCOPE_FREEZE: "UNLOCKED — initial marketing research project; context, theory, hypotheses, partner access, measures, sample and ethics remain pending literature and researcher review."
CHAPTER_SCOPE_ARRANGEMENT: "Literature review → concept matrix → closest-prior-art and gap review → provisional conceptual model → evaluation design → researcher/advisor approval. Shared own article content in IEEE and Elsevier layouts; independent thesis scaffold. One marketing research project, no inherited second-PhD study."
EMPIRICAL_LABORATORY_SETTING: "PROPOSED — choose one bounded customer journey in a service, retail or digital business. Map touchpoints and handoffs; define a specific AI-supported task and Lean redesign. Consider cases and process records before a justified experiment, staged implementation or longitudinal comparison. A factorial AI/no-AI × Lean/no-Lean comparison is an optional design to distinguish integration from either component. No recruitment or data collection is approved."
CORE_PARADIGM_STANCE: "Marketing and customer experience research with explicit organizational-process context. Separate customer-level and team/process-level observations; distinguish complementarity, association and randomized effects. Customer value and process efficiency may diverge."
CENTRAL_RESEARCH_PROBLEM: "Under what conditions can integrating a specified AI capability with Lean redesign of customer-facing work improve a bounded customer journey and customer value, compared with existing practice or either component alone, without shifting hidden effort, errors or loss of control to customers?"
CARDINAL_PRINCIPLE: "Reduced processing time is not automatically greater customer value; clicks are not successful journeys; satisfaction, perceived value, retention intention and actual retention are distinct. No automatic AI benefit, unsupported novelty, causal mediation or fabricated results. Researcher validation remains explicit."
PRIMARY_RESEARCH_QUESTIONS:
  - "RQ0 — What does verified literature establish about AI, Lean redesign, customer journey frictions and customer value, and which closest studies or counterexamples limit a defensible gap?"
  - "RQ1 — Which touchpoint, handoff and rework frictions matter to customers and staff in the selected journey, and how should their importance be measured?"
  - "RQ2 — Does the proposed integration change journey performance or perceived customer value relative to a justified comparator, and can its contribution be distinguished from AI-only or Lean-only changes?"
  - "RQ3 — How do proposed changes in effort, reliability, responsiveness or perceived control relate to customer value and behavior? Treat measured pathways as associations unless causal identification is justified."
  - "RQ4 — Under what conditions do complexity, customer needs, staff capability, AI errors or implementation burden limit or reverse the proposed benefits?"
TARGET_JOURNALS:
  - "UNSELECTED — Marketing venue pending contribution and verified fit"
  - "RESERVED — customer experience or service research candidate"
  - "RESERVED — marketing management candidate"
  - "RESERVED — business research candidate"
  - "RESERVED — process/service management candidate"
  - "RESERVED — interdisciplinary candidate; metric and year unverified"
THAI_REVIEW_COPY:
  - "ON DEMAND ONLY — do not generate Thai PDFs or HTML summaries unless requested."
  - "English sources and own PDFs are the default research outputs; Thai review notes retain technical English terms."
  - "Any requested translated review copy is internal and does not establish submission or human verification."
LOGGING_STANDARD: "Record substantive research decisions in CONSOLE.md, .log/research-log.md and irb/AI_USE_LOG.md; keep build logs separate. Record DOI, source URL, exact page/section, FT/AB/NR and pending researcher verification. Use separate versioned CR, own clean PDFs and real change reports; never publish downloaded reference PDFs."
```

> **REVIEW COMMENT — AUTHORS / AUTHOR_TH:** ยังไม่ย้ายรายชื่อผู้วิจัยหรือ advisor จากงานเดิม; รอยืนยันเจ้าของงานนี้
> **REVIEW COMMENT — RESEARCH_TOPIC / RESEARCH_TOPIC_TH:** ใช้ขอบเขตที่ผู้ใช้เลือก: customer journey และ customer value
> **REVIEW COMMENT — THEORY_NAME / CORE_FUNCTIONAL_LAW:** ไม่ตั้ง theory หรือสมการก่อนตรวจหลักฐาน
> **REVIEW COMMENT — CHAPTER_AND_SCOPE_FREEZE / CHAPTER_SCOPE_ARRANGEMENT:** ตั้งโปรเจกต์ใหม่และเก็บลำดับ LR → matrix → gap → model → evaluation
> **REVIEW COMMENT — EMPIRICAL_LABORATORY_SETTING:** เริ่มจาก journey ที่จำกัดขอบเขต; ไม่ล็อก sample หรืออนุญาตเก็บข้อมูล
> **REVIEW COMMENT — CORE_PARADIGM_STANCE / CENTRAL_RESEARCH_PROBLEM:** เน้น Marketing และแยกระดับ customer/process
> **REVIEW COMMENT — CARDINAL_PRINCIPLE:** ไม่ถือว่า efficiency เท่ากับ customer value หรือ AI มีผลดีเสมอ
> **REVIEW COMMENT — PRIMARY_RESEARCH_QUESTIONS:** RQ0 ตรวจหลักฐาน; RQ1 ระบุ friction; RQ2 เปรียบเทียบ integration; RQ3 แยก association; RQ4 ตรวจ boundaries
> **REVIEW COMMENT — TARGET_JOURNALS:** ยังไม่มี venue หรือ quartile ที่ยืนยันสำหรับหัวข้อใหม่
> **REVIEW COMMENT — THAI_REVIEW_COPY / LOGGING_STANDARD:** คงงานวิจัยภาษาอังกฤษและ traceability; Thai PDF เฉพาะเมื่อสั่ง

## Working scope

Choose one journey before proposing a broad transformation: for example, onboarding, purchase assistance, service recovery or support resolution. The initial question concerns whether a specific AI-supported activity and Lean process redesign improve customer-relevant outcomes. Operational indicators and customer value are evaluated separately. A process that is faster for the firm may transfer effort or uncertainty to the customer; that possibility is a proposed rival, not an established finding in this project.

## Structure and entry points

| Path | Purpose |
|---|---|
| `AGENTS.md`, `.agents/skills/` | Generic research safeguards and methods |
| `journal/` | Six-chapter research scaffold and shared citation registry |
| `deliverables/own-research/article-shared/` | One article body for IEEE and Elsevier wrappers |
| `deliverables/own-research/paper1/`, `elsevier/`, `thesis/` | Independent own manuscript formats |
| `literature/`, `ranking/`, `review/` | New source notes, access/metric registers, concept/gap traceability |
| `analysis/`, `irb/` | Planned evaluation and ethics/disclosure |
| `present/` | Reserved presentation directory; no presentation built |
| `deliverables/own-research/versions/` | Immutable own-PDF checkpoints and hashes |

```sh
./build.sh --dry-run --all
./build.sh --all
./build.sh --target paper1
./build.sh --target elsevier
./build.sh --target thesis
python3 journal/sync_readme_config.py
```

Builds require Python3 and an existing TeX installation with latexmk/pdflatex/IEEEtran/elsarticle. They make no network calls or automatic dependency installations. IEEE/Elsevier are layouts of the same proposal; no target journal is selected. The thesis is a generic research scaffold, not certified university formatting. The bibliography is empty until sources are independently verified; there are no invented references or results.

## Checkpoint workflow

Read `WORKFLOW.md` and `review/CR-initial.md`. First-version metadata records that no previous PDF exists; no fake highlight diff is produced. Future checkpoints include an own clean PDF and an actual marked/change-report PDF tied to previous/source commits. Only authorized own source/notes/manifests/versioned own PDFs enter the private repository. Reference PDFs, credentials, unrelated data and compiler artifacts remain local. No journal submission, recruitment or external contact is authorized by this setup request.
