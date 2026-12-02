"""Build the de-duplicated 12-slide Engineering Reference Appendix.

Zero-overlap companion to the 10-slide Executive Briefing (EnterpriseWAF_Executive_Briefing.pptx):
  - Executive Briefing owns: 3 executive themes (Slides 1-3), the 3 core architecture/options SVGs
    (Slides 4-6), Topology Scorecard (Slide 7), Sticky/XFF/SNAT Matrix (Slide 8), Joint
    Responsibility Matrix (Slide 9), and Huawei Private Cloud T9-T12 Placeholders (Slide 10).
  - Engineering Reference owns ONLY unique engineering deep-dives & lookup appendices (12 slides):
      Slide 1:  Cross-Deck Index & Engineering Reference Guide
      Slide 2:  Current Baseline Invariants vs. Target Layer Controls (r2800 / F5OS-A 1.8.0+)
      Slide 3:  Architecture Planes & Parallel Paths (EnterpriseWAF_Architecture_Planes.svg)
      Slide 4:  Health-Check Placement & Ownership H1-H6 (EnterpriseWAF_Health_Check_Placement.svg)
      Slide 5:  BIG-IP DNS (GTM) Probing, Synchronization & Convergence Model
      Slide 6:  Shared Dependency Failure Cascade vs. Dependency-Local Recovery (XD1)
      Slide 7:  99.95% Total Availability Budget (Managed + Unmanaged) & Recovery Classes (R0-R4)
      Slide 8:  Cross-Site Contingency Patterns (X2A, X2B, XD1)
      Slide 9:  Component Assessment of the 25% User-Impact Rule (Per Tenant / Per Site)
      Slide 10: Implementation Sequence (Phases 0-6), Six Guardrails (§15D) & Acceptance Gates
      Slide 11: Appendix A — Recovery Timing Shorthand (T1-T12, incl. T6a/T6b & Huawei T9-T12)
      Slide 12: Appendix B — Executive Glossary of Acronyms & Architecture Codes
"""

from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.dml import MSO_LINE_DASH_STYLE
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "EnterpriseWAF_Engineering_Reference.pptx"
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

NAVY = RGBColor(6, 55, 95)
NAVY2 = RGBColor(11, 76, 116)
TEAL = RGBColor(15, 139, 141)
CYAN = RGBColor(220, 245, 248)
GREEN = RGBColor(223, 245, 193)
PURPLE = RGBColor(237, 232, 255)
PURPLE_LINE = RGBColor(92, 76, 210)
LIGHT = RGBColor(246, 249, 252)
MID = RGBColor(219, 230, 239)
DARK = RGBColor(22, 36, 50)
ORANGE = RGBColor(209, 119, 20)
WHITE = RGBColor(255, 255, 255)
RED = RGBColor(190, 49, 68)
SLATE = RGBColor(74, 91, 107)
GOLD = RGBColor(226, 191, 80)
PALEGREEN = RGBColor(235, 248, 233)
PALEYELLOW = RGBColor(255, 247, 220)
PALERED = RGBColor(255, 240, 240)
FONT = "Liberation Sans"
TOTAL_SLIDES = 12


def slide():
    return prs.slides.add_slide(prs.slide_layouts[6])


def add_text(
    s,
    text,
    x,
    y,
    w,
    h,
    size=14,
    bold=False,
    color=DARK,
    align=PP_ALIGN.LEFT,
    fill=None,
    line=None,
    radius=True,
    anchor=MSO_ANCHOR.MIDDLE,
    margin_x=0.10,
    margin_y=0.05,
):
    sh = s.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE,
        Inches(x),
        Inches(y),
        Inches(w),
        Inches(h),
    )
    if radius and len(sh.adjustments) > 0:
        sh.adjustments[0] = 0.08
    if fill is None:
        sh.fill.background()
    else:
        sh.fill.solid()
        sh.fill.fore_color.rgb = fill
    if line is None:
        sh.line.fill.background()
    else:
        sh.line.color.rgb = line
        sh.line.width = Pt(1.2)
    tf = sh.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(margin_x)
    tf.margin_top = tf.margin_bottom = Inches(margin_y)
    p = tf.paragraphs[0]
    p.text = text
    p.alignment = align
    p.font.name = FONT
    p.font.size = Pt(size)
    p.font.bold = bold
    p.font.color.rgb = color
    return sh


def box(s, text, x, y, w, h, fill=CYAN, line=NAVY, size=11, bold=True):
    return add_text(s, text, x, y, w, h, size, bold, DARK, PP_ALIGN.CENTER, fill, line)


def arrow(s, x1, y1, x2, y2, color=NAVY, width=2, dash=False, both=False):
    ln = s.shapes.add_connector(
        MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2)
    )
    ln.line.color.rgb = color
    ln.line.width = Pt(width)
    if dash:
        ln.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    l = ln.line._get_or_add_ln()
    l.append(
        parse_xml(
            f'<a:headEnd {nsdecls("a")} type="triangle"/>'
            if both
            else f'<a:headEnd {nsdecls("a")} type="none"/>'
        )
    )
    l.append(parse_xml(f'<a:tailEnd {nsdecls("a")} type="triangle"/>'))
    return ln


def title(s, t, st=None, tsize=22):
    add_text(s, t, 0.45, 0.16, 12.45, 0.46, tsize, True, NAVY, radius=False)
    if st:
        add_text(s, st, 0.47, 0.66, 12.35, 0.30, 10.3, False, SLATE, radius=False)


def footer(s, n):
    add_text(
        s,
        "End-to-end application delivery — engineering reference appendix",
        0.48,
        7.20,
        5.8,
        0.18,
        7.8,
        False,
        SLATE,
        radius=False,
    )
    add_text(
        s,
        f"Dec 2026  •  {n} / {TOTAL_SLIDES}",
        11.20,
        7.20,
        1.60,
        0.18,
        7.8,
        False,
        SLATE,
        PP_ALIGN.RIGHT,
        radius=False,
    )


def legend_bar(s, text):
    add_text(
        s,
        text,
        0.38,
        6.84,
        12.57,
        0.29,
        7.3,
        False,
        NAVY,
        PP_ALIGN.LEFT,
        RGBColor(238, 244, 249),
        MID,
        radius=True,
    )


def bullet_block(s, heading, items, x, y, w, h, fill=LIGHT, line=MID, headfill=NAVY, fs=10.5, space_after=7):
    add_text(s, heading, x, y, w, 0.42, 12.0, True, WHITE, PP_ALIGN.CENTER, headfill, headfill)
    sh = s.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(x),
        Inches(y + 0.48),
        Inches(w),
        Inches(h - 0.48),
    )
    if len(sh.adjustments) > 0:
        sh.adjustments[0] = 0.05
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill
    sh.line.color.rgb = line
    sh.line.width = Pt(1.2)
    tf = sh.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.margin_left = tf.margin_right = Inches(0.18)
    tf.margin_top = Inches(0.16)
    tf.margin_bottom = Inches(0.10)
    for idx, item in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.text = "• " + item
        p.alignment = PP_ALIGN.LEFT
        p.space_after = Pt(space_after)
        p.font.name = FONT
        p.font.size = Pt(fs)
        p.font.color.rgb = DARK


def simple_table(s, headers, rows, x, y, colw, rowh=0.46, fs=9.2, headh=None, aligns=None, margin_x=0.08, margin_y=0.04):
    hh = headh if headh is not None else rowh
    xx = x
    for i, h in enumerate(headers):
        add_text(s, h, xx, y, colw[i], hh, fs + 0.3, True, WHITE, PP_ALIGN.CENTER, NAVY, NAVY, margin_x=margin_x, margin_y=margin_y)
        xx += colw[i]
    yy = y + hh
    for r, row in enumerate(rows):
        xx = x
        f = LIGHT if r % 2 == 0 else WHITE
        for i, v in enumerate(row):
            al = aligns[i] if aligns else PP_ALIGN.CENTER
            add_text(s, str(v), xx, yy, colw[i], rowh, fs, False, DARK, al, f, MID, margin_x=margin_x, margin_y=margin_y)
            xx += colw[i]
        yy += rowh


# =============================================================================
# Slide 1 — Cross-Deck Navigation Index & Engineering Reference Guide
# =============================================================================
s = slide()
add_text(
    s,
    "Engineering Reference Appendix — Resilient App Delivery",
    0.50,
    0.34,
    12.33,
    0.60,
    24.5,
    True,
    WHITE,
    PP_ALIGN.LEFT,
    NAVY,
    NAVY,
)
add_text(
    s,
    "Zero-overlap technical companion to the 10-slide Executive Briefing  •  BIG-IP 17.5.x → r2800 (F5OS-A 1.8.0+ / 21.1.x+)  •  99.95% & ≤ 25% per tenant/site",
    0.52,
    1.00,
    12.30,
    0.36,
    10.8,
    False,
    NAVY,
    radius=False,
)
bullet_block(
    s,
    "Deck 1: Executive Briefing (10 Slides — Live Meeting Deck)",
    [
        "Slides 1–3: Plain-English Executive Themes (Joint responsibility, 99.95% Tier-1, ≤ 25% per tenant/site, layered health, shortlist & 90-day plan)",
        "Slide 4: Current-State End-to-End Topology SVG (spanning logical CFW edge across Site 1 & Site 2)",
        "Slide 5: Target Layered Health-Monitoring Topology SVG (H2/H3/H4/H6 + app readiness contract)",
        "Slide 6: Visual WAF Topology Options SVG (W1-3/W1-2, W2–W4, S1/S1+2, S2 & confirmed r2800 standard)",
        "Slide 7: Plain-English Topology Variant Scorecard (≤ 25% per tenant/site, 99.95%, outage & trade-offs)",
        "Slide 8: End-to-End Path Consistency Matrix (sticky sessions, client-IP XFF, Source NAT & speed)",
        "Slide 9: Joint Responsibility Matrix by Fault Domain (Infra vs. App obligations + 25% summary)",
        "Slide 10: Huawei Private-Cloud Recovery Placeholders (CFW T9, ELB T10, K8s T11 & VM T12 — TBD)",
    ],
    0.50,
    1.50,
    5.96,
    4.28,
    CYAN,
    MID,
    NAVY,
    9.0,
    space_after=5,
)
bullet_block(
    s,
    "Deck 2: This Engineering Reference (12 Slides — Deep-Dives)",
    [
        "Slide 2: Current Baseline Invariants vs. Target Layer Controls & Confirmed r2800 Hardware Envelope",
        "Slide 3: Architecture Planes & Parallel Paths SVG (Client/DNS control plane vs. External/Internal paths)",
        "Slide 4: Health-Check Placement & Team Ownership SVG (H1–H6 + official MyF5 KB guardrails)",
        "Slide 5: BIG-IP DNS (GTM) Probing, Sync & 7-Stage Convergence Model (Specific Prober Pools)",
        "Slide 6: Shared Dependency Failure Cascade vs. Dependency-Local Recovery (App A/D → B1/B2 → C, XD1)",
        "Slide 7: 99.95% Combined Availability Budget (Managed + Unmanaged) & Recovery Classes (R0–R4)",
        "Slide 8: Cross-Site Contingency Patterns (X2A Remote WAF, X2B Front-End Route-Back & XD1)",
        "Slide 9: 12-Layer Component Assessment of the 25% User-Impact Rule (Virtual WAF vs. Physical Host)",
        "Slide 10: Implementation Sequence (Phases 0–6), Six Guardrails (§15D) & Acceptance Gates",
        "Slides 11–12: Appendix A (T1–T12 Timing Shorthand, incl. T6a/T6b) & Appendix B (Full Glossary)",
    ],
    6.86,
    1.50,
    5.97,
    4.28,
    PALEGREEN,
    RGBColor(92, 164, 82),
    TEAL,
    8.6,
    space_after=4,
)
add_text(
    s,
    "Single-Source Rule: Diagrams, scorecards, and cloud placeholders appear ONCE across the two decks to prevent drift. Present Deck 1 in live reviews; open Deck 2 for engineering deep-dives, F5 KBs, 25% physical-host assessment, and code lookups.",
    0.50,
    5.94,
    12.33,
    0.76,
    9.6,
    True,
    NAVY,
    PP_ALIGN.CENTER,
    PALEYELLOW,
    GOLD,
)
legend_bar(
    s,
    "Authoritative Sources:  current_architecture_and_invariants.md (CURRENT)  •  future_architecture_improvements.md (TARGET)  •  phase0_discovery_and_signoff_checklist.md (DAYS 1–30)",
)
footer(s, 1)


# =============================================================================
# Slide 2 — Separate Current Invariants from Target Controls (+ r2800 Standard)
# =============================================================================
s = slide()
title(
    s,
    "Separate baseline invariants from target layer controls",
    "Keep validated current facts & enterprise invariants distinct from target-state infra/app improvements and r2800 rebuild.",
)
bullet_block(
    s,
    "CURRENT baseline & enterprise invariants",
    [
        "2 sites; edge GTM cluster/site; 2×2 HA edge FWs & separate internal FW (NetSec); logical CFW → ELB (Cloud); App A/B/C/D (Apps)",
        "F5/ADC: tenant LTM HA pairs (2/tenant/site) + WAF tier (Phase 1 focus) on BIG-IP 17.5.x (EoTS Jan 1, 2029, K15643)",
        "Invariant — Client IP tracking: some apps require real external IP (via no-SNAT, SNAT+XFF at 1st L7 hop, or ELB-injected headers)",
        "Invariant — App classes: stateless (AT1), stateful + potential sticky sessions (AT2), WebSockets (AT3), non-web L4 (AT4)",
        "Targets: 99.95% combined (managed + unmanaged) & ≤ 25% of active users disrupted per tenant per site",
        "Unknown / validate in Phase 0: current GTM monitor depth, probers, TLS termination, SNAT, sticky config & Huawei T9–T12",
    ],
    0.55,
    1.16,
    5.92,
    4.78,
    LIGHT,
    MID,
    NAVY,
    9.5,
)
bullet_block(
    s,
    "TARGET controls (Joint Infra + App) & r2800 rebuild",
    [
        "Infra — Layered L7 health (H1–H6), Specific Prober Pools (K08433560), NAT Translation maps (K14707) & separate ext/int VIP state",
        "Infra — Consistent sticky path (ELB cookie + LTM OneConnect/CARP), multi-IP SNAT Pools, XFF/ELB header injection & App B XD1",
        "App — Own /health/ready + Receive Disable drain (K12818), client auto-recovery (T6a) & externalized server state (T6b)",
        "Topology — S1+2 (4+2=6 WAFs/site for rolling + outage + canary) vs. W1-3 (test local user impact); W1-2 needs X2A",
        "Confirmed rebuild: rSeries r2800 pizza boxes ONLY (F5OS-A 1.8.0+; max 2 tenants/box; BIG-IP 21.1.x+; no blade chassis)",
        "r2800 guardrails: single 480 GB SSD (no RAID-1) + no FPGA + no STP (K000152319) → K+2 spread, remote HSL, LACP LAGs & cloud-init",
    ],
    6.86,
    1.16,
    5.92,
    4.78,
    PALEGREEN,
    RGBColor(92, 164, 82),
    TEAL,
    9.5,
)
add_text(
    s,
    "Joint Responsibility Rule: Infrastructure delivers resilient layers, routing/XFF & health steering; Applications deliver T6a/T6b recovery & readiness contracts — never draw target controls as deployed facts.",
    0.55,
    6.10,
    12.23,
    0.58,
    9.8,
    True,
    NAVY,
    PP_ALIGN.CENTER,
    PALEYELLOW,
    GOLD,
)
legend_bar(
    s,
    "Key:  AT1–AT4 = Stateless/Stateful/WebSocket/L4  •  XD1 = App B1→B2 fallback  •  X2A = Remote WAF borrow  •  CARP = Stateless hash  •  STP = Spanning Tree (unsupported on r2800)  •  T6a/T6b = Client/Server recovery",
)
footer(s, 2)


# =============================================================================
# Slides 3 & 4 — Populated by replace_engineering_reference_slides.py from SVGs
# (Architecture Planes + Health-Check Placement H1-H6; the 3 core topology/options
#  SVGs live uniquely in Executive Briefing Slides 4-6 to prevent deck overlap!)
# =============================================================================
for _placeholder_title in (
    "Slide 3 placeholder — replaced by EnterpriseWAF_Architecture_Planes.svg",
    "Slide 4 placeholder — replaced by EnterpriseWAF_Health_Check_Placement.svg",
):
    s = slide()
    add_text(s, _placeholder_title, 1.0, 3.2, 11.3, 0.6, 14, False, SLATE, PP_ALIGN.CENTER, radius=False)


# =============================================================================
# Slide 5 — BIG-IP DNS (GTM) Probing, Synchronization & Convergence Model
# =============================================================================
s = slide()
title(
    s,
    "BIG-IP DNS (GTM) probing and convergence must be explicit",
    "Cluster synchronization shares global state, but does not automatically mean every GTM directly probes every remote endpoint.",
)
box(s, "Site 1\nGTM cluster", 0.65, 1.38, 2.05, 0.76, GREEN, NAVY, 12)
box(s, "Site 2\nGTM cluster", 10.63, 1.38, 2.05, 0.76, GREEN, NAVY, 12)
arrow(s, 2.74, 1.76, 10.59, 1.76, TEAL, width=2.4, dash=True, both=True)
add_text(
    s,
    "sync group: configuration / health state / probing responsibility",
    4.1,
    1.36,
    5.1,
    0.34,
    9.5,
    True,
    TEAL,
    PP_ALIGN.CENTER,
    radius=False,
)

steps = [
    ("1", "Path fails"),
    ("2", "Local detector\nsees failure"),
    ("3", "GTM gets\nhealth state"),
    ("4", "GTM global state\nconverges"),
    ("5", "DNS answer\nchanges"),
    ("6", "DNS TTL cache\n+ re-lookup"),
    ("7", "App recovery\n(T6a / T6b)"),
]
for i, (n, t) in enumerate(steps):
    x = 0.45 + i * 1.82
    add_text(s, n, x + 0.56, 2.52, 0.36, 0.34, 10.5, True, WHITE, PP_ALIGN.CENTER, NAVY2, NAVY2)
    add_text(s, t, x, 2.92, 1.48, 0.82, 8.8, True, DARK, PP_ALIGN.CENTER, LIGHT, MID)
    if i < 6:
        arrow(s, x + 1.52, 3.33, x + 1.78, 3.33, NAVY, width=2.0)

bullet_block(
    s,
    "If probes are site-local only",
    [
        "Remote GTM learns failure through synchronization / timeout behavior",
        "Measure that state-learning delay before DNS Time-to-Live (TTL)",
        "Do not assume 30s DNS TTL equals total user failover time",
        "Upgrade BIG-IP DNS before LTM + push big3d health agent (K25923322)",
    ],
    0.65,
    4.10,
    5.8,
    2.54,
    PALEYELLOW,
    ORANGE,
    NAVY,
    9.9,
)
bullet_block(
    s,
    "Target prober rule (official F5 guardrails)",
    [
        "Configure Specific Prober Pools per zone (K08433560; avoid K000163083 fallback)",
        "External FW NAT VIPs need Address + Translation (auto-discovery off, K14707)",
        "Avoid duplicate monitors on both LTM & GTM Virtual Servers (K5431)",
        "Loss of inter-site link alone must never withdraw a healthy local site",
    ],
    6.88,
    4.10,
    5.8,
    2.54,
    PALEGREEN,
    RGBColor(92, 164, 82),
    NAVY,
    9.9,
)
legend_bar(
    s,
    "Key:  GTM = BIG-IP DNS  •  LTM = Local Traffic Manager  •  VIP = Virtual IP  •  TTL = DNS cache lifetime  •  big3d = F5 health agent  •  T6a = Client recovery (auto vs manual user steps)  •  T6b = Server app/state recovery",
)
footer(s, 5)


# =============================================================================
# Slide 6 — Shared Dependency Cascade vs. Dependency-Local Recovery (XD1)
# =============================================================================
s = slide()
title(
    s,
    "Shared dependency failure can create a multi-application outage",
    "End-to-end health design must avoid turning one shared App B failure into App A / C / D site withdrawals (App & Cloud team alignment).",
)
add_text(s, "Current / no dependency-local fallback", 0.6, 1.25, 5.9, 0.42, 13.0, True, RED, PP_ALIGN.CENTER, PALERED, RED)
box(s, "App B local\nFAILS", 2.35, 1.95, 2.35, 0.7, PALERED, RED, 11)
arrow(s, 3.52, 2.65, 1.52, 3.28, RED)
arrow(s, 3.52, 2.65, 3.52, 3.28, RED)
arrow(s, 3.52, 2.65, 5.52, 3.28, RED)
for txt, x in [("App A", 0.75), ("App C", 2.75), ("App D", 4.75)]:
    box(s, txt + "\ntimeout/retry", x, 3.3, 1.55, 0.68, PALEYELLOW, ORANGE, 10)
add_text(
    s,
    "connection pools fill → readiness may fail → GTM can withdraw multiple VIPs → Site 2 surge",
    0.75,
    4.42,
    5.55,
    0.88,
    10.4,
    True,
    RED,
    PP_ALIGN.CENTER,
    PALERED,
    RED,
)
add_text(s, "Target: dependency-local recovery (XD1)", 6.8, 1.25, 5.9, 0.42, 13.0, True, TEAL, PP_ALIGN.CENTER, PALEGREEN, TEAL)
box(s, "App A / D stay local", 7.05, 2.0, 2.15, 0.65, GREEN, NAVY, 11)
box(s, "App B service VIP /\ndiscovery (H5)", 9.65, 2.0, 2.45, 0.65, CYAN, NAVY, 9.8)
arrow(s, 9.22, 2.32, 9.62, 2.32)
box(s, "App B1 (Site 1)\npreferred", 7.75, 3.3, 1.75, 0.68, GREEN, NAVY, 9.8)
box(s, "App B2 (Site 2)\nfallback", 10.2, 3.3, 1.75, 0.68, GREEN, NAVY, 9.8)
arrow(s, 10.88, 2.65, 8.62, 3.28)
arrow(s, 10.88, 2.65, 11.08, 3.28, TEAL, dash=True)
add_text(
    s,
    "B1 failure → withdraw B1 (LTM Reject, K15095) → bounded retry to B2 → App A / D stay in Site 1",
    7.05,
    4.42,
    5.45,
    0.88,
    10.3,
    True,
    NAVY,
    PP_ALIGN.CENTER,
    PALEGREEN,
    RGBColor(92, 164, 82),
)
add_text(
    s,
    "Health contract caution: App A should not report globally unhealthy merely because an optional App B / C feature is degraded.",
    0.85,
    6.02,
    11.63,
    0.56,
    10.4,
    True,
    NAVY,
    PP_ALIGN.CENTER,
    PALEYELLOW,
    GOLD,
)
legend_bar(
    s,
    "Key:  XD1 = Dependency-local recovery (App A/D stay in Site 1 using remote App B2)  •  H5 = Shared dependency health layer  •  GTM = BIG-IP DNS  •  VIP = Virtual IP  •  LTM Reject (K15095) = Immediate TCP reset on failed member",
)
footer(s, 6)


# =============================================================================
# Slide 7 — 99.95% Total Availability (Managed + Unmanaged) & Recovery Classes
# =============================================================================
s = slide()
title(
    s,
    "99.95% total availability (managed + unmanaged outages)",
    "Target benchmark (active WAF pool + layered L7 + X2A/XD1); at 4 changes/yr per stack (~36 waves/yr), every tier must roll cleanly.",
)
add_text(s, "99.95% TOTAL budget", 0.45, 1.16, 3.35, 0.36, 12.2, True, WHITE, PP_ALIGN.CENTER, NAVY, NAVY)
add_text(
    s,
    "4h 22m 48s / year\n(21m 54s/mo • ~5m 2s/wk)",
    0.45,
    1.56,
    3.35,
    0.76,
    11.8,
    True,
    WHITE,
    PP_ALIGN.CENTER,
    NAVY2,
    NAVY2,
)
add_text(
    s,
    "Includes BOTH managed (planned changes/patching) & unmanaged (unplanned) outages combined",
    0.45,
    2.38,
    3.35,
    0.64,
    8.8,
    True,
    RED,
    PP_ALIGN.CENTER,
    PALERED,
    RED,
)
bullet_block(
    s,
    "Recovery classes (R0–R4)",
    [
        "R0 — Zero user impact (hidden by HA/pool)",
        "R1 — Auto local recovery (seconds-scale)",
        "R2 — Auto cross-site component / dependency (X2A / X2B / XD1)",
        "R3 — Auto site / DNS failover (TTL + app)",
        "R4 — Manual / warm-DR recovery (minutes+)",
    ],
    0.45,
    3.12,
    3.35,
    2.80,
    LIGHT,
    MID,
    TEAL,
    8.5,
)

rows = [
    ("Planned node maintenance", "Rolling drain (Receive Disable, K12818)", "R0 / R1 (no outage)"),
    ("1 backend / Pod / VM", "Local Cloud ELB / LTM pool (H2)", "R0 / R1 (local auto)"),
    ("1 WAF node", "Local LTM WAF pool (Action=Reject)", "R0 / R1 (local auto)"),
    ("1 LTM HA peer", "HA peer failover (~3s + convergence)", "R1 (local auto)"),
    ("Whole local WAF tier", "Cross-site WAF borrow (X2A) or GTM", "R2 (X2A) or R3"),
    ("Whole external / internal path", "BIG-IP DNS (GTM) L7 steering (H3/H4)", "R3 (site/VIP move)"),
    ("Shared App B local failure", "App B service VIP fallback (H5 / XD1)", "R2 (XD1 local stay)"),
    ("Whole site failure", "BIG-IP DNS (GTM) + Site 2 DR", "R3 (or R4 if manual)"),
]
simple_table(
    s,
    ["Outage / failure event", "Best recovery domain & tier", "Target recovery class"],
    rows,
    4.00,
    1.16,
    [2.95, 3.65, 2.25],
    rowh=0.54,
    fs=8.8,
    headh=0.42,
)
add_text(
    s,
    "Management test: at 4 updates/yr per stack, rolling R0/R1 changes use ~4–12 min/yr — but offline App/DB restarts or manual T6a user steps can burn 180+ min/yr before 1 failure (K+2 active WAFs protect r2800 single-SSD & host reboots).",
    0.45,
    6.06,
    12.40,
    0.64,
    9.4,
    True,
    NAVY,
    PP_ALIGN.CENTER,
    PALEYELLOW,
    GOLD,
)
legend_bar(
    s,
    "Key:  H2/H3/H4/H5 = Local / External VIP / Internal VIP / App B health layers  •  X2A/X2B/XD1 = Remote WAF / Remote Front-End / App B fallback  •  K+2 = Peak + 2 active WAFs  •  T6a = Client recovery (auto vs manual user steps)",
)
footer(s, 7)


# =============================================================================
# Slide 8 — Cross-Site Contingency Capability (Target R2 Patterns)
# =============================================================================
s = slide()
title(
    s,
    "Cross-site capability (R2): target contingency, not dependency",
    "Design early where it avoids full site failover; requires Source NAT (SNAT) Pool + X-Forwarded-For (XFF) trust for route-back.",
    tsize=21.5,
)
bullet_block(
    s,
    "X2A — Remote WAF borrow",
    [
        "Local LTM survives; borrows Site 2 WAF pool",
        "Routes traffic back to healthy local Cloud FW / app",
        "Avoids DNS TTL delay & full application DR move",
        "Requires SNAT Pool + HTTP X-Forwarded-For (XFF) + AWAF Trust XFF (K4816)",
        "Cannot bypass a failed local Cloud Firewall (CFW)",
    ],
    0.55,
    1.24,
    3.8,
    4.56,
    PALEGREEN,
    MID,
    TEAL,
    10.0,
)
bullet_block(
    s,
    "X2B — Remote front-end route-back",
    [
        "Local edge FW / LTM / WAF tier lost",
        "Site 2 edge / LTM / WAF receives external client",
        "Routes back over inter-site link to healthy Site 1 Cloud FW / app",
        "Still incurs GTM / DNS Time-to-Live (TTL) convergence",
        "Degraded split-site state; validate firewall symmetry",
    ],
    4.76,
    1.24,
    3.8,
    4.56,
    LIGHT,
    MID,
    TEAL,
    10.0,
)
bullet_block(
    s,
    "XD1 — Dependency fallback (App B)",
    [
        "App A and App D remain running in Site 1",
        "App B service VIP prefers local Site 1 (B1)",
        "Site 2 (B2) acts as lower-priority fallback",
        "Prevents shared App B cascade across multiple apps",
        "Requires bounded timeouts, retry budget & compatible state",
    ],
    8.98,
    1.24,
    3.8,
    4.56,
    GREEN,
    MID,
    TEAL,
    10.0,
)
add_text(
    s,
    "Invariant: healthy local service must never depend on the inter-site link. Always test inter-site network partition while both sites are healthy.",
    0.55,
    6.04,
    12.23,
    0.60,
    10.3,
    True,
    NAVY,
    PP_ALIGN.CENTER,
    PALEYELLOW,
    GOLD,
)
legend_bar(
    s,
    "Key:  R2 = Auto cross-site component recovery  •  X2A = Remote WAF borrow  •  X2B = Remote front-end route-back  •  XD1 = App B1→B2 fallback  •  X2C = Full site DR  •  SNAT = Source NAT  •  XFF = X-Forwarded-For  •  CFW = Cloud FW",
)
footer(s, 8)


# =============================================================================
# Slide 9 — Component Assessment of the 25% User-Impact Rule (Per Tenant/Site)
# =============================================================================
s = slide()
title(
    s,
    "Component assessment: ≤ 25% user impact per tenant per site",
    "Evaluate each tenant & site independently across drained maintenance, abrupt physical host loss, and shared policy/service faults (future_architecture_improvements.md §15C).",
    tsize=19.4,
)
impact_rows = [
    (
        "External FW & leased lines",
        "Conditional (member HA)\nChallenge (pair / route)",
        "Map active users to ingress paths; if 1 pair carries 50% of local users, pair loss breaches 25%. Test stateful takeover & alternate routing from outside the FW.",
    ),
    (
        "External / internal DNS & GTM",
        "Conditional (1 DNS peer)\nChallenge (bad answer / VIP)",
        "Test fresh lookups vs. existing connections independently across ext/int resolvers; track original site's cohort through DNS TTL expiry & reconnect.",
    ),
    (
        "Tenant LTM HA pair",
        "Conditional (peer upgrade)\nChallenge (active VIP / pair)",
        "One active traffic group may serve 100% of local cohort; test VIP takeover with in-flight writes & WebSockets (repeat per tenant for S2; N/A for W2a/W4b).",
    ),
    (
        "WAF — Dedicated W1-3",
        "Conditional (drained node)\nChallenge (abrupt host loss)",
        "With 3 equally loaded hosts, 1 carries ~33% of local flows (>25%). Test hard physical host loss & maintenance+fault separately from drained instance upgrade.",
    ),
    (
        "WAF — Shared S1 / S1+2",
        "Conditional (gated canary)\nChallenge (host / policy)",
        "4 or 6 equal hosts carry 25% or ~17% when evenly spread; with 1 of 4 drained, next host carries ~33%. Global policy push can block 100% of a tenant.",
    ),
    (
        "Other WAFs (W1-2/W2/W3/W4/S2)",
        "Challenge (W1-2/W2/W3/W4)\nFails (S2 shared LTM+WAF)",
        "W1-2 & W3 can place ~50% on 1 of 2 active nodes; test W3 reserve contention, W2 active-owner loss, W4 per-site layout; S2 shares LTM + WAF blast radius.",
    ),
    (
        "Internal FW & Logical CFW (T9)",
        "Conditional (Int FW HA)\nUnverified (CFW HA / 2-site)",
        "Test internal user/app paths independently; map physical members beneath logical 2-site CFW edge; X2A remote WAF still cannot bypass a failed local CFW.",
    ),
    (
        "Cloud ELB / Ingress (T10)",
        "Conditional (backend drain)\nUnverified (ELB HA / VIP)",
        "Compare sticky vs. non-sticky users; test backend target removal, ELB dataplane HA takeover & whole-listener loss separately; measure T10 + T6.",
    ),
    (
        "Kubernetes Pod / Worker (T11)",
        "Conditional (drained Pod)\nChallenge (worker / rollout)",
        "Map Pods to workers & users; test readiness & preStop/PDB drain, then remove a worker with all its Pods; verify surviving capacity, sessions & reconnects.",
    ),
    (
        "VM/Host (T12) & Shared Deps/Site",
        "Conditional (drained VM)\nChallenge (host / App B / site)",
        "Verify multi-host VM anti-affinity; host VM HA restart restores capacity after disruption; critical App B or site loss can expose 100% of original cohort.",
    ),
]
# y=1.04, headh=0.34, 10 rows * 0.45 = 4.50 => ends at y=5.88 (clean gap before banner at y=5.96!)
simple_table(
    s,
    [
        "Layer & Component",
        "Design Assessment",
        "What Determines Pass / Fail for One Tenant at One Site (Phase 0 Acceptance Evidence)",
    ],
    impact_rows,
    0.38,
    1.04,
    [2.38, 2.28, 7.91],
    rowh=0.45,
    fs=7.4,
    headh=0.34,
    aligns=[PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    margin_x=0.07,
    margin_y=0.03,
)
add_text(
    s,
    "Illustrative Placement Example: 600 local users across 6 virtual WAFs on 3 hosts = 100/instance (16.7% ≤ 25%) vs. 200/host on abrupt host loss (33.3% > 150-user cap = FAIL). In the 2-tenant-per-r2800 layout (3 hosts), 1 physical host loss exposes ~33% of EACH tenant's flows — test drain vs. physical host loss separately.",
    0.38,
    5.96,
    12.57,
    0.78,
    8.2,
    True,
    NAVY,
    PP_ALIGN.CENTER,
    PALEYELLOW,
    GOLD,
)
legend_bar(
    s,
    "Assessment Key:  Meets = ≤25% observed  •  Conditional = recovery path can meet rule  •  Challenge = credible event can exceed 25%  •  Unverified = evidence missing  •  Count distinct disrupted users once across retries",
)
footer(s, 9)


# =============================================================================
# Slide 10 — Implementation Sequence, Six Guardrails (§15D) & Acceptance Gates
# =============================================================================
s = slide()
title(
    s,
    "Implementation sequence, six guardrails & acceptance gates",
    "Execute Phase 0 checklist first, lock RACI + Tier 1/2/3 SLO eligibility, and cut over via parallel r2800 build ahead of Jan 2029 EoTS.",
)
phases = [
    ("0", "Phase 0 checklist:\nmonitors, certs, XFF,\nr2800 & T9–T12"),
    ("1", "Lock S1+2/W1-3,\nTier 1/2/3 SLOs &\ncross-team RACI"),
    ("2", "Ext + int L7 VIP\nhealth, AS3 code &\nX-Correlation-ID"),
    ("3", "Specific Prober\nPools & business\nH6 synthetics"),
    ("4", "Pilot App B1→B2\nXD1 recovery &\nretry jitter"),
    ("5", "Parallel r2800\ncanary cutover\n+ instant rollback"),
    ("6", "Fault-inject &\nprove 99.95% &\n≤25% per tenant"),
]
for i, (n, t) in enumerate(phases):
    x = 0.45 + i * 1.82
    add_text(s, n, x + 0.56, 1.18, 0.36, 0.34, 10.5, True, WHITE, PP_ALIGN.CENTER, TEAL, TEAL)
    add_text(s, t, x, 1.58, 1.48, 1.02, 8.2, True, DARK, PP_ALIGN.CENTER, LIGHT, MID)
    if i < 6:
        arrow(s, x + 1.52, 2.09, x + 1.78, 2.09, TEAL, width=2.0)

checks = [
    "Ext/int L7 contracts, Tier 1/2/3 list & RACI signed",
    "1 WAF/node failure stays local R0/R1 (Action=Reject)",
    "Automated TLS/mTLS cert renewal + 30/14/7d alerts",
    "Inter-site link loss never withdraws a healthy local site",
    "Business H6 synthetics catch WAF 403s + X-Correlation-ID",
    "App A/B/C/D cascade, XD1 & T6a retry-storm jitter tested",
    "AT1–AT4 sticky, XFF/ELB, SNAT Pool & no-OneConnect WS",
    "Declarative AS3/WAF + ≤25% tenant/site canary + 403 runbook",
    "Parallel r2800 LACP (no STP), HSL, cloud-init & rollback",
]
add_text(s, "Cross-team acceptance gates & six operational guardrails (§15D) before claiming Tier-1 99.95%", 0.55, 2.90, 11.5, 0.38, 12.0, True, NAVY, radius=False)
for i, ch in enumerate(checks):
    x = 0.55 + (i % 3) * 4.12
    y = 3.40 + (i // 3) * 0.76
    add_text(s, "✓", x, y, 0.30, 0.34, 11, True, TEAL, PP_ALIGN.CENTER, radius=False)
    add_text(s, ch, x + 0.32, y, 3.65, 0.54, 8.7, False, DARK, radius=False)
add_text(
    s,
    "Managed-change & cutover safety: never change both sites together; upgrade BIG-IP DNS before LTM (big3d_install); cut over 17.5.x → r2800 in parallel (1 tenant/site at a time) keeping 17.5.x warm for instant rollback.",
    0.55,
    5.96,
    12.25,
    0.72,
    9.4,
    True,
    NAVY,
    PP_ALIGN.CENTER,
    PALEYELLOW,
    GOLD,
)
legend_bar(
    s,
    "Key:  S1+2/W1-3 = Target WAF tiers  •  H6 = Business synthetic SLO  •  XD1 = App B1→B2  •  AS3 = Declarative F5 config-as-code  •  T6a = Client recovery  •  AT1–AT4 = App classes  •  LACP/STP = L2 link agg/Spanning Tree",
)
footer(s, 10)


# =============================================================================
# Slide 11 — Appendix A: Recovery Timing Shorthand (T1-T12, incl. T6a/T6b)
# =============================================================================
s = slide()
title(
    s,
    "Appendix A — recovery timing shorthand (T1–T12, incl. T6a / T6b)",
    "Planning categories, not vendor SLAs. Measure RTO = Infra/DNS + T6b (server) + T6a (client). Full Huawei Cloud T9–T12 behaviour table: Executive Briefing Slide 10.",
    tsize=19.6,
)
rows = [
    ("T1", "BIG-IP HA peer / device failover", "~3s+ detection (Failover.NetTimeoutSec=3) + HA convergence (automated R1)"),
    ("T2", "LTM / WAF pool member detection", "commonly up to ~16s (5s/16s default); set Action On Service Down=Reject (automated R1)"),
    ("T3", "GTM health observation", "monitor / config specific (direct default 30s / 120s; LTM-assisted faster via iQuery)"),
    ("T4", "GTM state + DNS convergence", "state learning/sync + answer + DNS TTL (30s default) / client re-lookup"),
    ("T5", "Manual server / operational recovery", "minutes to hours — passive-site app startup, manual DB failover/promotion, hung-pool clear, manual rollback (R4)"),
    ("T6a", "Client-side application recovery", "Auto (seconds): retry/backoff/jitter, DNS re-lookup, silent re-auth, WS reconnect  |  Poorly architected (mins+): manual user refresh/re-login"),
    ("T6b", "Server-side app & state recovery", "Auto (seconds–~2 min): externalized session lookup, DB/service pool reset, app/state readiness, idempotent reconcile (vs. T5 manual)"),
    ("T7", "Failback", "controlled return to primary (auto-failback default 60s if enabled; prefer controlled failback)"),
    ("T8", "DNS / cache / existing sockets", "behavior modifier (existing TCP sockets stay pinned until reset/timeout), not a duration"),
    ("T9", "Cloud firewall (CFW) recovery", "TBD (Huawei Cloud — Briefing Slide 10): T9A local HA, T9B local path loss, T9C false-green & 2-site common-mode"),
    ("T10", "Cloud ELB / Ingress recovery", "TBD (Huawei Cloud — Briefing Slide 10): T10a backend eject, T10b ELB HA/VIP takeover, T10c entire ELB service loss"),
    ("T11", "Kubernetes Pod & worker recovery", "TBD (Huawei Cloud — Briefing Slide 10): T11a Pod readiness/eject, T11b worker-node eviction/reschedule, T11c CNI/Ingress/CP"),
    ("T12", "VM / hypervisor recovery", "TBD (Huawei Cloud — Briefing Slide 10): T12a VM eject, T12b host HA restart/boot/storage, T12c shared cluster/manual rebuild"),
]
# y=1.10, headh=0.36, 13 rows * 0.37 = 4.81 => ends at y=6.27 (clean gap before banner at y=6.36!)
simple_table(
    s,
    ["Code", "Meaning", "Expected timing & management interpretation"],
    rows,
    0.45,
    1.10,
    [0.88, 3.52, 8.05],
    rowh=0.37,
    fs=7.9,
    headh=0.36,
    aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
)
add_text(
    s,
    "Key distinction: Do NOT reuse F5 timers (T1–T4) for Huawei private-cloud tiers (T9–T12). Poor client recovery (manual T6a refresh/re-login) or manual server/DB DR (T5) turns seconds-scale failovers into minutes-to-hours outages.",
    0.45,
    6.36,
    12.45,
    0.58,
    9.1,
    True,
    NAVY,
    PP_ALIGN.CENTER,
    PALEGREEN,
    RGBColor(92, 164, 82),
)
footer(s, 11)


# =============================================================================
# Slide 12 — Appendix B: Executive Glossary of Acronyms & Shorthand Codes
# =============================================================================
s = slide()
title(
    s,
    "Appendix B — executive glossary of acronyms & codes",
    "Plain-English definitions of every F5, private-cloud, health-layer, timing, topology, and cross-site code used across both decks.",
)
left_terms = [
    ("GTM / BIG-IP DNS", "Global Traffic Manager — F5 DNS control plane for site selection"),
    ("LTM", "Local Traffic Manager — F5 local load balancer & Virtual IP tier"),
    ("WAF / AWAF", "Web Application Firewall / F5 Advanced WAF (formerly ASM)"),
    ("VIP / VS", "Virtual IP / Virtual Server — published application endpoint"),
    ("DSC", "Device Service Clustering — F5 HA synchronization/failover group"),
    ("F5OS-A (r2800)", "F5 appliance hypervisor on r2800 pizza boxes (max 2 tenants on 1.8+)"),
    ("STP / LACP LAG", "Spanning Tree Protocol (unsupported on r2800; use dual-homed LACP LAG)"),
    ("SNAT / OneConnect", "Source NAT (multi-IP SNAT Pool avoids 65k port cap) • HTTP TCP reuse"),
    ("iQuery / big3d", "F5 protocol & agent sharing LTM/VS health metrics with GTM"),
    ("CFW / ELB / XFF", "Logical Cloud FW / Cloud Load Balancer / X-Forwarded-For client IP header"),
    ("T1–T4 / T7–T12", "Infra timings: HA (T1), pool (T2), GTM/DNS (T3/T4), Cloud CFW/ELB/K8s/VM (T9–12)"),
]
right_terms = [
    ("H1 / H2", "Health layers: H1 = Device HA failover • H2 = Local LTM/ELB pool member"),
    ("H3 / H4", "Health layers: H3 = External VIP (GTM) • H4 = Internal VIP (GTM/LTM)"),
    ("H5 / H6", "Health layers: H5 = Shared dependency (App B) • H6 = Independent synthetic SLO"),
    ("R0 / R1", "Recovery classes: R0 = Zero user impact • R1 = Auto local recovery (secs)"),
    ("R2 / R3 / R4", "R2 = Cross-site component • R3 = Auto site/DNS failover • R4 = Manual DR"),
    ("T6a / T6b / T5", "T6a = Client recovery (s auto / m+ manual) • T6b = Server auto • T5 = Manual DR"),
    ("W1-3 / W1-2 / W2–4", "Dedicated WAFs: W1-3 (3/site, N-2) vs W1-2 (2/site, N-1); W2 DSC; W3/W4"),
    ("S1 / S1+2 / S2", "Shared WAFs: S1 (4/site), S1+2 (+2 for rolling/outage/canary), S2 (OOS)"),
    ("X2A / X2B / X2C / XD1", "Cross-site: remote WAF (X2A), remote FE (X2B), full DR (X2C), App B (XD1)"),
    ("CARP / FastL4 / PDB", "Stateless hash persistence • L4 forwarding • K8s PodDisruptionBudget"),
    ("AT1 – AT4 / SLO", "App types (stateless, stateful, WebSocket, L4) • Service Level Objective"),
]
# y=1.14, headh=0.38, 11 rows * 0.44 = 4.84 => ends at y=6.36 (clean gap before note at y=6.48!)
simple_table(
    s,
    ["Term / Code", "Plain-English definition"],
    left_terms,
    0.45,
    1.14,
    [1.85, 4.20],
    rowh=0.44,
    fs=8.1,
    headh=0.38,
    aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT],
)
simple_table(
    s,
    ["Code / Layer", "Plain-English definition"],
    right_terms,
    6.75,
    1.14,
    [1.82, 4.31],
    rowh=0.44,
    fs=8.1,
    headh=0.38,
    aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT],
)
add_text(
    s,
    "Note: Reference codes (e.g., K14707, K12818, K7964, K9816, K7820) refer to official MyF5 Knowledge Base articles summarized in the repository’s F5 documentation reference tables.",
    0.45,
    6.48,
    12.43,
    0.46,
    9.0,
    True,
    NAVY,
    PP_ALIGN.CENTER,
    LIGHT,
    MID,
)
footer(s, 12)

prs.save(OUT)
print(OUT)
