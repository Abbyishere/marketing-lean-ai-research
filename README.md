# Neural Brain Systems and Generative AI Advertising: A Tri-Network NeuroIS Theory of Reward Valuation, Salience Switching, Executive Discounting, and Mentalizing Resonance

> **Standard Researcher Operating Rules:** See [`AGENTS.md`](AGENTS.md) (L99 Q1 Research Agent — IT Management / Information Systems).  
> **Master Manuscript & Deliverables:** Master English LaTeX manuscript in [`journal/journal.pdf`](journal/journal.pdf) *(all `.html` summaries and `journal-th.pdf` are suspended / on-demand only per [`AGENTS.md`](AGENTS.md) §2.14)*.  
> **Working, Task, Console & AI Disclosure Logs:** Per-execution task summary (no history) in [`TODO.md`](TODO.md); substantive journal log in [`CONSOLE.md`](CONSOLE.md); working log in [`.log/research-log.md`](.log/research-log.md); AI Disclosure Log in [`irb/AI_USE_LOG.md`](irb/AI_USE_LOG.md).

---

## 0. Project-Specific Configuration (Read First in Every Session)

> **Compiled into the manuscript:** `RESEARCH_TOPIC`, `AUTHORS`, and `TARGET_JOURNALS` below feed the title page of [`journal/journal.pdf`](journal/journal.pdf) via [`journal/sync_readme_config.py`](journal/sync_readme_config.py) on every `./build.sh` run. Edit them here, never in `journal.tex`.

```yaml
AUTHORS: "ObAb, Associate Professor Supaporn Kiattisin, PhD"
AUTHOR_TH: ", รองศาสตราจารย์ ดร.สุภาภรณ์ เกียรติสิน"
THEORY_NAME: "Theory of Tri-Network Neural Valuation in Generative AI Advertising (TTNV)"
CORE_FUNCTIONAL_LAW: "P_eff = f(V, M | S, C) — Ventral Reward Valuation (V) and Mentalizing Resonance (M), dynamically gated by Salience & Anomaly Switching (S) and Cognitive Executive Discounting (C)"
RESEARCH_TOPIC: "Neural Brain Systems and Generative AI Advertising: A Tri-Network NeuroIS Theory of Reward Valuation, Salience Switching, Executive Discounting, and Mentalizing Resonance"
RESEARCH_TOPIC_TH: "ระบบโครงข่ายประสาทสมองกับการโฆษณาที่สร้างด้วยปัญญาประดิษฐ์เชิงรู้สร้าง: ทฤษฎี NeuroIS แบบสามโครงข่ายของการประเมินคุณค่ารางวัล การสลับโครงข่ายความเด่นชัด การลดทอนเชิงบริหาร และการสั่นพ้องของการอนุมานจิตใจ"
CHAPTER_AND_SCOPE_FREEZE: "UNLOCKED — Active development of Theory of Tri-Network Neural Valuation in Generative AI Advertising (TTNV)"
CHAPTER_SCOPE_ARRANGEMENT: "Generalizable NeuroIS Theory & Multimodal Experimental Architecture across Chapters 1–4: Chapter 1 (§1.1–§1.4 Macro-Meso-Micro Funnel, Root-Assumption Problematization, RQs, Contributions); Chapter 2 (2022–2026 Thematic Synthesis & SLR Matrix); Chapter 3 (Formal TTNV Mathematical & Hypotheses Model H1–H7); Chapter 4 (2x2x2 Multimodal EEG + fNIRS + Eye-Tracking + Behavioral Choice Design & PLS-SEM + NCA/cIPMA + MGA Pipeline)"
EMPIRICAL_LABORATORY_SETTING: "Controlled Multimodal NeuroIS Laboratory Experiment (Simultaneous High-Density EEG + Prefrontal-Parietal fNIRS + Eye-Tracking + Incentivized Behavioral Choice, N = 160 participants x 24 counterbalanced ad trials = 3,840 trial observations) paired with Out-of-Sample Digital Ad Validation Cohort (N = 480)"
CORE_PARADIGM_STANCE: "First-Principles NeuroIS Theory Building & Experimental Validation (Gregor Type IV Explanatory & Predictive Theory informing Human-Centric GenAI Design) — grounded in NeuroIS Foundations (Dimoka et al. 2011, 2012; vom Brocke et al. 2020), Triple-Network Brain Architecture (Menon 2011), Neural Subjective Valuation & Neuroforecasting (Knutson et al. 2007; Bartra et al. 2013; Venkatraman et al. 2015), Persuasion & Social-Mentalizing Neuroscience (Falk & Scholz 2018; Gray et al. 2007), Persuasion Knowledge & Production-Based Disclosure Theory (Friestad & Wright 1994; Dineva & Acar 2026), and Dual Sufficiency-Necessity Logic (Dul 2016; Hauff et al. 2024)"
CENTRAL_RESEARCH_PROBLEM: "How do interacting human neural brain networks—specifically ventral reward valuation, insular-cingulate salience switching, prefrontal executive discounting, and temporoparietal-medial mentalizing circuits—dynamically process and gate the persuasive effectiveness of AI-generated advertising across perceptual optimization, provenance disclosure, and human–AI co-creative framing?"
CARDINAL_PRINCIPLE: "Generative AI Ad Persuasion != Unitary Conscious Attitude; Perceptual Reward Valuation (V) Decouples from Provenance-Gated Mentalizing (M) via Salience-Triggered Executive Discounting (S -> C)"
PRIMARY_RESEARCH_QUESTIONS:
  - "RQ0: How can consumer neurocognitive processing of AI-generated advertising be rigorously conceptualized and operationalized in Information Systems without committing single-region reverse-inference overreach?"
  - "RQ1: How do Algorithmic Perceptual Fluency (FLU), AI Provenance Disclosure (DSC), and Human–AI Co-Creative Role Framing (HAF) differentially modulate Ventral Reward Valuation (V), Salience & Anomaly Switching (S), Cognitive Executive Discounting (C), and Mentalizing & Communicative Resonance (M)?"
  - "RQ2: To what extent do Ventral Reward Valuation (V) and Mentalizing & Communicative Resonance (M) operate not merely as additive predictors, but as non-compensatory necessary neural bottlenecks (NCA) for Brand Trust (TRUST) and Incentivized Behavioral Conversion (CONV) across agentic versus communal advertising appeals?"
  - "RQ3: Do multimodal cortical neurophysiological markers (EEG N200/P300/FAA and fNIRS prefrontal–temporoparietal hemodynamic oxygenation and functional connectivity) explain incremental out-of-sample variance (PLSpredict) in behavioral ad conversion beyond conscious self-reported ad evaluations?"
  - "RQ4: How do advertising appeal framing (agentic competence vs. communal warmth) and individual AI skepticism moderate tri-network neural coupling and downstream conversion?"
TARGET_JOURNALS:
  - "Information Systems Research"
  - "MIS Quarterly"
  - "International Journal of Information Management"
  - "Journal of Management Information Systems"
  - "Decision Support Systems"
  - "Computers in Human Behavior"
THAI_REVIEW_COPY:
  - "STATUS: SUSPENDED / ON-DEMAND ONLY (per AGENTS.md §2.14) — Do NOT generate, compile, or re-sync journal-th.pdf (or any .html summary/review files) unless explicitly requested by the author."
  - "PURPOSE: When explicitly requested, journal-th.pdf serves as a Thai reading copy for internal review only (author, advisor, committee). It is NOT a submission manuscript and is never sent to journals; journal/journal.pdf (English) is the sole master."
  - "TERMINOLOGY: academic jargon, brain network/region names, construct names and codes (NeuroIS, TTNV, FLU, DSC, HAF, V, S, C, M, TRUST, CONV, vmPFC, dlPFC, dmPFC, dACC, IFG, TPJ, rAG, VS, NAcc, EEG, fNIRS, fMRI, ERP, N200, P300, FAA, PLS-SEM, NCA, cIPMA, MICOM, MGA), and method terms stay in English (AGENTS.md TERMINOLOGY_RULE)."
LOGGING_STANDARD: "Research Substance Only — STRICTLY FORBIDDEN to log operational workspace chores, context maintenance, file renaming, HTML formatting/translation, git actions, or skill updates"
```

---

## 1. First-Principles Ontological Motivation: How Do Human Neural Brain Systems Process AI-Generated Advertising?

### 1.1 The Empirical Paradox of Generative AI Advertising (`2023–2026`)
Multimodal Generative Artificial Intelligence (`GenAI`)—spanning text-to-image diffusion architectures, synthetic video generators, and large language models—has shifted algorithmic systems from *targeting and placing* human-crafted advertisements to *autonomously synthesizing* persuasive visual, semantic, and audiovisual creatives at scale (`Huh et al., 2023`; `Kshetri et al., 2024`). Yet contemporary empirical investigations across Information Systems, digital marketing, and consumer psychology report a striking **empirical divergence**:
1. **Superior Perceptual & Engagement Performance When Undisclosed or Functionally Framed:** Large-scale benchmarks evaluating leading text-to-image models across more than 254,400 human ratings and 173,000 live digital ad impressions demonstrate that AI-generated visual advertisements match or surpass human-created marketing imagery in perceived quality, realism, and aesthetics, achieving up to **50% higher live click-through rates (`CTR`)** than professional stock photography (`Hartmann et al., 2025`). Similarly, AI-generated advertisements perform favorably under *agentic* (competence- and task-focused) appeals (`Chen et al., 2024`), and explicit AI labels can even exert a direct curiosity or transparency lift on short-form video engagement intentions (`Chen et al., 2025`).
2. **Evaluative Devaluation, Empathic Collapse, & Quality Discounting Under Provenance Salience:** Conversely, when audiences become aware or are explicitly informed via production-based disclosures (`Dineva & Acar, 2026`) that creative stimuli or advertisements were generated by AI, consumers systematically lower perceived content quality (`Chen et al., 2025`), penalize identical creative works (`Zhang et al., 2025`), and exhibit diminished empathy, emotion perception, anticipatory guilt, and prosocial/communal persuasion (`Arango et al., 2023`; `Chen et al., 2024`).

### 1.2 Contextual Limits of Unitary Self-Report Models & The NeuroIS Imperative
Within behavioral Information Systems and advertising research, consumer response to AI-generated advertising has been examined almost exclusively through **post-exposure, conscious self-report questionnaires** grounded in cognitive appraisal frameworks such as the Persuasion Knowledge Model (`Friestad & Wright, 1994`; `Dineva & Acar, 2026`), Heuristic–Systematic Processing (`Chen et al., 2025`), and Mind Perception Theory (`Gray et al., 2007`; `Chen et al., 2024`). While post-exposure self-reports are well suited within the contextual boundary (`Whetten, 1989`) of capturing *declarative, post-hoc attitude rationalizations*, problematizing their root methodological and ontological assumption (`Alvesson & Sandberg, 2011`) exposes two structural blind spots when applied to synthetic persuasive media:
- **Temporal & Subconscious Blindness:** Persuasive media processing unfolds across sub-second electrophysiological cascades (`100–600 ms`) and parallel cortical–subcortical networks that precede—and frequently diverge from—retrospective verbal introspection, which is susceptible to normative *algorithm aversion* (`Dietvorst et al., 2015`) and social-desirability editing (`Dimoka et al., 2011, 2012`; `vom Brocke et al., 2020`).
- **Network Decoupling vs. Unitary Evaluation:** Recent dual-imaging (`EEG + fNIRS`) neuroscience evidence outside commercial advertising (`Zhang et al., 2025`) demonstrates that labeling identical artworks as AI-generated versus human-created attenuates early `P300` attentional/valuation potentials and weakens functional connectivity between the inferior frontal gyrus (`IFG`) and right angular gyrus (`rAG`). Extending this insight from static art evaluation to configurable **Generative AI Advertising IT Artifacts** requires a dedicated **NeuroIS theory** (`Gregor, 2006` Type IV) explaining how controllable artifact parameters—*algorithmic perceptual optimization*, *production-based provenance disclosure*, and *human–AI co-creative framing* (`Cui et al., 2025`; `Demsar et al., 2025`)—reconfigure large-scale human brain networks to govern real-world persuasion.

### 1.3 Formal Ontological Definition & Reverse-Inference Safeguards
To avoid naive single-region reverse inference (`Dimoka et al., 2011, 2012`; `Bartra et al., 2013`), the **Theory of Tri-Network Neural Valuation in Generative AI Advertising (`TTNV`)** anchors its constructs in **interacting large-scale brain systems** (`Menon, 2011`; `Falk & Scholz, 2018`) paired with orthogonal experimental manipulations:

> **Tri-Network Neural Valuation of Generative AI Advertising** is defined as *the dynamic neurocognitive process through which exposure to a synthetically generated persuasive IT artifact recruits bottom-up hedonic and perceptual reward valuation (`Ventral Reward Valuation`, `V`) alongside social-communicative intent simulation (`Mentalizing & Communicative Resonance`, `M`), subject to conflict-triggered switching (`Salience & Anomaly Switching`, `S`) that mobilizes top-down source skepticism (`Cognitive Executive Discounting`, `C`).*

| Related Paradigm | Core Analytical Focus | Why `TTNV` (`NeuroIS`) Establishes a Distinct Discriminant Boundary |
| :--- | :--- | :--- |
| **Post-Exposure Behavioral GenAI Ad Studies** | Conscious post-hoc ratings of ad attitude, perceived quality, and intention (`Chen et al., 2024, 2025`; `Arango et al., 2023`) | Captures declarative rationalizations after sub-second conflict resolution has already occurred; cannot observe simultaneous high `V` (visual reward) and suppressed `M` (mentalizing) or self-report–neural divergence. |
| **Classical Advertising Neuroforecasting** | `vmPFC / VS` neural prediction of human-produced TV/print ad elasticities (`Venkatraman et al., 2015`; `Knutson et al., 2007`) | Assumes human communicative authorship; omits synthetic **production-based provenance gating** (`S -> C`) and non-sentient **mind-perception decoupling** (`M` collapse). |
| **Unitary Algorithm Aversion** | Blanket conscious discounting of algorithmic outputs after error or disclosure (`Dietvorst et al., 2015`) | Predicts uniform rejection of AI outputs, failing to explain why undisclosed or agentic GenAI ads achieve superior `CTR` (`Hartmann et al., 2025`) or direct curiosity engagement (`Chen et al., 2025`). |
| **Single-Region Localizationism** | Mapping one psychological state to one isolated brain voxel (vulnerable to reverse inference) | `TTNV` models **network-level coupling and switching** (`Menon, 2011`; `Zhang et al., 2025`) validated via orthogonal $2 \times 2 \times 2$ experimental factors and multimodal `EEG + fNIRS` triangulation (`Dimoka et al., 2012`). |

### 1.4 Biophysical Measurement Boundary (`Cortico-Subcortical Theory` vs. `Cortical EEG + fNIRS Operationalization`)
A rigorous `NeuroIS` design explicitly states the biophysical depth limits of its neuroimaging instruments upfront (`Dimoka et al., 2012`):
- **Systems-Neuroscience Architecture (`fMRI`-Established Priors):** In foundational `fMRI` meta-analyses, subjective reward valuation integrates the **ventromedial prefrontal cortex (`vmPFC`)** and subcortical **ventral striatum / nucleus accumbens (`VS/NAcc`)** (`Knutson et al., 2007`; `Bartra et al., 2013`; `Venkatraman et al., 2015`), while salience switching integrates the **dorsal anterior cingulate cortex (`dACC`)** and **anterior insula (`AI`)** (`Menon, 2011`).
- **Cortical Multimodal Operationalization (`High-Density EEG + Prefrontal–Parietal fNIRS`):** Because near-infrared optical spectroscopy (`fNIRS`) penetrates approximately `1.5–2.5 cm` into cortical tissue and cannot directly image deep subcortical nuclei (`VS/NAcc` or deep `AI`), our laboratory protocol (`Chapter 4`) measures **validated cortical nodes and electrophysiological projection markers** (`Zhang et al., 2025`):
  1. **`V` (Cortical Valuation Markers):** Anterior/ventromedial prefrontal (`aMPFC/vmPFC`, BA 10/11) $\Delta\text{HbO}_2$, `EEG` `P300 / Late Positive Potential (LPP)` motivational value allocation (`300–600 ms`), and left-frontal `Frontal Alpha Asymmetry (FAA)` approach motivation.
  2. **`S` (Salience/Conflict Markers):** Frontocentral `EEG` `N200` conflict/anomaly negativity (`180–280 ms`, projecting from `dACC` salience monitoring) paired with autonomic pupil-dilation arousal (`Eye-Tracking`).
  3. **`C` (Executive Control Markers):** Dorsolateral prefrontal (`dlPFC`, BA 9/46) and inferior frontal (`IFG`, BA 44/45) `fNIRS` $\Delta\text{HbO}_2$ recruitment and frontal midline theta (`4–8 Hz`) cognitive control power.
  4. **`M` (Mentalizing Resonance Markers):** Dorsomedial prefrontal (`dmPFC`, BA 8/9) and temporoparietal / right angular gyrus (`TPJ/rAG`, BA 39/40) `fNIRS` $\Delta\text{HbO}_2$ plus **`IFG–rAG` and `dmPFC–TPJ` functional connectivity** (`Zhang et al., 2025`).

### 1.5 Seminal Theoretical & Methodological Anchors (`< 2022` — Permitted in Chapter 1: Introduction Only)
Per **[`AGENTS.md` (§6.5.1)](AGENTS.md)**, pre-2022 foundational classics are cited **exclusively in Chapter 1 (Introduction)** to establish the reference-discipline axioms of `TTNV` *(all chapters from Chapter 2 onwards cite strictly `2022–2026` scholarship)*:
- **AIS Premier `NeuroIS` Foundations:** `Dimoka, Pavlou, & Davis (2011)` (*ISR*); `Dimoka et al. (2012)` (*MISQ*); `vom Brocke, Hevner, Léger, Walla, & Riedl (2020)` (*EJIS*).
- **Systems Neuroscience, Subjective Valuation & Neuroforecasting:** `Menon (2011)` (*Triple-Network Model: CEN, DMN, SN* in *Trends in Cognitive Sciences*); `Knutson et al. (2007)` (*NAcc, mPFC, Insula Purchase Prediction* in *Neuron*); `Bartra, McGuire, & Kable (2013)` (*206-Study BOLD fMRI Valuation vs. Salience Meta-Analysis* in *NeuroImage*); `Venkatraman et al. (2015)` (*6-Method Neuroforecasting of Advertising Elasticities* in *JMR*); `Falk & Scholz (2018)` (*Valuation & Mentalizing in Persuasion* in *Annual Review of Psychology*).
- **Cognitive Coping, Mind Perception & Algorithm Aversion:** `Friestad & Wright (1994)` (*Persuasion Knowledge Model* in *JCR*); `Gray, Gray, & Wegner (2007)` (*Agency vs. Experience in Mind Perception* in *Science*); `Dietvorst, Simmons, & Massey (2015)` (*Algorithm Aversion* in *JEP: General*).
- **Theory Building & Dual Sufficiency–Necessity Econometrics:** `Gregor (2006)` (*MISQ*); `Whetten (1989)` & `Alvesson & Sandberg (2011)` (*AMR*); `Dul (2016)` (*NCA* in *ORM*); `Hair, Risher, Sarstedt, & Ringle (2019)` (*PLS-SEM & PLSpredict* in *EBR*).

---

## 2. Theoretical Architecture: Theory of Tri-Network Neural Valuation (`TTNV`)

### 2.1 Multi-Disciplinary Reference-Theory Synthesis Explaining $P_{\text{eff}} = f(V, M \mid S, C)$

| Construct / Network Layer | Core Analytical Question | Anchoring Reference Theory | Neurocognitive Mechanism in GenAI Advertising |
| :--- | :--- | :--- | :--- |
| **IT Artifact Design Inputs (`FLU, DSC, HAF`)** | *Which configurable GenAI system parameters trigger neural shifts?* | **`NeuroIS` Artifact Design** (`Dimoka et al., 2011`; `vom Brocke et al., 2020`) + **Production-Based Disclosure** (`Dineva & Acar, 2026`) | GenAI ad platforms independently configure visual-semantic fluency (`FLU`), provenance disclosure (`DSC`), and human–AI co-creative role framing (`HAF`, `Cui et al., 2025`; `Demsar et al., 2025`). |
| **`V` — Ventral Reward Valuation** | *Why do fluent GenAI ads capture rapid preference & clicks?* | **Common-Currency Neural Valuation Theory** (`Knutson et al., 2007`; `Bartra et al., 2013`; `Venkatraman et al., 2015`) | Algorithmic perceptual fluency (`FLU`) stimulates rapid approach motivation (`EEG P300/FAA`, cortical `aMPFC/vmPFC` $\Delta\text{HbO}_2$), driving immediate click engagement (`Hartmann et al., 2025`). |
| **`S` — Salience & Anomaly Switching** | *What detects synthetic artifacts or AI provenance conflict?* | **Triple-Network Salience Switching Theory** (`Menon, 2011`; `Bartra et al., 2013`) | Synthetic uncanny cues or explicit AI labels (`DSC`) trigger conflict salience (`EEG N200`, pupil arousal), acting as the causal switch mobilizing `CEN` control (`C`) and suppressing `DMN` resonance (`M`). |
| **`C` — Cognitive Executive Discounting** | *How does the brain actively discount synthetic persuasion?* | **Central Executive Control (`Menon, 2011`)** + **Persuasion Knowledge Model** (`Friestad & Wright, 1994`; `Dineva & Acar, 2026`) | Prefrontal executive circuitry (`dlPFC/IFG` $\Delta\text{HbO}_2$, frontal theta) executes production-based agent skepticism, top-down inhibiting reward valuation (`V`) translation into trust. |
| **`M` — Mentalizing & Communicative Resonance** | *Why do disclosed AI ads lose emotional & communal persuasion?* | **Social-Mentalizing Persuasion Theory** (`Falk & Scholz, 2018`) + **Mind Perception** (`Gray et al., 2007`; `Zhang et al., 2025`) | Because AI lacks lived *Experience* (`Gray et al., 2007`), AI provenance attenuates `dmPFC` and `IFG–rAG` mentalizing connectivity (`Zhang et al., 2025`), eroding empathic persuasion (`Arango et al., 2023`) unless buffered by `HAF`. |
| **Bottleneck Operator `f(.)`** | *Can high visual polish (`V`) compensate for zero mentalizing (`M`)?* | **Necessary Condition Analysis (`NCA`) & `cIPMA`** (`Dul, 2016`; `Hauff et al., 2024`) | In high-trust/communal persuasion, `V` and `M` form **non-compensatory necessary bottlenecks**: hyper-polished synthetic visuals (`V` $\uparrow$) cannot overcome collapsed communicative resonance (`M \to 0`). |

### 2.2 Formal Mathematical Specification of `TTNV`

1. **Salience-Gated Executive Discounting & Mentalizing Suppression (`Law 1`):**
   Let $V, S, C, M \in (0, 1]$ denote normalized neural activation/coupling indices. Under IT artifact inputs $(FLU, DSC, HAF)$:
   $$V = \sigma\left(\alpha_0 + \alpha_1 FLU - \alpha_2 C\right), \quad S = \sigma\left(\gamma_0 + \gamma_1 DSC + \gamma_2 \text{Incongruence}(FLU, DSC)\right)$$
   $$C = \sigma\left(\delta_0 + \delta_1 S - \delta_2 HAF\right), \quad M = \sigma\left(\theta_0 - \theta_1 S - \theta_2 DSC + \theta_3 HAF + \theta_4 (DSC \times HAF)\right)$$
   where $\sigma(\cdot)$ is a monotonic bounded response function and $\alpha_1, \gamma_1, \delta_1, \theta_1, \theta_2, \theta_3, \theta_4 > 0$. When $DSC = 0$ and $FLU$ is high, $V$ rises while $S$ and $C$ remain quiescent, explaining high undisclosed GenAI click-through performance (`Hartmann et al., 2025`). When $DSC = 1$ without human co-creative framing ($HAF = 0$), salience switching $S$ elevates executive discounting $C$ and suppresses mentalizing coupling $M$ (`Zhang et al., 2025`).

2. **Appeal-Contingent Supermodular & Bottleneck Conversion Function (`Law 2 — Weakest-Link CES`):**
   Downstream persuasive effectiveness $P_{\text{eff}} \in \{\text{TRUST}, \text{CONV}\}$ is governed by a Constant Elasticity of Substitution (`CES`) valuation-resonance function gated by executive discounting $C$:
   $$P_{\text{eff}}(V, M, C) = (1 - \lambda C) \left( w_V(\kappa) V^{\rho(\kappa)} + w_M(\kappa) M^{\rho(\kappa)} \right)^{1/\rho(\kappa)}, \quad w_V + w_M = 1, \; \lambda \in (0, 1)$$
   where $\kappa \in \{\text{Agentic}, \text{Communal}\}$ indexes appeal framing (`Chen et al., 2024`):
   - Under **Communal / Affective Appeals**, complementarity is strongly sub-unitary ($\rho(\text{Communal}) < 0$), creating a **Necessary Bottleneck** (`Dul, 2016`): $\lim_{M \to 0^+} P_{\text{eff}} = 0$ even as $V \to 1$.
   - Under **Agentic / Functional Appeals**, weight shifts toward $w_V(\text{Agentic}) > w_V(\text{Communal})$ with higher substitutability, allowing high perceptual-functional reward $V$ to sustain conversion despite lower mentalizing $M$.

3. **Incremental Neuro-Forecasting Law (`Law 3`):**
   Let $\mathbf{Y}_{\text{beh}}$ denote incentivized behavioral ad conversion and $\mathbf{X}_{\text{SR}}$ denote conscious self-reported attitude/authenticity ratings. Incorporating the multimodal neural vector $\mathbf{N} = (V, S, C, M)$ yields strictly lower out-of-sample prediction error (`PLSpredict` $\text{RMSE}_{\text{SR}+\mathbf{N}} < \text{RMSE}_{\text{SR}}$; `Hair et al., 2019`; `Venkatraman et al., 2015`).

### 2.3 Conceptual Model & Construct Architecture

```text
[GenAI IT Artifact Parameters]          [Tri-Network Neural Brain Systems (EEG + fNIRS)]           [Persuasive Outcomes]

  FLU: Algorithmic Perceptual  ───(+)──► V: Ventral Reward Valuation (aMPFC/vmPFC, P300, FAA) ──(+)─┐
       Fluency                                              ▲                                       ├──► TRUST: Perceived Brand
                                                            │ (−)                                   │           Authenticity & Trust
  DSC: AI Provenance           ───(+)──► S: Salience & Anomaly Switch (EEG N200, Pupil Arousal)     │              │ (+)
       Disclosure                        │                  │                                       │              ▼
            │                            │ (+)              │ (−)                                   └──► CONV: Incentivized Ad Choice
            │ (−)                        ▼                  ▼                                                  & Click Conversion
            │                        C: Cognitive Executive  M: Mentalizing & Communicative ────(+)────────────▲
            │                           Discounting             Resonance (dmPFC, IFG–rAG)
            │                           (dlPFC/IFG, Theta)               ▲
            │                                    ▲                       │ (+)
  HAF: Human–AI Co-Creative    ───(−)────────────┴───────────────────────┘
       Role Framing            [Moderators H7a-b: Appeal Framing (Agentic vs. Communal) & Trait AI Skepticism]
```

| Construct Code | Construct Name | Modality & Measurement Specification | Operational Definition in `TTNV` |
| :--- | :--- | :--- | :--- |
| **`FLU`** | Algorithmic Perceptual Fluency | Experimental Factor + 4-Item Manipulation/Perceptual Scale | Visual-semantic polish, aesthetic harmony, and processing ease synthesized by multimodal GenAI advertising models. |
| **`DSC`** | AI Provenance Disclosure | Experimental Factor (`Undisclosed` vs. `Production-Disclosed`) + Salience Check | Explicit production-based interface label communicating synthetic AI generation of the advertisement (`Dineva & Acar, 2026`). |
| **`HAF`** | Human–AI Co-Creative Framing | Experimental Factor (`Autonomous AI` vs. `Human-Directed Co-Creation`) | Production framing specifying human creative direction and moral agency over assistive GenAI execution (`Cui et al., 2025`; `Demsar et al., 2025`). |
| **`V`** | Ventral Reward Valuation | Multimodal Composite (`fNIRS` `aMPFC/vmPFC` $\Delta\text{HbO}_2$, `EEG` `P300/LPP`, `FAA`) | Rapid neurophysiological encoding of hedonic desirability, approach motivation, and subjective ad reward value. |
| **`S`** | Salience & Anomaly Switching | Multimodal Composite (`EEG` frontocentral `N200`, pupillary dilation response) | Early conflict and salience detection triggered by synthetic artifacts or provenance discrepancy (`Menon, 2011`). |
| **`C`** | Cognitive Executive Discounting | Multimodal Composite (`fNIRS` `dlPFC/IFG` $\Delta\text{HbO}_2$, frontal midline theta) | Top-down prefrontal cognitive control mobilizing production-based agent skepticism (`Friestad & Wright, 1994`) to inhibit ad valuation. |
| **`M`** | Mentalizing & Communicative Resonance | Multimodal Composite (`fNIRS` `dmPFC/rAG` $\Delta\text{HbO}_2$, `IFG–rAG` phase/hemodynamic connectivity) | Neural simulation of communicative intentionality, perceived mind, and self-referential resonance (`Falk & Scholz, 2018`; `Zhang et al., 2025`). |
| **`TRUST`** | Brand Authenticity & Ad Trust | 1st-Order Reflective Psychometric Scale (4 items) | Conscious post-exposure evaluation of message credibility, communicative sincerity, and brand trustworthiness. |
| **`CONV`** | Behavioral Ad Conversion | Incentivized Behavioral Choice + Click-Through Action + Willingness-to-Pay Bid | Revealed behavioral preference measured via incentive-compatible product/voucher choice, ad click-through, and BDM auction bid. |

### 2.4 Testable Hypotheses ($H_1$–$H_7$)
- **$H_1$ (Perceptual Fluency $\to$ Ventral Reward Valuation):** `Algorithmic Perceptual Fluency` (`FLU`) positively increases `Ventral Reward Valuation` (`V`: cortical `aMPFC/vmPFC` $\Delta\text{HbO}_2$, `EEG P300`, and left-frontal `FAA`).
- **$H_2$ (Provenance Disclosure $\to$ Salience Switching & Mentalizing Attenuation):** Explicit `AI Provenance Disclosure` (`DSC`) positively activates `Salience & Anomaly Switching` (`S`, $H_{2a}$) and negatively affects `Mentalizing & Communicative Resonance` (`M`: `dmPFC/rAG` activation and `IFG–rAG` functional connectivity, $H_{2b}$).
- **$H_3$ (Tri-Network Switching Cascade — `Menon, 2011`):** `Salience & Anomaly Switching` (`S`) positively recruits `Cognitive Executive Discounting` (`C`: `dlPFC/IFG` activation and frontal theta, $H_{3a}$) and negatively suppresses `Mentalizing & Communicative Resonance` (`M`, $H_{3b}$), while `C` negatively attenuates `Ventral Reward Valuation` (`V`, $H_{3c}$) and downstream `TRUST` ($H_{3d}$).
- **$H_4$ (Human–AI Co-Creative Restoration):** `Human–AI Co-Creative Role Framing` (`HAF`) buffers the provenance penalty of `DSC`, attenuating `Cognitive Executive Discounting` (`C`, $H_{4a}$) and restoring `Mentalizing & Communicative Resonance` (`M`, $H_{4b}$).
- **$H_5$ (Non-Compensatory Neural Bottleneck Hypotheses — `NCA` & `cIPMA`, `Dul, 2016`; `Hauff et al., 2024`):** `Ventral Reward Valuation` (`V`, $H_{5a}$) and `Mentalizing & Communicative Resonance` (`M`, $H_{5b}$) each constitute statistically significant **Necessary Conditions** ($d \ge 0.10, p < 0.05$) for achieving high `TRUST` and `Behavioral Ad Conversion` (`CONV`).
- **$H_6$ (Incremental Out-of-Sample Neuro-Forecasting Validity — `Venkatraman et al., 2015`):** Multimodal neural network markers (`V, S, C, M`) positively predict `CONV` directly and via `TRUST` ($H_{6a}$), yielding superior out-of-sample predictive accuracy (`PLSpredict` $\Delta\text{RMSE} < 0$) over self-report-only baseline models ($H_{6b}$).
- **$H_{7a\text{–}b}$ (Appeal-Type & Trait-Skepticism Boundary Conditions — `Chen et al., 2024`; `Riedl, 2022`):**
  - **$H_{7a}$ (Communal vs. Agentic Appeal Asymmetry):** The positive path and `NCA` bottleneck ceiling of `Mentalizing Resonance` (`M` $\to$ `TRUST` / `CONV`) are significantly stronger under *Communal* appeals than *Agentic* appeals, whereas `Ventral Valuation` (`V` $\to$ `CONV`) dominates under *Agentic* appeals.
  - **$H_{7b}$ (Trait AI Skepticism Amplification):** Higher individual trait AI skepticism amplifies the `DSC` $\to$ `S` $\to$ `C` executive discounting cascade (`Zhang et al., 2025`; `Riedl, 2022`).

---

## 3. Research Methodology (Multimodal `EEG + fNIRS + Eye-Tracking` Laboratory Experiment & Out-of-Sample Validation Cohort)

### 3.1 Two-Stage Multi-Method Empirical Architecture
1. **Stage 1 — Controlled Multimodal NeuroIS Laboratory Experiment ($N = 160$ Participants $\times$ 24 Trials $= 3,840$ Observations):**
   - **Experimental Design:** Within- and between-subjects $2 \text{ (Provenance Disclosure: Undisclosed vs. Production-Disclosed)} \times 2 \text{ (Production Role Framing: Autonomous AI vs. Human–AI Co-Creation)} \times 2 \text{ (Appeal Type: Agentic vs. Communal)}$ factorial design using standardized GenAI advertising stimuli engineered under best-practice stimulus control (`MADE` protocol principles) matched for luminance, word length, spatial layout, and baseline visual quality.
   - **Simultaneous Multimodal Instrumentation (`Dimoka et al., 2012`; `Zhang et al., 2025`):**
     - *64-Channel `EEG` (1,000 Hz):* Quantifies `N200` (`180–280 ms` frontocentral `FCz/Cz`), `P300/LPP` (`300–600 ms` centroparietal `Pz/CPz`), `Frontal Alpha Asymmetry` (`ln[F4] - ln[F3]`, `8–13 Hz`), and frontal midline theta (`4–8 Hz`).
     - *Multi-Channel `fNIRS` (Prefrontal–Temporoparietal Montage):* Quantifies oxygenated/deoxygenated hemoglobin ($\Delta\text{HbO}_2 / \Delta\text{HbR}$) across cortical `aMPFC/vmPFC`, `dlPFC`, `IFG`, `dmPFC`, and `TPJ/rAG`, plus wavelet phase-coherence functional connectivity (`IFG–rAG`, `dmPFC–TPJ`).
     - *Infrared `Eye-Tracking` (250 Hz) & Incentivized Choice:* Captures disclosure-badge fixation confirmation, baseline-corrected pupillary arousal, click selection, and incentive-compatible Becker–DeGroot–Marschak (`BDM`) reservation bids.
2. **Stage 2 — External Digital Campaign Validation Cohort ($N = 480$ Online Experimental Sample):**
   - Tests out-of-sample generalizability of the Stage 1 neural-calibrated structural weights and `NCA` bottlenecks (`PLSpredict`, `MICOM`, and permutation `MGA` across appeal strata and trait AI skepticism groups; `Hair et al., 2019`; `Hauff et al., 2024`).
3. **Human Research Ethics Compliance (`irb/`):**
   - Non-invasive optical (`fNIRS`) and electrophysiological (`EEG`) recording with post-session debriefing regarding provenance label counterbalancing, strict de-identification under `PDPA` / `GDPR`, and full ICMJE/COPE AI disclosure in [`irb/AI_USE_LOG.md`](irb/AI_USE_LOG.md).

---

## 4. Verified Journal Quartiles & Core Literature Corpus (Synced with [`ranking/quartile-checks.csv`](ranking/quartile-checks.csv))

> **Verification Transparency (`AGENTS.md` §2.3, §2.4, §2.18, & §3.2):** Nine core IS/Management journals below carry verified **SJR 2025 Best Quartile = Q1** scores directly from the workspace SJR 2025 record; additional neuroscience, psychology, and advertising outlets have verified ISSNs and Crossref DOIs logged in [`ranking/quartile-checks.csv`](ranking/quartile-checks.csv) and await the local [`ranking/scimagojr 2025.csv`](ranking/quartile-checks.csv) export drop to populate exact numeric SJR 2025 scores. All 29 Chapter 1 paper notes reside in `literature/<paper-title>/note.md` at `[AB]` verification level awaiting user PDF deposits in `literature/pdfs/` for `[FT]` page/table upgrades.

### 4.1 Key Target & Reference Journals Logged in [`ranking/quartile-checks.csv`](ranking/quartile-checks.csv)

| Journal Title | Print / e-ISSN | SJR 2025 | Best Quartile | Role in `TTNV` Project |
| :--- | :--- | :---: | :---: | :--- |
| **Organizational Research Methods** | `1094-4281; 1552-7425` | `14.268` | **Q1** | Seminal `NCA` Bottleneck Authority (`Dul, 2016` — Ch 1) |
| **Academy of Management Review** | `0363-7425` | `9.996` | **Q1** | Seminal Problematization & Theory Building (`Alvesson & Sandberg, 2011`; `Whetten, 1989` — Ch 1) |
| **International Journal of Information Management** | `0268-4012` | `5.899` | **Q1** | **Target Journal #3** & Post-2022 GenAI Marketing Agenda (`Kshetri et al., 2024`) |
| **Information Systems Research** | `1047-7047; 1526-5536` | `5.679` | **Q1** | **Target Journal #1 (AIS Premier)** & Founding `NeuroIS` Anchor (`Dimoka et al., 2011` — Ch 1) |
| **MIS Quarterly** | `0276-7783; 2162-9730` | `4.061` | **Q1** | **Target Journal #2 (AIS Premier)** & `NeuroIS` / Theory Taxonomy Anchor (`Dimoka et al., 2012`; `Gregor, 2006` — Ch 1) |
| **Journal of Retailing and Consumer Services** | `0969-6989` | `3.913` | **Q1** | Combined `PLS-SEM + NCA (cIPMA)` Method (`Hauff et al., 2024`) |
| **Journal of Management Information Systems** | `0742-1222; 1557-928X` | `3.154` | **Q1** | **Target Journal #4 (AIS Premier)** |
| **Electronic Markets** | `1019-6781; 1422-8890` | `2.143` | **Q1** | Post-2022 Trust in AI Systems Synthesis (`Riedl, 2022`) |
| **Decision Support Systems** | `0167-9236; 1873-5797` | *Pending CSV* | *Pending CSV* | **Target Journal #5 (AIS Premier)** |
| **Computers in Human Behavior** | `0747-5632; 1873-7692` | *Pending CSV* | *Pending CSV* | **Target Journal #6** & Post-2022 AI Disclosure Paradox (`Chen et al., 2025`) |
| **Social Cognitive and Affective Neuroscience** | `1749-5016; 1749-5024` | *Pending CSV* | *Pending CSV* | Core 2025 `EEG + fNIRS` AI-Labeled Creative Bias Anchor (`Zhang et al., 2025`) |
| **International Journal of Research in Marketing** | `0167-8116; 1873-8001` | *Pending CSV* | *Pending CSV* | Core 2025 GenAI Visual Ad Performance & Live `CTR` Anchor (`Hartmann et al., 2025`) |
| **Journal of Business Research** | `0148-2963; 1873-7978` | *Pending CSV* | *Pending CSV* | Core 2024 GenAI Ad Appeal Types & Mind Perception Anchor (`Chen et al., 2024`) |
| **Journal of Advertising** | `0091-3367; 1557-7805` | *Pending CSV* | *Pending CSV* | Core 2023–2026 GenAI Advertising & Disclosure Anchor (`Huh et al., 2023`; `Arango et al., 2023`; `Dineva & Acar, 2026`) |

### 4.2 Post-Introduction Core Corpus (`2022–2026` Only — Permitted in Chapter 2 Onwards per `AGENTS.md` §6.5.1)

| # | Author (Year) & Citekey | Journal & DOI | Primary `TTNV` Construct / Role | Source Note |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **Zhang et al. (2025)** (`zhang2025neural`) `[AB]` | *Social Cognitive and Affective Neuroscience* (`10.1093/scan/nsaf071`) | **Core Neural Anchor (`V`, `M`, `DSC`):** Dual `EEG + fNIRS` ($N=125$) proving AI labels attenuate `P300` and `IFG–rAG` connectivity | [`note.md`](literature/Neural%20correlates%20of%20evaluative%20bias%20against%20artificial%20intelligence-labeled%20versus%20human-labeled%20artworks/note.md) |
| **2** | **Hartmann et al. (2025)** (`hartmann2025power`) `[AB]` | *Int. J. of Research in Marketing* (`10.1016/j.ijresmar.2024.09.002`) | **Perceptual Fluency Anchor (`FLU`, `CONV`):** 254,400 ratings + 173,000 ad impressions showing up to +50% live `CTR` for GenAI ads | [`note.md`](literature/The%20power%20of%20generative%20marketing%20Can%20generative%20AI%20create%20superhuman%20visual%20marketing%20content/note.md) |
| **3** | **Chen, Wang, & Hao (2025)** (`chen2025spotlight`) `[AB]` | *Computers in Human Behavior* (`10.1016/j.chb.2024.108448`) | **Disclosure Dual-Pathway Anchor (`DSC`):** $N=479$ `PLS-SEM` showing direct positive engagement vs. indirect negative quality discounting | [`note.md`](literature/AI%20in%20the%20spotlight%20The%20impact%20of%20artificial%20intelligence%20disclosure%20on%20user%20engagement%20in%20short-form%20videos/note.md) |
| **4** | **Dineva & Acar (2026)** (`dineva2026generative`) `[AB]` | *Journal of Advertising* (`10.1080/00913367.2026.2731565`) | **Production-Based Disclosure (`DSC`, `C`):** Shift from intent-based `PKM` to production-based agent knowledge across 3 rendering modes | [`note.md`](literature/Generative%20AI%20Disclosure%20in%20Advertising%20From%20Intent-%20to%20Production-Based%20Disclosure/note.md) |
| **5** | **Chen, Wang, Hill, & Li (2024)** (`chen2024attitudes`) `[AB]` | *Journal of Business Research* (`10.1016/j.jbusres.2024.114867`) | **Appeal & Role Boundary (`H7a`, `HAF`):** Agentic appeals favor AI ads; communal appeals favor human ads unless AI social role is aligned | [`note.md`](literature/Consumer%20attitudes%20toward%20AI-generated%20ads%20Appeal%20types%20self-efficacy%20and%20AIs%20social%20role/note.md) |
| **6** | **Kshetri et al. (2024)** (`kshetri2024generative`) `[AB]` | *Int. J. of Information Management* (**Q1**, `10.1016/j.ijinfomgt.2023.102716`) | **Macro IS Context (`FLU`, `DSC`):** GenAI hyper-personalization productivity vs. consumer skepticism and transparency governance | [`note.md`](literature/Generative%20artificial%20intelligence%20in%20marketing%20Applications%20opportunities%20challenges%20and%20research%20agenda/note.md) |
| **7** | **Arango et al. (2023)** (`arango2023consumer`) `[AB]` | *Journal of Advertising* (`10.1080/00913367.2023.2183285`) | **Empathic Erosion (`M`, `CONV`):** AI-generated faces reduce prosocial persuasion via serial losses in empathy, emotion perception, and guilt | [`note.md`](literature/Consumer%20Responses%20to%20AI-Generated%20Charitable%20Giving%20Ads/note.md) |
| **8** | **Huh et al. (2023)** (`huh2023chatgpt`) `[AB]` | *Journal of Advertising* (`10.1080/00913367.2023.2227013`) | **Macro Advertising Shift:** Paradigm transition from algorithmic targeting to end-to-end generative AI ad creation | [`note.md`](literature/ChatGPT%20AI%20Advertising%20and%20Advertising%20Research%20and%20Education/note.md) |
| **9** | **Casado-Aranda et al. (2023)** (`casadoaranda2023application`) `[AB]` | *Psychology & Marketing* (`10.1002/mar.21832`) | **Neuro-Communication Benchmark:** Science mapping of 861 neuromarketing studies highlighting neural synchrony and AI decoding | [`note.md`](literature/The%20application%20of%20neuromarketing%20tools%20in%20communication%20research%20A%20comprehensive%20review%20of%20trends/note.md) |
| **10** | **Demsar et al. (2025)** (`demsar2025harmony`) `[AB]` | *Journal of Advertising Research* (`10.1080/00218499.2025.2464305`) | **Human–AI Creative Tension (`HAF`):** Human creative direction required to safeguard emotional resonance and consumer trust | [`note.md`](literature/Harmony%20or%20Discord%20The%20Intersection%20of%20Generative%20AI%20and%20Human%20Creativity%20in%20Advertising/note.md) |
| **11** | **Cui et al. (2025)** (`cui2025exploring`) `[AB]` | *Journal of Advertising Research* (`10.1080/00218499.2024.2445362`) | **Co-Creative Workflow (`HAF`):** Distributed human–AI co-creative process balancing campaign efficiency and brand authenticity | [`note.md`](literature/Exploring%20the%20Integration%20of%20Generative%20AI%20in%20Advertising%20Agencies%20A%20Co-Creative%20Process%20Model%20for%20Human-AI%20Collaboration/note.md) |
| **12** | **Riedl (2022)** (`riedl2022trust`) `[AB]` | *Electronic Markets* (**Q1**, `10.1007/s12525-022-00594-4`) | **Individual AI Trust Heterogeneity (`H7b`):** 58-study IS review linking user dispositions to AI trust and adaptive artifact design | [`note.md`](literature/Is%20trust%20in%20artificial%20intelligence%20systems%20related%20to%20user%20personality%20Review%20of%20empirical%20evidence%20and%20future%20research%20directions/note.md) |
| **13** | **Hauff et al. (2024)** (`hauff2024importance`) `[AB]` | *J. of Retailing and Consumer Services* (**Q1**, `10.1016/j.jretconser.2024.103723`) | **Dual Econometric Pipeline (`cIPMA`):** Joint `PLS-SEM` sufficiency and `NCA` bottleneck prioritization framework | [`note.md`](literature/Importance%20and%20performance%20in%20PLS-SEM%20and%20NCA%20Introducing%20the%20combined%20importance-performance%20map%20analysis%20cIPMA/note.md) |

---

## 5. Workspace & Deliverables Index

### 5.1 Manuscript Architecture (`journal/journal.tex` $\to$ `journal/journal.pdf`)

| Chapter | Source | Current & Queued Sections |
| :--- | :--- | :--- |
| **Title + Abstract** | [`journal/journal.tex`](journal/journal.tex) + [`journal/project-config.tex`](journal/project-config.tex) | **Drafted:** Title page auto-synced from `README.md` §0 · 150–250-word self-contained Abstract (0 citations, 0 unexpanded acronyms) & standardized Keywords (`elsevier_format`) |
| **1. Introduction** | [`journal/chapter1-introduction.tex`](journal/chapter1-introduction.tex) | **Drafted & Preemptively Hardened:** §1.1 Macro–Meso–Micro CARS Funnel · §1.2 First-Principles Problematization of Unitary Conscious GenAI Ad Evaluation, Biophysical `EEG + fNIRS` Scope, & 3 Typed Gaps · §1.3 Research Questions (`RQ0`–`RQ4`) · §1.4 Theoretical, Methodological, & Design/Policy Contributions + Roadmap |
| **2. Literature Review** | `journal/chapter2-literature-review.tex` *(Queued)* | §2.1 Thematic Synthesis (`2022–2026` Only) · §2.2 Behavioral vs. Tri-Network NeuroIS Comparative Matrix · §2.3 SLR Synthesis Matrix & Typed Gaps |
| **3. Theoretical Framework** | `journal/chapter3-framework.tex` *(Queued)* | §3.1 Reference-Theory Architecture · §3.2 Construct Definitions & Biophysical Boundaries (`V, S, C, M`) · §3.3 Formal `TTNV` Equations · §3.4 Hypotheses $H_1$–$H_7$ & Rival Models |
| **4. Research Methodology** | `journal/chapter4-methodology.tex` *(Queued)* | §4.1 $2 \times 2 \times 2$ Multimodal `EEG + fNIRS + Eye-Tracking` Lab Protocol ($N=160$) & Digital Validation Cohort ($N=480$) · §4.2 Stimulus Engineering & Artifact Controls · §4.3 Signal Preprocessing & Psychometric Scales · §4.4 `PLS-SEM` + `NCA / cIPMA` + `MICOM/MGA` |
| **References** | [`journal/library.bib`](journal/library.bib) | **Drafted:** 29 DOI-verified BibTeX entries synced 1-to-1 with `literature/<paper-title>/note.md` and [`ranking/quartile-checks.csv`](ranking/quartile-checks.csv) |

### 5.2 Build Pipeline & Core Files

| Path | Description |
| :--- | :--- |
| **[`build.sh`](build.sh)** | One-command build: syncs `README.md` §0 $\to$ `journal/project-config.tex` and compiles `journal/journal.pdf` (logs to `.log/journal-build.log`) |
| **[`journal/sync_readme_config.py`](journal/sync_readme_config.py)** | Syncs `README.md` §0 YAML fields into `journal/project-config.tex` |
| **[`TODO.md`](TODO.md)** | Per-execution task summary only (no history, no `# LOG`) |
| **[`CONSOLE.md`](CONSOLE.md)** | Substantive journal detail & theoretical rationalization log (zero compiler/operational noise) |
| **[`.log/research-log.md`](.log/research-log.md)** | Dated substantive research session log |
| **[`irb/AI_USE_LOG.md`](irb/AI_USE_LOG.md)** | ICMJE/COPE-compliant AI assistance log for target journal disclosure |

