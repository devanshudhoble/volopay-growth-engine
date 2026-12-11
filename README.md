# Volopay AI Growth Intelligence

> Account-based growth intelligence tool for targeting Indian D2C brands going omnichannel — built with Streamlit + Claude.

**Author:** Devanshu · **Assignment:** Volopay Growth Intern · **Date:** December 2026

🔗 **Live App:** [volopay-growth-engine.streamlit.app](https://volopay-growth-engine.streamlit.app) *(deploy after cloning)*

---

## What This Does

Indian D2C brands hitting ₹30–500+ Cr revenue are expanding from online-only to omnichannel (offline retail + quick commerce + marketplaces). When they do, their finance operations break — vendor payments explode from 20 to 200+, expense management across cities becomes manual chaos, and corporate card needs outpace what a bank account can handle.

**This tool identifies those companies at the exact moment they need Volopay**, ranks them by outreach readiness, and generates personalized first-touch messages.

### The Pipeline

```
Monitor triggers → Research companies → Score & rank → Generate outreach → Track prospects
```

---

## Features

| Page | What It Does |
|------|-------------|
| 📊 **Dashboard** | Pipeline overview — total companies, verified count, trigger breakdown, priority distribution |
| 🔍 **Company Research** | Filterable table of 11 verified D2C companies with revenue, triggers, decision makers. Filter by category, priority, trigger type, verification status |
| 📋 **Company Details** | Deep-dive per company — trigger with source URLs, decision maker info, Volopay fit analysis, pain points |
| 🏆 **Top 5 Prospects** | Ranked prospects scored on trigger strength, Volopay relevance, evidence quality, DM accessibility, urgency |
| ✉️ **Outreach Generator** | Personalized emails, LinkedIn messages, 5-day follow-up sequences, objection handling |
| 📝 **Prospect Management** | Status tracking (Not contacted → Meeting scheduled), notes, last contact dates |
| 📥 **Export** | Download research data, prospect status, or full dataset as CSV |

---

## Quickstart

```bash
# Clone
git clone https://github.com/devanshudhoble/volopay-growth-engine.git
cd volopay-growth-engine

# Install
pip install -r requirements.txt

# Run
streamlit run app.py
```

Opens at `http://localhost:8501`

### Requirements

- Python 3.8+
- streamlit 1.41.0
- pandas 2.2.3

---

## Project Structure

```
├── app.py              # Streamlit app — 7 pages, ~800 lines
├── company_data.py     # Research data for 11 companies + outreach templates
├── requirements.txt    # Python dependencies
└── README.md           # This file
```

---

## Companies Researched (11)

| # | Company | Category | Revenue | Key Trigger | Priority |
|---|---------|----------|---------|-------------|----------|
| 1 | GIVA | Jewellery | ₹500 Cr (est.) | ₹975 Cr round from Multiples PE, Nov 2026 → 1,000 stores | 🔴 High |
| 2 | Atomberg | Home Appliances | ₹1,277 Cr | ₹450 Cr IPO approved by SEBI, Aug 2026 | 🔴 High |
| 3 | Wakefit | Home/Sleep | ₹1,448 Cr (ann.) | IPO Dec 2025 + offline retail expansion | 🔴 High |
| 4 | Snitch | Fashion | ₹900 Cr | 80% YoY growth + 100 stores + "Snitch Quick" | 🔴 High |
| 5 | SUGAR Cosmetics | BPC | ₹500 Cr (est.) | 200+ EBOs → 100K retail outlet target | 🟡 Medium |
| 6 | Foxtale | BPC/Skincare | ₹200 Cr (est.) | $30M Series C from KOSÉ, Jan 2025 | 🟡 Medium |
| 7 | Country Delight | Food/Dairy | ₹1,800 Cr (est.) | Series E (Temasek, $820M val) + IPO prep | 🟡 Medium |
| 8 | WishCare | BPC | ₹300 Cr ARR | 10x growth in 2 years | 🟡 Medium |
| 9 | Farmley | Food/Snacks | ₹419 Cr | $40M Series C (L Catterton) + 22K stores | 🟡 Medium |
| 10 | Plum Goodness | BPC | ₹515 Cr | Profit ₹49 Cr + scaling to 1 lakh outlets | 🟡 Medium |
| 11 | Noise | Wearables | ₹1,065 Cr | 20K retail + UK/EU/UAE expansion + Bose investor | 🟡 Medium |

**Excluded (corporate subsidiaries):** Dot & Key (Nykaa), Bewakoof (ABFRL), Minimalist (HUL) — see [Where Claude Got It Wrong](#where-claude-got-it-wrong-and-how-i-fixed-it).

---

## Data Integrity

- ✅ All 11 companies are **real, independently operated** Indian D2C brands
- ✅ Every trigger is a **specific event with a date** and source URL
- ✅ Decision maker names verified against LinkedIn + press coverage
- ✅ Unverifiable information marked **"Not verified"** (never invented)
- ✅ Source URLs from Inc42, YourStory, Entrackr, SEBI filings, Moneycontrol
- ✅ 3 corporate subsidiaries identified and excluded

---

## Claude Prompts Used

### Phase 1 — Market Research
```
Research Indian D2C brands in ₹30-500 Cr revenue range expanding from online-only
to omnichannel (offline retail + quick commerce). Find: company name, category, HQ,
revenue, funding, trigger event, CEO/founder, CFO, source URLs. Exclude subsidiaries.
```

### Phase 2 — Trigger Validation
```
For each D2C company: verify the specific business trigger (funding round, store
expansion, IPO filing, quick commerce entry). Find the CFO or VP Finance name.
Cross-reference across Inc42, YourStory, Entrackr, Entrepreneur.com.
```

### Phase 3 — Pain Point Mapping
```
For a D2C brand expanding from 50 to 300 offline stores: what finance operations
break? Map vendor payment complexity, expense management gaps, corporate card needs,
and audit/compliance requirements to Volopay features.
```

### Phase 4 — Outreach Personalization
```
Generate personalized first-touch email for [company] targeting [decision maker].
Use specific trigger: [trigger]. Reference exact numbers (store count, revenue,
funding). Connect to Volopay: corporate cards, vendor payments, expense management.
```

### Phase 5 — Application Build
```
Build a Streamlit app with 7 pages: Dashboard, Research Table, Company Details,
Top 5 Prospects, Outreach Generator, Prospect Management, Export. Use the researched
company data. Include filtering, scoring, status tracking, and CSV export.
```

---

## How to Rerun This Research (Reproducibility Guide)

This section is designed so another Growth team member can repeat this research next month without needing Devanshu.

### Master Prompt

Copy-paste this into Claude to start a new research cycle:

```
I need to research 10-15 REAL Indian D2C brands that are going omnichannel
(expanding from online-only into offline retail, quick commerce, and/or
marketplaces) in the ₹30-500+ Cr revenue range. These companies are potential
customers for Volopay (corporate cards, expense management, vendor payments).

For each company, find:
1. Company name, category, HQ, revenue (with source), funding stage
2. A specific, recent business trigger (store expansion, funding round, IPO
   filing, quick commerce entry) — with the exact event, date, and source URL
3. The finance decision-maker (CFO, VP Finance, or Founder) — with name,
   title, and LinkedIn or other verification source
4. Why Volopay specifically makes sense right now (connect the trigger to
   finance pain points)
5. Outreach priority (High / Medium / Low) based on trigger strength +
   evidence quality

RULES:
- Never invent companies, executives, job titles, announcements, or URLs
- Use reliable public sources (Inc42, YourStory, Entrackr, SEBI filings,
  company press releases, LinkedIn)
- If a CFO/VP Finance cannot be verified, write "Not verified" and find
  the founder instead
- Include clickable source URLs for every major claim
- Exclude companies that are subsidiaries of larger corporations
```

### Sources to Monitor

| Source | What to look for | URL |
|--------|-----------------|-----|
| Inc42 | Funding rounds, IPO filings, revenue reports | inc42.com |
| YourStory | Startup news, expansion announcements | yourstory.com |
| Entrackr | Financial data, funding rounds | entrackr.com |
| Moneycontrol | IPO filings, SEBI approvals | moneycontrol.com |
| SEBI | IPO DRHPs, regulatory filings | sebi.gov.in |
| LinkedIn | CFO/VP Finance appointments, company updates | linkedin.com |

### Trigger Types That Signal Volopay Need

| Trigger | Why It Matters for Volopay |
|---------|---------------------------|
| Funding round (Series A+) | Cash to deploy = new vendors = need expense controls |
| Offline store milestone (50+) | Vendor complexity = need centralized payments |
| Quick commerce listing | New channel = new margin structure = finance chaos |
| IPO filing or SEBI approval | Audit-readiness = need automated compliance |
| New city expansion | Distributed teams = need corporate cards + controls |
| CFO appointment | Finance stack evaluation window = buying signal |

### Decision-Maker Verification Steps

1. Search LinkedIn for "[Company] CFO" or "[Company] VP Finance"
2. Cross-reference with press mentions (PeopleMatters, YourStory, Inc42)
3. If no finance leader found, identify the founder/CEO
4. **NEVER invent a name** — mark "Not verified" if unconfirmable

### Per-Company Verification Checklist

- [ ] Company is independently operated (not a subsidiary)
- [ ] Trigger event is specific with a date
- [ ] At least one source URL is clickable and live
- [ ] Decision-maker name matches at least 2 independent sources
- [ ] Revenue figure has a source (or is marked "estimated")
- [ ] "Why Now" connects the trigger to a Volopay product feature

### Updating the App

1. Add new companies to `company_data.py` following the existing dict structure
2. Fill ALL fields — especially `source_urls` and `verified`
3. Remove companies where the trigger is stale (>12 months, no new event)
4. Add personalized outreach hooks in `app.py` → `hooks` dict
5. Re-rank Top 5 using the 5 scoring dimensions (trigger, relevance, evidence, DM access, urgency)
6. Run `streamlit run app.py` to verify everything loads

---

## Where Claude Got It Wrong (And How I Fixed It)

Transparency matters. Here are the mistakes Claude made and how they were corrected:

### ❌ Mistake 1: Hallucinated Companies as Independent

**What Claude said:** Dot & Key, Bewakoof, and Minimalist were listed as independent D2C brands.

**What was actually true:**
- Dot & Key — Nykaa acquired 90% for ₹265 Cr (2024)
- Bewakoof — ABFRL/TMRW acquired 88% for ₹200 Cr (2022)
- Minimalist — HUL acquired 90.5% at ₹2,955 Cr valuation (2025)

**Fix:** Verified ownership via Inc42 and YourStory. Excluded all three. Replaced with WishCare, Farmley, and Plum Goodness.

### ❌ Mistake 2: Invented CFO Names

**What Claude said:** Plausible-sounding CFO names for companies where no public CFO exists.

**What was actually true:** The names were fabricated. No public source confirmed them.

**Fix:** Cross-referenced every name against LinkedIn + press. Unverifiable names marked "Not verified" with the founder listed as fallback.

### ❌ Mistake 3: Unsourced Statistics

**What Claude said:** "50+ brands are going omnichannel," "peer trust converts at 5x," "2-3 channels within 12 months of Series B."

**What was actually true:** No accessible source for any of these claims.

**Fix:** Removed all unsourced statistics. Replaced with specific, verifiable data (e.g., GIVA's ₹975 Cr round from Multiples PE, Nov 2026 — sourced to Inc42/Entrackr).

### ❌ Mistake 4: Generic Triggers Without Dates

**What Claude said:** Companies had "live triggers" without specifying exact events.

**What was actually true:** A trigger without a date and source is just a guess.

**Fix:** Found the specific event, date, and source URL for each trigger. E.g., "Atomberg IPO approved by SEBI, Aug 2026" (source: SEBI filings, Moneycontrol).

### Key Takeaway

Claude is excellent at structuring research, generating outreach copy, and building apps. But it **confidently presents unverified information as fact**. Every claim, name, and URL must be independently verified. The research is only as good as its sources.

---

*Built for Volopay Growth Intern Assignment · Devanshu · December 2026*
