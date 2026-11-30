"""
Generate an 8-slide high-impact PowerPoint presentation (.pptx) for AutoQuant.
Theme: Institutional Luxury Dark & Gold (#0B1020, #F5C451).
Dimensions: 16:9 Widescreen (13.333" x 7.5").
"""
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

# ── PALETTE ─────────────────────────────────────────────────────────────
BG_COLOR = RGBColor(11, 16, 32)        # #0B1020 Deep Institutional Navy
CARD_BG = RGBColor(19, 25, 44)         # #13192C Elevated Card
CARD_BORDER = RGBColor(40, 52, 80)     # #283450 Border
GOLD = RGBColor(245, 196, 81)          # #F5C451 Gold Accent
EMERALD = RGBColor(16, 185, 129)       # #10B981 Bullish Green
ROSE = RGBColor(244, 63, 94)           # #F43F5E Risk Red
CYAN = RGBColor(56, 189, 248)          # #38BDF8 Tech Cyan
TEXT_WHITE = RGBColor(248, 250, 252)   # #F8FAFC Heading / Main Text
TEXT_MUTED = RGBColor(148, 163, 184)   # #94A3B8 Secondary Text
TEXT_DIM = RGBColor(100, 116, 139)     # #64748B Subtext


def set_slide_background(slide, prs):
    """Fill slide with dark background."""
    bg_shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height
    )
    bg_shape.fill.solid()
    bg_shape.fill.fore_color.rgb = BG_COLOR
    bg_shape.line.fill.background()
    return bg_shape


def add_card(slide, left, top, width, height, bg=CARD_BG, border=CARD_BORDER):
    """Add a styled dark card container."""
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = bg
    if border:
        shape.line.color.rgb = border
        shape.line.width = Pt(1)
    else:
        shape.line.fill.background()
    return shape


def add_header(slide, title, category="AUTOQUANT INSTITUTIONAL PLATFORM", slide_num=None):
    """Standardize slide header."""
    # Top Category Badge
    tx_cat = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(10), Inches(0.35))
    tf_c = tx_cat.text_frame
    tf_c.word_wrap = True
    p_c = tf_c.paragraphs[0]
    p_c.text = f"◈ {category.upper()}"
    p_c.font.size = Pt(11)
    p_c.font.bold = True
    p_c.font.color.rgb = GOLD
    p_c.font.name = "Arial"

    # Main Slide Title
    tx_title = slide.shapes.add_textbox(Inches(0.8), Inches(0.72), Inches(11), Inches(0.6))
    tf_t = tx_title.text_frame
    tf_t.word_wrap = True
    p_t = tf_t.paragraphs[0]
    p_t.text = title
    p_t.font.size = Pt(22)
    p_t.font.bold = True
    p_t.font.color.rgb = TEXT_WHITE
    p_t.font.name = "Arial"

    # Slide Number
    if slide_num:
        tx_num = slide.shapes.add_textbox(Inches(12.0), Inches(0.45), Inches(0.8), Inches(0.4))
        tf_n = tx_num.text_frame
        p_n = tf_n.paragraphs[0]
        p_n.alignment = PP_ALIGN.RIGHT
        p_n.text = f"{slide_num:02d} / 08"
        p_n.font.size = Pt(11)
        p_n.font.color.rgb = TEXT_DIM
        p_n.font.name = "Arial"


def build_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # ═══════════════════════════════════════════════════════════════════════
    # SLIDE 1: TITLE SLIDE
    # ═══════════════════════════════════════════════════════════════════════
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_background(s1, prs)

    # Decorative background card
    add_card(s1, Inches(0.8), Inches(0.8), Inches(11.733), Inches(5.9), bg=CARD_BG, border=GOLD)

    # Title content
    tb1 = s1.shapes.add_textbox(Inches(1.3), Inches(1.3), Inches(10.7), Inches(3.2))
    tf1 = tb1.text_frame
    tf1.word_wrap = True

    p0 = tf1.paragraphs[0]
    p0.text = "◈ INSTITUTIONAL FINTECH PLATFORM"
    p0.font.size = Pt(13)
    p0.font.bold = True
    p0.font.color.rgb = GOLD
    p0.font.name = "Arial"

    p1 = tf1.add_paragraph()
    p1.text = "AutoQuant: Autonomous Multi-Agent Investment Committee & Compliance Engine"
    p1.font.size = Pt(32)
    p1.font.bold = True
    p1.font.color.rgb = TEXT_WHITE
    p1.font.name = "Arial"
    p1.space_before = Pt(12)

    p2 = tf1.add_paragraph()
    p2.text = "Full-Stack Django & React Architecture with Deterministic Algorithmic Risk Enforcement"
    p2.font.size = Pt(16)
    p2.font.color.rgb = CYAN
    p2.font.name = "Arial"
    p2.space_before = Pt(10)

    p3 = tf1.add_paragraph()
    p3.text = 'Core Philosophy: "LLMs advise, but Jev decides what is allowed."'
    p3.font.size = Pt(14)
    p3.font.italic = True
    p3.font.color.rgb = TEXT_MUTED
    p3.font.name = "Arial"
    p3.space_before = Pt(8)

    # Tech stack pill badges
    badges = [
        ("Django 6.0", GOLD),
        ("React 18 + Vite", CYAN),
        ("Azure OpenAI", EMERALD),
        ("yfinance Live NSE", GOLD),
        ("Tavily Intelligence", CYAN),
        ("SQLite Relational", TEXT_MUTED),
    ]
    badge_start_x = Inches(1.3)
    for title, col in badges:
        card = add_card(s1, badge_start_x, Inches(4.8), Inches(1.65), Inches(0.42), bg=RGBColor(26, 34, 56), border=col)
        tb_b = s1.shapes.add_textbox(badge_start_x, Inches(4.8), Inches(1.65), Inches(0.42))
        tf_b = tb_b.text_frame
        p_b = tf_b.paragraphs[0]
        p_b.alignment = PP_ALIGN.CENTER
        p_b.text = title
        p_b.font.size = Pt(10)
        p_b.font.bold = True
        p_b.font.color.rgb = col
        p_b.font.name = "Arial"
        badge_start_x += Inches(1.8)

    # Presenter footer
    tb_foot = s1.shapes.add_textbox(Inches(1.3), Inches(5.6), Inches(10.7), Inches(0.5))
    tf_f = tb_foot.text_frame
    p_f = tf_f.paragraphs[0]
    p_f.text = "System Viva & Technical Demonstration  |  Full-Stack Web Development Course Project"
    p_f.font.size = Pt(11)
    p_f.font.color.rgb = TEXT_DIM
    p_f.font.name = "Arial"

    # ═══════════════════════════════════════════════════════════════════════
    # SLIDE 2: THE PROBLEM & ARCHITECTURAL PHILOSOPHY
    # ═══════════════════════════════════════════════════════════════════════
    s2 = prs.slides.add_slide(blank_layout)
    set_slide_background(s2, prs)
    add_header(s2, "The Financial AI Dilemma & Bifurcated Philosophy", "Problem Statement & Design Mandate", 2)

    # Left Column: The Problem Card
    add_card(s2, Inches(0.8), Inches(1.6), Inches(5.6), Inches(5.2), border=ROSE)
    tb_p = s2.shapes.add_textbox(Inches(1.1), Inches(1.9), Inches(5.0), Inches(4.6))
    tf_p = tb_p.text_frame
    tf_p.word_wrap = True

    p = tf_p.paragraphs[0]
    p.text = "⚠️ The Generative AI Risk in Capital Markets"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = ROSE

    points_p = [
        ("Hallucination Vulnerability:", "LLMs generate convincing financial falsehoods, fake ticker quotes, and invented earnings figures."),
        ("Zero Regulatory Compliance:", "Neural models lack mathematical determinism; they cannot guarantee compliance with SEC Rule 15c3-5 or SEBI risk limits."),
        ("Prompt Injection & Jailbreaks:", "Malicious user inputs can bias or hijack qualitative decision loops, prompting reckless capital allocations."),
        ("Execution Unreliability:", "Trusting an LLM directly with live trading accounts leads to catastrophic drawdown and capital destruction."),
    ]
    for h, b in points_p:
        p_i = tf_p.add_paragraph()
        p_i.text = f"• {h} {b}"
        p_i.font.size = Pt(12)
        p_i.font.color.rgb = TEXT_MUTED
        p_i.space_before = Pt(12)

    # Right Column: The AutoQuant Solution Card
    add_card(s2, Inches(6.8), Inches(1.6), Inches(5.7), Inches(5.2), border=EMERALD)
    tb_s = s2.shapes.add_textbox(Inches(7.1), Inches(1.9), Inches(5.1), Inches(4.6))
    tf_s = tb_s.text_frame
    tf_s.word_wrap = True

    p = tf_s.paragraphs[0]
    p.text = "🛡️ AutoQuant's Dual-Brain Architecture"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = EMERALD

    points_s = [
        ("Separation of Powers:", "Qualitative thesis generation is strictly quarantined from quantitative execution logic."),
        ("Adversarial LLM Deliberation:", "Value Agent (Bullish) and Risk Agent (Bearish) debate fundamentals and catalysts to stress-test ideas."),
        ("Jev Pure-Python Firewall:", "Pre-trade mathematical rule engine with ZERO LLM calls. Enforces 5 institutional risk checks server-side."),
        ("Institutional Auditability:", "Every trade decision, whether executed or passed, is stamped with an immutable Jev compliance report in SQLite."),
    ]
    for h, b in points_s:
        p_i = tf_s.add_paragraph()
        p_i.text = f"• {h} {b}"
        p_i.font.size = Pt(12)
        p_i.font.color.rgb = TEXT_MUTED
        p_i.space_before = Pt(12)

    # ═══════════════════════════════════════════════════════════════════════
    # SLIDE 3: SYSTEM ARCHITECTURE & DATA PIPELINE
    # ═══════════════════════════════════════════════════════════════════════
    s3 = prs.slides.add_slide(blank_layout)
    set_slide_background(s3, prs)
    add_header(s3, "End-to-End System Architecture & Real-Time Pipeline", "Full-Stack System Design", 3)

    # 4 Architecture Horizontal Cards
    layers = [
        ("Layer 1: Modern SPA Frontend", "React 18 + Vite + Tailwind CSS + Lucide",
         ["• Real-time SSE event consumption for turn-by-turn debate streaming.",
          "• Dynamic Tug-of-War conviction meter updating with ±20 deltas.",
          "• Interactive quantity slider triggering instant reactive Jev evaluation.",
          "• Responsive dais with collapsible side drawers and keyboard focus mode."]),

        ("Layer 2: Django 6.0 Backend", "MVT & REST APIs (Unit I, II, IV)",
         ["• URL Dispatcher with regex NSE ticker matching (re_path).",
          "• Custom EmailOrUsernameModelBackend for case-insensitive authentication.",
          "• Server-Sent Events (StreamingHttpResponse) for zero-latency token delivery.",
          "• Django Forms with CSRF verification and control-character sanitization."]),

        ("Layer 3: Live Data & AI Services", "Live Market & Intelligence Feeds",
         ["• yfinance API: Live closing prices & 30-day sparklines for 45+ NSE/BSE equities.",
          "• Azure OpenAI (gpt-4o-mini): Structured JSON debate reasoning and research chat.",
          "• Tavily Search API: Deep web retrieval for latest corporate filings & NSE news.",
          "• Offline Fallback Fixtures: 100% operational offline with deterministic seed data."]),

        ("Layer 4: Relational SQLite Storage", "ACID Compliance & ORM (Unit II, V)",
         ["• StockSignal: Symbol, live price, market cap, ML score, sparklines.",
          "• Portfolio & Holding: Liquid cash balances and open equity positions.",
          "• Trade: Immutable execution records with full JSON Jev compliance audit.",
          "• Debate & DebateTurn: Normalized transcripts cached for instant switching."]),
    ]

    card_x = Inches(0.8)
    card_w = Inches(2.78)
    for title, sub, bullets in layers:
        add_card(s3, card_x, Inches(1.6), card_w, Inches(5.2))
        tb = s3.shapes.add_textbox(card_x + Inches(0.15), Inches(1.75), card_w - Inches(0.3), Inches(4.9))
        tf = tb.text_frame
        tf.word_wrap = True

        p_t = tf.paragraphs[0]
        p_t.text = title
        p_t.font.size = Pt(13)
        p_t.font.bold = True
        p_t.font.color.rgb = GOLD

        p_s = tf.add_paragraph()
        p_s.text = sub
        p_s.font.size = Pt(10)
        p_s.font.color.rgb = CYAN
        p_s.space_before = Pt(3)

        for b in bullets:
            p_b = tf.add_paragraph()
            p_b.text = b
            p_b.font.size = Pt(10)
            p_b.font.color.rgb = TEXT_MUTED
            p_b.space_before = Pt(8)

        card_x += card_w + Inches(0.2)

    # ═══════════════════════════════════════════════════════════════════════
    # SLIDE 4: QUANTITATIVE ML PREDICTION ENGINE
    # ═══════════════════════════════════════════════════════════════════════
    s4 = prs.slides.add_slide(blank_layout)
    set_slide_background(s4, prs)
    add_header(s4, "Multi-Factor Quantitative Momentum & ML Engine", "Algorithmic Pricing & Feature Engineering", 4)

    # Left Box: The Mathematical Model (core/quant.py)
    add_card(s4, Inches(0.8), Inches(1.6), Inches(6.8), Inches(5.2))
    tb_m = s4.shapes.add_textbox(Inches(1.1), Inches(1.8), Inches(6.2), Inches(4.7))
    tf_m = tb_m.text_frame
    tf_m.word_wrap = True

    p = tf_m.paragraphs[0]
    p.text = "Mathematical Factor Formulation (core/quant.py)"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = GOLD

    factors = [
        ("1. Trend Alignment (EMA-5 vs EMA-15) — 30 Pts Max",
         "Evaluates fast vs slow exponential moving average alignment. Golden crossover awards +30 points; death cross flags bearish pressure (+10 pts)."),
        ("2. Relative Strength Index (RSI-14) — 25 Pts Max",
         "14-period smoothed gain/loss oscillator. Healthy accumulation (35-68) awards +20 pts; oversold mean-reversion (<35) awards +25 pts; overbought (>70) penalizes to +10 pts."),
        ("3. Volatility & Bollinger Bandwidth (%B) — 25 Pts Max",
         "20-period moving average with ±2σ envelope. Measures breakout velocity: expansion between 0.40-0.85 awards +20 pts; upper band breakout awards +25 pts."),
        ("4. Momentum Rate of Change (ROC-30) — 25 Pts Max",
         "30-day percentage velocity: ((P_last - P_0) / P_0) * 100. Positive momentum (>10%) awards +25 pts; drawdowns penalize down to +5 pts."),
    ]
    for f_title, f_desc in factors:
        p_ft = tf_m.add_paragraph()
        p_ft.text = f_title
        p_ft.font.size = Pt(11)
        p_ft.font.bold = True
        p_ft.font.color.rgb = CYAN
        p_ft.space_before = Pt(8)

        p_fd = tf_m.add_paragraph()
        p_fd.text = f_desc
        p_fd.font.size = Pt(10)
        p_fd.font.color.rgb = TEXT_MUTED

    # Right Box: Score Composition & Tiers
    add_card(s4, Inches(7.9), Inches(1.6), Inches(4.6), Inches(5.2))
    tb_r = s4.shapes.add_textbox(Inches(8.15), Inches(1.8), Inches(4.1), Inches(4.7))
    tf_r = tb_r.text_frame
    tf_r.word_wrap = True

    p_rt = tf_r.paragraphs[0]
    p_rt.text = "Score Aggregation & Signal Tiers"
    p_rt.font.size = Pt(15)
    p_rt.font.bold = True
    p_rt.font.color.rgb = GOLD

    p_rf = tf_r.add_paragraph()
    p_rf.text = "Score = min(96, max(30, EMA + RSI + BB + ROC))"
    p_rf.font.size = Pt(11)
    p_rf.font.bold = True
    p_rf.font.color.rgb = TEXT_WHITE
    p_rf.space_before = Pt(8)

    tiers = [
        ("🟢 Strong Buy / Momentum (≥70%)", "Tata Motors (89%), Zomato (86%), IOL Chemicals (84%). Bullish trend alignment with healthy accumulation.", EMERALD),
        ("🟡 Neutral / Hold (50% - 69%)", "ITC (69%), HDFC Bank (67%), Infosys (62%). Moderate valuation or mixed moving average trends.", GOLD),
        ("🔴 High Risk / Avoid (<50%)", "Tata Steel (48%), Penny Stock (34%), Low Confidence (38%). Active drawdown or low market capitalization.", ROSE),
    ]
    for t_name, t_desc, col in tiers:
        p_t = tf_r.add_paragraph()
        p_t.text = t_name
        p_t.font.size = Pt(11)
        p_t.font.bold = True
        p_t.font.color.rgb = col
        p_t.space_before = Pt(10)

        p_d = tf_r.add_paragraph()
        p_d.text = t_desc
        p_d.font.size = Pt(10)
        p_d.font.color.rgb = TEXT_MUTED

    # ═══════════════════════════════════════════════════════════════════════
    # SLIDE 5: MULTI-AGENT ADVERSARIAL DELIBERATION
    # ═══════════════════════════════════════════════════════════════════════
    s5 = prs.slides.add_slide(blank_layout)
    set_slide_background(s5, prs)
    add_header(s5, "The AI Boardroom: Multi-Agent Adversarial Deliberation", "Generative AI Reasoning & Real-Time SSE", 5)

    # 3 Column Cards: Value Agent, Tug of War, Risk Agent
    col_w = Inches(3.64)
    # Card 1: Value Agent
    add_card(s5, Inches(0.8), Inches(1.6), col_w, Inches(5.2), border=EMERALD)
    tb_v = s5.shapes.add_textbox(Inches(1.0), Inches(1.8), col_w - Inches(0.4), Inches(4.7))
    tf_v = tb_v.text_frame
    tf_v.word_wrap = True

    p = tf_v.paragraphs[0]
    p.text = "📈 Value Agent (The Bull)"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = EMERALD

    v_points = [
        "Primary Mandate:", "Uncovers fundamental growth moats, DCF intrinsic value, and earnings re-rating catalysts.",
        "Personality Tuning:", "Driven by user skill profile (Warren Buffett deep value vs Crypto momentum).",
        "Evidence Generation:", "Extracts balance sheet metrics, free cash flow expansion, and competitive tailwinds.",
        "Conviction Delta:", "Pushes Tug-of-War bar rightward (+5 to +20 points per turn).",
    ]
    for i in range(0, len(v_points), 2):
        p_h = tf_v.add_paragraph()
        p_h.text = f"• {v_points[i]}"
        p_h.font.size = Pt(11)
        p_h.font.bold = True
        p_h.font.color.rgb = TEXT_WHITE
        p_h.space_before = Pt(8)
        p_b = tf_v.add_paragraph()
        p_b.text = v_points[i+1]
        p_b.font.size = Pt(10)
        p_b.font.color.rgb = TEXT_MUTED

    # Card 2: Interactive Tug-of-War & Caching
    add_card(s5, Inches(4.84), Inches(1.6), col_w, Inches(5.2), border=GOLD)
    tb_m = s5.shapes.add_textbox(Inches(5.04), Inches(1.8), col_w - Inches(0.4), Inches(4.7))
    tf_m = tb_m.text_frame
    tf_m.word_wrap = True

    p = tf_m.paragraphs[0]
    p.text = "⚖️ Dynamic Conviction Meter"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = GOLD

    m_points = [
        "Real-Time Stream:", "Server-Sent Events (/api/debate/<id>/stream/) push tokens and conviction scores live.",
        "Zero-Skeleton UI:", "Table headers and agent dais mount instantly without buffering skeletons.",
        "Two-Tier Caching:", "Client in-memory useRef cache + relational SQLite Debate model. Switching stocks is instantaneous (0ms).",
        "Replay Capability:", "Users can force fresh generation via 'Replay Debate' (?regenerate=true).",
    ]
    for i in range(0, len(m_points), 2):
        p_h = tf_m.add_paragraph()
        p_h.text = f"• {m_points[i]}"
        p_h.font.size = Pt(11)
        p_h.font.bold = True
        p_h.font.color.rgb = TEXT_WHITE
        p_h.space_before = Pt(8)
        p_b = tf_m.add_paragraph()
        p_b.text = m_points[i+1]
        p_b.font.size = Pt(10)
        p_b.font.color.rgb = TEXT_MUTED

    # Card 3: Risk Agent
    add_card(s5, Inches(8.88), Inches(1.6), col_w, Inches(5.2), border=ROSE)
    tb_r = s5.shapes.add_textbox(Inches(9.08), Inches(1.8), col_w - Inches(0.4), Inches(4.7))
    tf_r = tb_r.text_frame
    tf_r.word_wrap = True

    p = tf_r.paragraphs[0]
    p.text = "📉 Risk Agent (The Bear)"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = ROSE

    r_points = [
        "Primary Mandate:", "Attacks valuation multiples, governance, regulatory headwinds, and liquidity traps.",
        "Stress Testing:", "Questions bull assumptions on margins, sector headwinds, and geopolitical sensitivities.",
        "Evidence Generation:", "Highlights debt ratios, multiple stretch, and sector-wide earnings deceleration.",
        "Conviction Delta:", "Pushes Tug-of-War bar leftward (-5 to -20 points per turn).",
    ]
    for i in range(0, len(r_points), 2):
        p_h = tf_r.add_paragraph()
        p_h.text = f"• {r_points[i]}"
        p_h.font.size = Pt(11)
        p_h.font.bold = True
        p_h.font.color.rgb = TEXT_WHITE
        p_h.space_before = Pt(8)
        p_b = tf_r.add_paragraph()
        p_b.text = r_points[i+1]
        p_b.font.size = Pt(10)
        p_b.font.color.rgb = TEXT_MUTED

    # ═══════════════════════════════════════════════════════════════════════
    # SLIDE 6: JEV DETERMINISTIC COMPLIANCE GUARDIAN
    # ═══════════════════════════════════════════════════════════════════════
    s6 = prs.slides.add_slide(blank_layout)
    set_slide_background(s6, prs)
    add_header(s6, "Jev: The Deterministic Pure-Python Compliance Firewall", "Algorithmic Risk Enforcement (core/jev.py)", 6)

    # 5 Rules Cards
    add_card(s6, Inches(0.8), Inches(1.6), Inches(7.0), Inches(5.2))
    tb_j = s6.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(6.5), Inches(4.7))
    tf_j = tb_j.text_frame
    tf_j.word_wrap = True

    p = tf_j.paragraphs[0]
    p.text = "The 5 Immutable Pre-Trade Guardrails"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = GOLD

    jev_rules = [
        ("1. Max Position Size Limit:", "Trade Value / Total Portfolio Equity ≤ max_position_pct (default: 5.0%). Prevents overconcentration into a single stock.", CYAN),
        ("2. Institutional Market Cap Gate:", "Asset Market Cap ≥ min_market_cap_usd (default: $50M). Instantly rejects penny stocks and illiquid micro-caps.", CYAN),
        ("3. Daily Trade Execution Velocity:", "Executed trades today < max_trades_per_day (default: 5). Enforces disciplined allocation and curbs churn.", CYAN),
        ("4. Liquid Cash Solvency Gate:", "Available Cash Balance ≥ Total Trade Cost. Strictly blocks naked orders and virtual margin debt.", CYAN),
        ("5. Quantitative ML Momentum Threshold:", "ML Confidence Score ≥ min_ml_confidence (default: 60%). Rejects technical breakdowns and weak setups.", CYAN),
    ]
    for r_title, r_desc, col in jev_rules:
        p_rt = tf_j.add_paragraph()
        p_rt.text = r_title
        p_rt.font.size = Pt(11)
        p_rt.font.bold = True
        p_rt.font.color.rgb = col
        p_rt.space_before = Pt(6)

        p_rd = tf_j.add_paragraph()
        p_rd.text = r_desc
        p_rd.font.size = Pt(10)
        p_rd.font.color.rgb = TEXT_MUTED

    # Right Box: Viva Live Failure Demonstrations
    add_card(s6, Inches(8.1), Inches(1.6), Inches(4.4), Inches(5.2), border=ROSE)
    tb_f = s6.shapes.add_textbox(Inches(8.35), Inches(1.8), Inches(3.9), Inches(4.7))
    tf_f = tb_f.text_frame
    tf_f.word_wrap = True

    p_ft = tf_f.paragraphs[0]
    p_ft.text = "Live Viva Failure Demonstrations"
    p_ft.font.size = Pt(15)
    p_ft.font.bold = True
    p_ft.font.color.rgb = ROSE

    cases = [
        ("Case A: ML Breakdown Block", "Click LOWCONF.NS (38%) or TATASTEEL.NS (48%). Jev displays red lock: ML confidence below 60% minimum."),
        ("Case B: Penny Stock Rejection", "Click PENNY.NS ($20M cap). Jev displays red lock: Market cap below $50M minimum limit."),
        ("Case C: Dynamic Slider Position Block", "On an approved stock (RELIANCE.NS), drag slider to 100 shares. Jev blocks for exceeding 5% position cap! Slide down to 1 share and it turns green."),
    ]
    for c_title, c_desc in cases:
        p_ct = tf_f.add_paragraph()
        p_ct.text = f"• {c_title}"
        p_ct.font.size = Pt(11)
        p_ct.font.bold = True
        p_ct.font.color.rgb = TEXT_WHITE
        p_ct.space_before = Pt(10)

        p_cd = tf_f.add_paragraph()
        p_cd.text = c_desc
        p_cd.font.size = Pt(10)
        p_cd.font.color.rgb = TEXT_MUTED

    # ═══════════════════════════════════════════════════════════════════════
    # SLIDE 7: DJANGO SYLLABUS & BACKEND RIGOR
    # ═══════════════════════════════════════════════════════════════════════
    s7 = prs.slides.add_slide(blank_layout)
    set_slide_background(s7, prs)
    add_header(s7, "Django Academic Syllabus & Engineering Rigor", "Mapping Curriculum to Production Implementation", 7)

    # 5 Syllabus Units Boxes (Grid layout)
    grid_data = [
        ("Unit I & II: Architecture & Routing",
         ["• MVC/MVT Separation: Clean separation of models, templates, and views.",
          "• URL Dispatcher: Named routes and regex ticker capture (re_path).",
          "• Custom 404/500 Handlers: Custom branded error templates.",
          "• ORM Relationships: ForeignKey, OneToOneField, and JSONField."]),

        ("Unit III: Templates & Debugging",
         ["• Template Inheritance: Base layouts with reusable block architecture.",
          "• Custom Context Processors: Auto-injecting active portfolio and user status.",
          "• Institutional Debugging: Standard Python logging.getLogger('core') in Jev.",
          "• Error Forensics: Stack-trace isolation during live market quote failures."]),

        ("Unit IV: Forms, Validation & CSRF",
         ["• ModelForm & UserCreationForm: Automatic validation & HTML5 widgets.",
          "• Cryptographic CSRF Defense: {% csrf_token %} + X-CSRFToken header.",
          "• File Upload Handling: enctype='multipart/form-data' for skill files.",
          "• Security Sanitization: Regex stripping ASCII control characters in uploads."]),

        ("Unit V: Authentication & RBAC",
         ["• Custom Auth Backend: EmailOrUsernameModelBackend for case-insensitive login.",
          "• PBKDF2 Password Hashing: 1.5M SHA-256 rounds with unique random salts.",
          "• Custom Permission: can_view_audit_log guarding institutional /audit/.",
          "• Role-Based Groups: Analyst group assignment for compliance officers."]),
    ]

    coords = [
        (Inches(0.8), Inches(1.6)),
        (Inches(6.8), Inches(1.6)),
        (Inches(0.8), Inches(4.3)),
        (Inches(6.8), Inches(4.3)),
    ]
    box_w = Inches(5.7)
    box_h = Inches(2.5)

    for i, (u_title, u_bullets) in enumerate(grid_data):
        bx, by = coords[i]
        add_card(s7, bx, by, box_w, box_h)
        tb = s7.shapes.add_textbox(bx + Inches(0.15), by + Inches(0.15), box_w - Inches(0.3), box_h - Inches(0.3))
        tf = tb.text_frame
        tf.word_wrap = True

        p_t = tf.paragraphs[0]
        p_t.text = u_title
        p_t.font.size = Pt(13)
        p_t.font.bold = True
        p_t.font.color.rgb = GOLD

        for b in u_bullets:
            p_b = tf.add_paragraph()
            p_b.text = b
            p_b.font.size = Pt(9.5)
            p_b.font.color.rgb = TEXT_MUTED
            p_b.space_before = Pt(3)

    # ═══════════════════════════════════════════════════════════════════════
    # SLIDE 8: PORTFOLIO HUB, LIVE NSE & FUTURE ROADMAP
    # ═══════════════════════════════════════════════════════════════════════
    s8 = prs.slides.add_slide(blank_layout)
    set_slide_background(s8, prs)
    add_header(s8, "Institutional Portfolio, Live Quotes & Future Roadmap", "Execution, Live Market Tracking & Vision", 8)

    # Left Box: Portfolio & Live Market Data
    add_card(s8, Inches(0.8), Inches(1.6), Inches(5.6), Inches(5.2))
    tb_pl = s8.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(5.1), Inches(4.7))
    tf_pl = tb_pl.text_frame
    tf_pl.word_wrap = True

    p = tf_pl.paragraphs[0]
    p.text = "💼 Live Institutional Portfolio Hub"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = GOLD

    pl_points = [
        ("Real-Time Position Tracking:", "Calculates weighted average buy price, market value, and unrealized PnL (+₹ / -₹ and %)."),
        ("Zero Artificial Price Drift:", "Eliminated fake simulated prices. Quotes reflect authentic market closing quotes from NSE/BSE."),
        ("One-Click '↻ Refresh LTP':", "Directly queries yfinance API. Tested live with SWIGGY.NS (₹190.50), M&M.NS (₹3,338.00), ZOMATO.NS (₹268.40)."),
        ("Position Exit Engine:", "Users can liquidate open holdings with server-side cash crediting and trade history logging."),
    ]
    for h, b in pl_points:
        p_i = tf_pl.add_paragraph()
        p_i.text = f"• {h} {b}"
        p_i.font.size = Pt(11)
        p_i.font.color.rgb = TEXT_MUTED
        p_i.space_before = Pt(8)

    # Right Box: Future Roadmap
    add_card(s8, Inches(6.8), Inches(1.6), Inches(5.7), Inches(5.2), border=CYAN)
    tb_pr = s8.shapes.add_textbox(Inches(7.0), Inches(1.8), Inches(5.2), Inches(4.7))
    tf_pr = tb_pr.text_frame
    tf_pr.word_wrap = True

    p = tf_pr.paragraphs[0]
    p.text = "🚀 Future Production Roadmap"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = CYAN

    future_points = [
        ("Live Broker Order Gateway:", "Integrate Zerodha Kite Connect / Angel One SmartAPI for real-money execution with SEBI compliant 2FA."),
        ("Vector RAG for Annual Reports:", "Embed annual 10-K / BSE quarterly reports into ChromaDB / pgvector for automated balance-sheet citations."),
        ("Automated Trailing Stop-Loss:", "Background Celery workers monitoring live intraday WebSocket ticks to trigger automated risk exits."),
        ("Multi-Strategy Ensemble:", "Expand beyond Value vs Risk to include Macro Quant, Sentiment, and Forensic Accounting agents."),
    ]
    for h, b in future_points:
        p_i = tf_pr.add_paragraph()
        p_i.text = f"• {h} {b}"
        p_i.font.size = Pt(11)
        p_i.font.color.rgb = TEXT_MUTED
        p_i.space_before = Pt(8)

    # ── SAVE PRESENTATION ──────────────────────────────────────────────────
    out_path = os.path.abspath("AutoQuant_Presentation.pptx")
    prs.save(out_path)
    print(f"Presentation successfully saved to: {out_path}")
    return out_path


if __name__ == "__main__":
    build_presentation()
