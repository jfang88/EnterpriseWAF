# Management Artifacts

This directory contains the current, version-controlled management outputs derived from the authoritative EnterpriseWAF Markdown analysis.

# Stable filenames

- **Primary Presentation Deck:** [EnterpriseWAF_Executive_Briefing.pptx](./EnterpriseWAF_Executive_Briefing.pptx) ([PDF](./EnterpriseWAF_Executive_Briefing.pdf)) — **10-slide Executive Briefing & Tech-Lead Discussion** written in plain English (3 executive themes, 3 core architecture/options SVGs, and 4 decision/contract/cloud-placeholder matrices; `r2800` specs, F5 KBs, RACI, and `T1`–`T12` details in PowerPoint Speaker Notes)
- **Engineering Reference Appendix:** [EnterpriseWAF_Engineering_Reference.pptx](./EnterpriseWAF_Engineering_Reference.pptx) ([PDF](./EnterpriseWAF_Engineering_Reference.pdf)) — **12-slide Engineering Reference Appendix (zero slide overlap with Executive Briefing)** containing only unique engineering deep-dives (Architecture Planes, `H1`–`H6` Placement, GTM convergence, App B cascade, 99.95%/`R0`–`R4`, cross-site patterns, 12-layer 25% per-tenant/site component assessment, Phases 0–6 & guardrails, `T1`–`T12` shorthand, and glossary)
- [diagrams/EnterpriseWAF_Architecture_Planes.svg](./diagrams/EnterpriseWAF_Architecture_Planes.svg) — architecture planes / parallel-path model (Engineering Reference Slide 3)
- [diagrams/EnterpriseWAF_End_to_End_Topology.svg](./diagrams/EnterpriseWAF_End_to_End_Topology.svg) — **current-state** editable topology (Executive Briefing Slide 4)
- [diagrams/EnterpriseWAF_Target_Health_Monitoring.svg](./diagrams/EnterpriseWAF_Target_Health_Monitoring.svg) — **target-state** editable health-monitoring topology (Executive Briefing Slide 5)
- [diagrams/EnterpriseWAF_Health_Check_Placement.svg](./diagrams/EnterpriseWAF_Health_Check_Placement.svg) — health decision-owner / probe-placement model `H1`–`H6` (Engineering Reference Slide 4)
- [diagrams/EnterpriseWAF_Topology_Options.svg](./diagrams/EnterpriseWAF_Topology_Options.svg) — visual topology diagrams for `W1-3`/`W1-2`, `W2`–`W4`, `S1`/`S1+2`, `S2`, and `r2800` rebuild option (Executive Briefing Slide 6)
- `diagrams/EnterpriseWAF_Architecture_Planes.png` — generated architecture planes diagram
- `diagrams/EnterpriseWAF_End_to_End_Topology.png` — generated current-state topology
- `diagrams/EnterpriseWAF_Target_Health_Monitoring.png` — generated target-state health diagram
- `diagrams/EnterpriseWAF_Health_Check_Placement.png` — generated health placement table
- `diagrams/GTM_Health_and_Convergence.png` — generated GTM probing/convergence diagram
- `diagrams/EnterpriseWAF_Topology_Options.png` — generated visual WAF topology options diagram

Git history provides versioning. Do not create `_v2/_v3/_v4/...` copies on `main`.

# Source-of-truth split

## Current / stable

- [current_architecture_and_invariants.md](../enterprise-scenarios/current_architecture_and_invariants.md) — **single authoritative current-state architecture + invariant baseline**

## Future / target-state

- [future_architecture_improvements.md](../enterprise-scenarios/future_architecture_improvements.md)

The decks must keep current-state and target-state diagrams on different slides.

# Reproducible generation

- `source/build_executive_briefing.py` generates the primary **10-slide Executive Briefing & Tech-Lead Discussion** (`EnterpriseWAF_Executive_Briefing.pptx`) in plain English with full Speaker Notes and embeds the 3 core authoritative SVGs (`EnterpriseWAF_End_to_End_Topology.svg`, `EnterpriseWAF_Target_Health_Monitoring.svg`, and `EnterpriseWAF_Topology_Options.svg`) on Slides 4–6.
- `source/build_engineering_reference.py` generates the de-duplicated **12-slide Engineering Reference Appendix** (`EnterpriseWAF_Engineering_Reference.pptx`).
- `source/replace_engineering_reference_slides.py` inserts Slides 3 and 4 of the engineering reference appendix from the two unique reference SVGs (`EnterpriseWAF_Architecture_Planes.svg` and `EnterpriseWAF_Health_Check_Placement.svg`).
- `.github/workflows/build-management-artifacts.yml` regenerates both PowerPoint decks, both PDFs, and all 6 PNG diagrams when the architecture source changes on `main`.

The automated generated-artifact commit uses the same stable filenames.

# Deck structures (Zero-Overlap Split: Primary Live Deck + Engineering Reference Appendix)

Do **not** present the architecture as one linear L0-L7 stack. External and internal access are parallel paths that converge at the private-cloud service tier, while DNS/GTM and health/observability are control planes.

Every diagram, scorecard, and placeholder table has **one canonical home** across the two decks so there is **zero slide duplication** and zero drift between packs.

## Primary Presentation: Executive Briefing & Tech-Lead Discussion (10 slides + Speaker Notes)

Designed as the **single live presentation deck** for mixed **Technical Leadership + Tech Lead** discussions, using full plain-English names rather than cryptic shorthand codes (all `r2800` upgrade/hardware details, F5 KBs, RACI, and `T1`–`T12` formulas live in PowerPoint Speaker Notes):

1. **Theme 1 (Executive):** Joint responsibility for 99.95% availability (Tier 1 eligible), ≤ 25% user impact per tenant per site & 4 changes/yr;
2. **Theme 2 (Executive):** Layered health checks, proportional recovery & operational guardrails (certs, WAF-as-code, retry jitter, observability);
3. **Theme 3 (Executive):** Shortlist decision (Shared 6-WAF Pool vs. Dedicated 3-WAF Pool — both 20 `r2800`s) & 90-day decisions + parallel cutover;
4. **Discussion 1 (Tech Leads):** Current-state end-to-end topology (SVG, showing the spanning logical Private-Cloud CFW edge across Site 1 & Site 2);
5. **Discussion 2 (Tech Leads):** Target layered health monitoring (SVG, showing the spanning logical Private-Cloud CFW edge);
6. **Discussion 3 (Tech Leads):** Visual WAF topology options (SVG);
7. **Discussion 4 (Tech Leads):** Plain-English topology variant scorecard (≤ 25% per tenant/site, 99.95%, longest outage, auto/manual, trade-offs);
8. **Discussion 5 (Tech Leads):** End-to-end sticky sessions, client-IP headers, SNAT & throughput by application class;
9. **Discussion 6 (Tech Leads):** Joint responsibility matrix by fault domain (Infra vs. App obligations + 25% per-layer summary);
10. **Discussion 7 (Tech Leads):** Private-cloud platform recovery placeholders: CFW, Cloud ELB, Kubernetes (Pod & Worker Node) and VM / Hypervisor (`TBD` timings & expected behaviour).

## Engineering Reference Appendix (`EnterpriseWAF_Engineering_Reference`, 12 slides — Zero Overlap)

De-duplicated **Engineering Reference Appendix** for technical deep-dives, F5 KBs, 25% physical-host assessment, and code lookups (none of Executive Briefing Slides 4–10 are duplicated here):

1. **cross-deck index & engineering reference guide** (maps Briefing Slides 1–10 vs. Reference Slides 2–12);
2. **baseline invariants versus target layer controls & `r2800` envelope** (with team ownership boundaries);
3. **architecture planes and parallel paths** (SVG — with `H1`–`H6` health layers explained);
4. **health-check placement decision table & team ownership** (SVG — `H1`–`H6` + MyF5 KB guardrails);
5. BIG-IP DNS (GTM) probe-source, synchronization and 7-stage convergence model;
6. App A/B/C/D dependency cascade vs. dependency-local recovery (`XD1`);
7. **99.95% total availability (managed + unmanaged outages) & recovery classes (`R0`–`R4`)**;
8. cross-site contingency (`X2A`, `X2B`, `XD1`);
9. **component assessment of the 25% user-impact rule per tenant per site** (12 layers + virtual WAF vs. physical host loss example);
10. end-to-end implementation sequence (Phases 0–6), six operational guardrails (`§15D`) & cross-team acceptance gates;
11. **Appendix A — recovery timing shorthand (`T1`–`T12`, including `T6a` client vs. `T6b` server split & Huawei `T9`–`T12` sub-codes)**;
12. **Appendix B — executive glossary of acronyms and shorthand codes**.

# Health-check management rule

The deck should distinguish **decision ownership** from **probe origin**:

- GTM owns external/internal DNS site selection;
- local LTM/ELB owns local member selection;
- an external VIP health probe should originate from a vantage that meaningfully exercises the external/extranet path where possible;
- an internal VIP health probe should originate from the internal-network side, or use authoritative internal LTM Layer-7 health exported to GTM through iQuery;
- independent synthetics measure the user/business outcome.

A GTM monitor originating inside the edge boundary can still provide useful application health, but it must not be described as proving external leased-line/firewall reachability unless its actual routing path does so.

# Stable visual facts

Current-state diagrams must show:

- one BIG-IP DNS/GTM cluster per site;
- GTM synchronization across sites;
- two HA edge-firewall pairs per tenant/site, two devices per pair (2 x 2);
- GTM/DNS inside the edge-firewall boundary;
- external/customer DNS reaching edge GTM over private leased-line/VPN connectivity;
- internal enterprise DNS using the same edge GTM service for selected delegated/forwarded names;
- internal users/DNS/internal LTM outside private cloud;
- a separate internal firewall before private-cloud CFW;
- CFW and ELB/service as separate private-cloud layers;
- App A/B/C/D dependencies.

Current-state diagrams must **not** imply the following are already implemented unless validated:

- GTM L7 checks of every external/internal VIP;
- cross-site GTM probing;
- X2A/X2B/XD1;
- S1 as the deployed WAF topology.

Target-state diagrams can show those improvements when clearly labelled target/to-be.

Cloud Platform boundary: CFW is one logical private-cloud edge available at both sites, with ELBs behind site-local enforcement. Huawei on-premises recovery timings (T9 CFW, T10 ELB, T11 Kubernetes, T12 VM) are TBD pending deployment-specific evidence.
