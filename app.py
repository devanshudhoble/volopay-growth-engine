"""
Volopay AI Growth Intelligence — Streamlit Application
Target: Indian D2C brands going omnichannel (₹30-500 Cr+ revenue)
Built for Volopay Growth Intern Assignment
"""

import streamlit as st
import pandas as pd
import json
import csv
import io
from datetime import datetime, date
from company_data import COMPANIES, OUTREACH_TEMPLATES, OBJECTION_RESPONSES, DASHBOARD_METRICS

# ─── Page config ───
st.set_page_config(
    page_title="Volopay AI Growth Intelligence",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─── Custom CSS ───
st.markdown("""
<style>
    .main-header {
        font-size: 2rem;
        font-weight: 700;
        color: #1a1a2e;
        margin-bottom: 0.2rem;
    }
    .sub-header {
        font-size: 1rem;
        color: #666;
        margin-bottom: 1.5rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.2rem;
        border-radius: 12px;
        color: white;
        text-align: center;
    }
    .metric-value {
        font-size: 2rem;
        font-weight: 700;
    }
    .metric-label {
        font-size: 0.85rem;
        opacity: 0.9;
    }
    .priority-high {
        background-color: #ff4b4b;
        color: white;
        padding: 2px 8px;
        border-radius: 4px;
        font-size: 0.8rem;
        font-weight: 600;
    }
    .priority-medium {
        background-color: #ffa726;
        color: white;
        padding: 2px 8px;
        border-radius: 4px;
        font-size: 0.8rem;
        font-weight: 600;
    }
    .verified-badge {
        background-color: #4caf50;
        color: white;
        padding: 2px 8px;
        border-radius: 4px;
        font-size: 0.8rem;
    }
    .pain-point {
        background-color: #fff3e0;
        padding: 8px 12px;
        border-left: 3px solid #ff9800;
        margin-bottom: 6px;
        border-radius: 0 6px 6px 0;
        font-size: 0.9rem;
    }
    .source-link {
        font-size: 0.8rem;
        color: #1976d2;
    }
    .trigger-box {
        background-color: #e8f5e9;
        padding: 12px;
        border-left: 4px solid #4caf50;
        border-radius: 0 8px 8px 0;
        margin: 8px 0;
    }
    .fit-box {
        background-color: #e3f2fd;
        padding: 12px;
        border-left: 4px solid #2196f3;
        border-radius: 0 8px 8px 0;
        margin: 8px 0;
    }
    .outreach-box {
        background-color: #f5f5f5;
        padding: 16px;
        border-radius: 8px;
        border: 1px solid #e0e0e0;
        margin: 8px 0;
        white-space: pre-wrap;
        font-family: 'Segoe UI', sans-serif;
        font-size: 0.9rem;
        line-height: 1.6;
    }
</style>
""", unsafe_allow_html=True)

# ─── Session state init ───
if "prospect_status" not in st.session_state:
    st.session_state.prospect_status = {c["company"]: c["status"] for c in COMPANIES}
if "prospect_notes" not in st.session_state:
    st.session_state.prospect_notes = {c["company"]: "" for c in COMPANIES}
if "last_contact" not in st.session_state:
    st.session_state.last_contact = {c["company"]: None for c in COMPANIES}
if "outreach_drafts" not in st.session_state:
    st.session_state.outreach_drafts = {}


def get_company_df():
    """Convert company data to a DataFrame for the research table."""
    rows = []
    for c in COMPANIES:
        rows.append({
            "Company": c["company"],
            "Category": c["category"],
            "HQ": c["hq"],
            "Revenue (₹ Cr)": c["revenue_cr"],
            "Revenue Period": c["revenue_year"],
            "Trigger Type": c["trigger_type"],
            "Decision Maker": c["decision_maker"],
            "Priority": c["priority"],
            "Verified": "✅" if c["verified"] else "❌",
            "Status": st.session_state.prospect_status.get(c["company"], "Not contacted")
        })
    return pd.DataFrame(rows)


# ─── Sidebar ───
st.sidebar.markdown("## 🚀 Volopay AI Growth Intelligence")
st.sidebar.markdown("**Target Market:** Indian D2C brands going omnichannel")
st.sidebar.markdown("**Revenue Band:** ₹30 – 500+ Cr")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigate",
    ["📊 Dashboard", "🔍 Company Research", "🏢 Company Details",
     "🏆 Top 5 Prospects", "✉️ Outreach Generator", "📋 Prospect Management", "📥 Export Data"],
    index=0
)

st.sidebar.markdown("---")
st.sidebar.markdown("**Research Stats**")
st.sidebar.markdown(f"- Companies researched: **{len(COMPANIES)}**")
st.sidebar.markdown(f"- High priority: **{DASHBOARD_METRICS['high_priority']}**")
st.sidebar.markdown(f"- Verified: **{DASHBOARD_METRICS['verified_prospects']}**")
st.sidebar.markdown("---")
st.sidebar.caption("Built for Volopay Growth Intern Assignment · Dec 2026")


# ════════════════════════════════════════
# PAGE 1: DASHBOARD
# ════════════════════════════════════════
if page == "📊 Dashboard":
    st.markdown('<p class="main-header">📊 Growth Engine Dashboard</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Indian D2C brands going omnichannel — real-time pipeline overview</p>', unsafe_allow_html=True)

    # Top metrics
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.metric("Total Companies", DASHBOARD_METRICS["total_companies"])
    with col2:
        st.metric("Verified Prospects", DASHBOARD_METRICS["verified_prospects"])
    with col3:
        trigger_count = len(DASHBOARD_METRICS["trigger_types"])
        st.metric("Trigger Types", trigger_count)
    with col4:
        drafts = len(st.session_state.outreach_drafts)
        st.metric("Outreach Drafts", drafts)
    with col5:
        st.metric("Avg Revenue (₹ Cr)", DASHBOARD_METRICS["avg_revenue_cr"])

    st.markdown("---")

    # Status breakdown
    col_left, col_right = st.columns(2)

    with col_left:
        st.subheader("Prospect Status Breakdown")
        statuses = list(st.session_state.prospect_status.values())
        status_counts = {}
        for s in statuses:
            status_counts[s] = status_counts.get(s, 0) + 1

        status_df = pd.DataFrame({
            "Status": list(status_counts.keys()),
            "Count": list(status_counts.values())
        })
        st.bar_chart(status_df.set_index("Status"))

    with col_right:
        st.subheader("Priority Distribution")
        priorities = {"High": DASHBOARD_METRICS["high_priority"], "Medium": DASHBOARD_METRICS["medium_priority"]}
        priority_df = pd.DataFrame({
            "Priority": list(priorities.keys()),
            "Count": list(priorities.values())
        })
        st.bar_chart(priority_df.set_index("Priority"))

    st.markdown("---")

    # Category and trigger breakdown
    col_a, col_b = st.columns(2)
    with col_a:
        st.subheader("Companies by Category")
        cats = {}
        for c in COMPANIES:
            cat = c["category"].split("/")[0].strip()
            cats[cat] = cats.get(cat, 0) + 1
        for cat, count in sorted(cats.items(), key=lambda x: -x[1]):
            st.markdown(f"- **{cat}**: {count} companies")

    with col_b:
        st.subheader("Revenue Distribution")
        rev_bands = {"₹100-500 Cr": 0, "₹500-1000 Cr": 0, "₹1000+ Cr": 0}
        for c in COMPANIES:
            r = c["revenue_cr"]
            if r < 500:
                rev_bands["₹100-500 Cr"] += 1
            elif r < 1000:
                rev_bands["₹500-1000 Cr"] += 1
            else:
                rev_bands["₹1000+ Cr"] += 1
        for band, count in rev_bands.items():
            st.markdown(f"- **{band}**: {count} companies")

    st.markdown("---")
    st.subheader("Trigger Types Identified")
    for t in sorted(DASHBOARD_METRICS["trigger_types"]):
        matching = [c["company"] for c in COMPANIES if c["trigger_type"] == t]
        st.markdown(f"**{t}** → {', '.join(matching)}")


# ════════════════════════════════════════
# PAGE 2: COMPANY RESEARCH TABLE
# ════════════════════════════════════════
elif page == "🔍 Company Research":
    st.markdown('<p class="main-header">🔍 Company Research Table</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Sortable, filterable view of all researched D2C companies</p>', unsafe_allow_html=True)

    # Filters
    col_f1, col_f2, col_f3, col_f4 = st.columns(4)
    with col_f1:
        cat_filter = st.multiselect(
            "Filter by Category",
            options=sorted(set(c["category"] for c in COMPANIES)),
            default=[]
        )
    with col_f2:
        priority_filter = st.multiselect(
            "Filter by Priority",
            options=["High", "Medium"],
            default=[]
        )
    with col_f3:
        trigger_filter = st.multiselect(
            "Filter by Trigger Type",
            options=sorted(set(c["trigger_type"] for c in COMPANIES)),
            default=[]
        )
    with col_f4:
        verified_filter = st.multiselect(
            "Verification Status",
            options=["✅ Verified", "❌ Unverified"],
            default=[]
        )

    df = get_company_df()

    if cat_filter:
        df = df[df["Category"].isin(cat_filter)]
    if priority_filter:
        df = df[df["Priority"].isin(priority_filter)]
    if trigger_filter:
        df = df[df["Trigger Type"].isin(trigger_filter)]
    if verified_filter:
        verified_vals = [v.split(" ")[0] for v in verified_filter]
        df = df[df["Verified"].isin(verified_vals)]

    st.markdown(f"**Showing {len(df)} of {len(COMPANIES)} companies**")

    st.dataframe(
        df,
        use_container_width=True,
        height=450,
        column_config={
            "Revenue (₹ Cr)": st.column_config.NumberColumn(format="₹%d Cr"),
            "Priority": st.column_config.TextColumn(width="small"),
            "Verified": st.column_config.TextColumn(width="small"),
        }
    )


# ════════════════════════════════════════
# PAGE 3: COMPANY DETAILS
# ════════════════════════════════════════
elif page == "🏢 Company Details":
    st.markdown('<p class="main-header">🏢 Company Details</p>', unsafe_allow_html=True)

    company_names = [c["company"] for c in COMPANIES]
    selected = st.selectbox("Select a company", company_names)
    company = next(c for c in COMPANIES if c["company"] == selected)

    st.markdown("---")

    # Company overview
    col1, col2 = st.columns([2, 1])
    with col1:
        st.subheader(f"{company['company']}")
        st.markdown(f"**Category:** {company['category']}")
        st.markdown(f"**HQ:** {company['hq']} · **Founded:** {company['founded']}")
        st.markdown(f"**Revenue:** ₹{company['revenue_cr']} Cr ({company['revenue_year']})")
        st.markdown(f"**Employees:** {company['employees']}")
        st.markdown(f"**Funding:** {company['funding_total']} · Last: {company['last_round']}")

    with col2:
        priority_color = "🔴" if company["priority"] == "High" else "🟡"
        st.markdown(f"### {priority_color} {company['priority']} Priority")
        st.markdown(f"**Verified:** {'✅ Yes' if company['verified'] else '❌ No'}")
        st.markdown(f"**Status:** {st.session_state.prospect_status.get(company['company'], 'Not contacted')}")

    st.markdown("---")

    # Trigger details
    st.subheader("🎯 Trigger Details")
    st.markdown(f'<div class="trigger-box"><strong>Trigger Type:</strong> {company["trigger_type"]}<br><br>{company["trigger"]}</div>', unsafe_allow_html=True)

    # Decision maker
    st.subheader("👤 Decision Maker")
    st.markdown(f"**Primary Contact:** {company['decision_maker']}")
    st.markdown(f"**CEO/Founder:** {company['ceo_founder']}")
    st.markdown(f"**CFO/Finance:** {company['cfo_finance']}")
    if company["decision_maker_linkedin"] != "Not verified":
        st.markdown(f"**LinkedIn:** {company['decision_maker_linkedin']}")

    # Volopay fit
    st.subheader("💎 Volopay Fit Score")
    # Calculate a simple fit score based on factors
    score_factors = 0
    if company["priority"] == "High":
        score_factors += 3
    else:
        score_factors += 2
    if company["revenue_cr"] > 500:
        score_factors += 2
    else:
        score_factors += 1
    if "IPO" in company["trigger_type"]:
        score_factors += 2
    if "Offline" in company["trigger_type"] or "Expansion" in company["trigger_type"]:
        score_factors += 1
    if company["cfo_finance"] != "Not verified":
        score_factors += 1
    fit_score = min(score_factors, 10)

    st.progress(fit_score / 10)
    st.markdown(f"**Score: {fit_score}/10**")
    st.markdown(f'<div class="fit-box">{company["volopay_fit"]}</div>', unsafe_allow_html=True)

    # Pain points
    st.subheader("🔥 Pain Points Identified")
    for pp in company["pain_points"]:
        st.markdown(f'<div class="pain-point">→ {pp}</div>', unsafe_allow_html=True)

    # Source URLs
    st.subheader("🔗 Sources")
    for url in company["source_urls"]:
        st.markdown(f'<span class="source-link">📎 {url}</span>', unsafe_allow_html=True)


# ════════════════════════════════════════
# PAGE 4: TOP 5 PROSPECTS (RANKED)
# ════════════════════════════════════════
elif page == "🏆 Top 5 Prospects":
    st.markdown('<p class="main-header">🏆 Top 5 Prospects — Ranked</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Ranked by trigger strength, Volopay relevance, evidence quality, decision-maker accessibility, and urgency</p>', unsafe_allow_html=True)

    # Top 5 rankings with reasoning
    top5 = [
        {
            "rank": 1,
            "company": "GIVA",
            "trigger": "Rs 975 Cr mega-round from Multiples PE (Nov 2026)",
            "why_top": "Strongest financial trigger — fresh capital means immediate vendor expansion. Scaling from 400 to 1,000+ stores creates massive payment complexity. VP Finance (Parag Garg) is publicly identifiable. Urgency: capital deployed = vendors onboarded = finance stack tested NOW.",
            "trigger_score": "10/10",
            "relevance_score": "9/10",
            "evidence_score": "9/10",
            "dm_access": "8/10 (VP Finance verified)",
            "urgency": "10/10 (funds being deployed)"
        },
        {
            "rank": 2,
            "company": "Atomberg",
            "trigger": "Rs 450 Cr IPO approved by SEBI (Aug 2026)",
            "why_top": "IPO approval = compliance deadline. Rs 1,277 Cr revenue, 60K retail outlets. Every expense and vendor payment needs audit trails. IPO-bound companies MUST fix finance ops before listing. No verified CFO creates a founder-direct path.",
            "trigger_score": "10/10",
            "relevance_score": "9/10",
            "evidence_score": "9/10 (SEBI public filing)",
            "dm_access": "6/10 (CFO not verified, founder path)",
            "urgency": "10/10 (IPO timeline pressure)"
        },
        {
            "rank": 3,
            "company": "Wakefit",
            "trigger": "Rs 1,289 Cr IPO filed, DRHP submitted (Dec 2025)",
            "why_top": "IPO already filed — compliance urgency is highest. CFO Parul Gupta (ex-Myntra) is publicly verified and LinkedIn-accessible. Post-IPO retail expansion (COCO stores) means ongoing Volopay value. Strong evidence from SEBI and BSE filings.",
            "trigger_score": "9/10",
            "relevance_score": "9/10",
            "evidence_score": "10/10 (SEBI/BSE filings)",
            "dm_access": "9/10 (CFO verified, ex-Myntra)",
            "urgency": "9/10 (IPO already in process)"
        },
        {
            "rank": 4,
            "company": "Snitch",
            "trigger": "Rs 900 Cr FY26, 100+ stores, Snitch Quick in 4 cities",
            "why_top": "Triple trigger — revenue explosion, offline stores, and quick-commerce entry simultaneously. This is the exact omnichannel expansion pattern where finance breaks. Founder-led (Siddharth Dungarwal) with potential IPO by 2028 creates future compliance urgency.",
            "trigger_score": "8/10",
            "relevance_score": "10/10 (perfect ICP match)",
            "evidence_score": "8/10 (Inc42, company PR)",
            "dm_access": "7/10 (founder-led, no CFO verified)",
            "urgency": "8/10 (rapid scaling)"
        },
        {
            "rank": 5,
            "company": "SUGAR Cosmetics",
            "trigger": "200+ own stores, 45K+ outlets, targeting 100K+ stores",
            "why_top": "Sheer scale of offline expansion creates the most vendor payment volume of any company on the list. CFO Amit Aggarwal (ex-Marico) is verified and comes from an FMCG background — understands the problem. 500+ city operations = expense management nightmare.",
            "trigger_score": "8/10",
            "relevance_score": "9/10",
            "evidence_score": "8/10 (multiple press sources)",
            "dm_access": "9/10 (CFO verified, ex-Marico)",
            "urgency": "7/10 (ongoing expansion, not time-bound)"
        },
    ]

    for item in top5:
        company_data = next((c for c in COMPANIES if c["company"] == item["company"]), None)
        with st.expander(f"**#{item['rank']} — {item['company']}**  |  Trigger: {item['trigger']}", expanded=(item['rank'] <= 2)):
            col1, col2 = st.columns([2, 1])
            with col1:
                st.markdown(f"**Why This Company Deserves Priority:**")
                st.markdown(item["why_top"])
                if company_data:
                    st.markdown(f"**Decision Maker:** {company_data['decision_maker']}")
                    st.markdown(f"**Volopay Fit:** {company_data['volopay_fit']}")
            with col2:
                st.markdown("**Scoring Breakdown:**")
                st.markdown(f"- Trigger strength: {item['trigger_score']}")
                st.markdown(f"- Volopay relevance: {item['relevance_score']}")
                st.markdown(f"- Evidence quality: {item['evidence_score']}")
                st.markdown(f"- DM accessibility: {item['dm_access']}")
                st.markdown(f"- Urgency: {item['urgency']}")

    st.markdown("---")
    st.info("**Ranking methodology:** Companies scored on 5 dimensions — trigger strength & recency, Volopay product relevance, evidence quality (source verifiability), decision-maker accessibility, and time urgency. Rankings are NOT based on brand size or funding amount alone.")


# ════════════════════════════════════════
# PAGE 5: OUTREACH GENERATOR
# ════════════════════════════════════════
elif page == "✉️ Outreach Generator":
    st.markdown('<p class="main-header">✉️ Outreach Generator</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Generate personalized outreach messages using trigger data + pain points</p>', unsafe_allow_html=True)

    company_names = [c["company"] for c in COMPANIES]
    selected = st.selectbox("Select company for outreach", company_names)
    company = next(c for c in COMPANIES if c["company"] == selected)

    first_name = company["decision_maker"].split(",")[0].split()[-1] if "," in company["decision_maker"] else company["decision_maker"].split()[0]
    # For multi-word names, get the actual first name
    dm_parts = company["decision_maker"].split(",")[0].strip()
    first_name = dm_parts.split()[0]

    channel_count = "3-4" if "quick commerce" in company["trigger"].lower() else "2-3"

    # Personalized hooks by company
    hooks = {
        "SUGAR Cosmetics": f"I noticed SUGAR is scaling to 100,000+ retail outlets across India — that's a 2x jump from your current 45,000+ touchpoints. At that velocity, vendor payments and expense management across 500+ cities must be getting complex.",
        "Foxtale": f"Congrats on the $30M Series C from KOSÉ — a strong signal for your omnichannel push. With 150% revenue growth and a profitability target, I imagine the finance stack needs to scale as fast as the top line.",
        "Snitch": f"₹900 Cr revenue, 100+ stores, Snitch Quick in 4 cities — that's a lot of financial touchpoints for a brand that was online-only recently. With a potential IPO by 2028, the audit trail needs to start now.",
        "Wakefit": f"Congratulations on the IPO — a major milestone. With Parul joining as CFO and the COCO retail expansion ahead, I imagine setting up institutional-grade finance controls is a top priority right now.",
        "Country Delight": f"With Temasek backing at $820M and IPO preparations underway, Country Delight's finance infrastructure needs to match institutional standards — especially with daily vendor payments across 15+ cities.",
        "GIVA": f"The ₹975 Cr round from Multiples PE is massive — the largest in new-age jewellery. Scaling from 400 to 1,000+ stores means your vendor payment volume is about to triple.",
        "WishCare": f"10x growth in 2 years to ₹300 Cr+ ARR is incredible — and now international expansion to UAE, USA, and SE Asia. Multi-currency operations add a whole new layer of financial complexity.",
        "Atomberg": f"With the board approving a ₹450 Cr IPO and revenue crossing ₹1,277 Cr, Atomberg is at the exact moment where finance operations need to be audit-ready. Scaling to 60K retail outlets adds urgency.",
        "Farmley": f"Fresh $40M from L Catterton with 71% revenue growth — and distribution across 22,000+ offline stores plus quick commerce. That's a lot of vendor payments and channel-level expense tracking.",
        "Plum Goodness": f"Crossing ₹500 Cr with profit nearly doubling to ₹49 Cr — Plum's profitability story is impressive. Doubling offline from 50K to 1 lakh outlets is the kind of expansion that breaks manual finance processes.",
        "Noise": f"Expanding from 20K to 40K+ retail stores domestically while entering UK, EU, and UAE — that's a multi-currency, multi-geography finance challenge that most bootstrapped-to-institutional transitions face.",
    }

    personalized_hook = hooks.get(company["company"], f"I've been following {company['company']}'s growth — {company['trigger_type'].lower()} at this scale typically creates significant finance operations complexity.")

    trigger_short = company["trigger_type"].lower()

    st.markdown("---")

    # Generate messages
    outreach_type = st.selectbox(
        "Select outreach type",
        ["📧 Email — First Touch", "🔗 LinkedIn Connection Request",
         "🔗 LinkedIn Follow-Up", "📧 Follow-Up Day 2", "📧 Follow-Up Day 4",
         "📧 Follow-Up Day 5 (Breakup)", "🛡️ Objection Handler"]
    )

    if st.button("Generate Outreach", type="primary"):
        st.markdown("---")

        if "Email — First Touch" in outreach_type:
            msg = OUTREACH_TEMPLATES["email_first_touch"].format(
                company=company["company"],
                trigger_type=company["trigger_type"],
                first_name=first_name,
                personalized_hook=personalized_hook,
                channel_count=channel_count
            )
            st.subheader(f"📧 Email — First Touch for {company['company']}")
            st.markdown(f'<div class="outreach-box">{msg}</div>', unsafe_allow_html=True)

        elif "LinkedIn Connection" in outreach_type:
            msg = OUTREACH_TEMPLATES["linkedin_connection"].format(
                company=company["company"],
                first_name=first_name,
                trigger_short=trigger_short
            )
            st.subheader(f"🔗 LinkedIn Connection Request for {company['company']}")
            st.markdown(f'<div class="outreach-box">{msg}</div>', unsafe_allow_html=True)

        elif "LinkedIn Follow-Up" in outreach_type:
            msg = OUTREACH_TEMPLATES["linkedin_followup"].format(
                company=company["company"],
                first_name=first_name,
                trigger_short=trigger_short
            )
            st.subheader(f"🔗 LinkedIn Follow-Up for {company['company']}")
            st.markdown(f'<div class="outreach-box">{msg}</div>', unsafe_allow_html=True)

        elif "Day 2" in outreach_type:
            specific_insights = {
                "SUGAR Cosmetics": "D2C brands managing 45,000+ retail outlets typically process 500+ vendor invoices weekly. At 100,000 stores, that number doubles — but the finance team usually doesn't.",
                "Foxtale": "Post-Series C brands typically add 15-20 new vendors in the first quarter of deployment. Without automated approvals, each one becomes a bottleneck.",
                "Snitch": "Brands entering quick commerce report a 3x increase in reconciliation complexity within the first quarter — and you're doing it across 4 cities simultaneously.",
                "Wakefit": "Newly listed D2C companies typically discover 40% of their pre-IPO expense processes don't meet public-company audit standards. The first 90 days post-listing are when this gets fixed.",
                "Country Delight": "Daily-delivery brands processing direct farmer payments across 15+ cities often find that payment delays of even 2 days create supply chain cascading issues.",
                "GIVA": "Jewellery brands scaling stores report that precious material procurement payments need same-day processing — but most finance teams are still on weekly cycles.",
                "WishCare": "Brands entering international markets typically discover that multi-currency vendor payments cost 2-3% more than necessary without automated FX management.",
                "Atomberg": "Pre-IPO brands that set up automated expense management 6+ months before filing save an average of 3 weeks in the DRHP documentation process.",
                "Farmley": "FMCG brands with 22,000+ retail touchpoints typically manage 200+ distributor relationships — each with its own payment terms, deductions, and reconciliation rules.",
                "Plum Goodness": "Profitable D2C brands scaling offline often discover that channel-level P&L tracking breaks when vendor payments aren't tagged by channel at the source.",
                "Noise": "Bootstrapped brands transitioning to institutional capital often find their finance infrastructure was built for ₹100 Cr operations, not ₹1,000 Cr+.",
            }
            insight = specific_insights.get(company["company"], f"Brands at {company['company']}'s scale typically process 200+ vendor payments monthly. Without automation, each one is a manual touchpoint.")
            msg = OUTREACH_TEMPLATES["followup_day2"].format(
                company=company["company"],
                trigger_type=company["trigger_type"],
                first_name=first_name,
                specific_insight=insight
            )
            st.subheader(f"📧 Follow-Up Day 2 for {company['company']}")
            st.markdown(f'<div class="outreach-box">{msg}</div>', unsafe_allow_html=True)

        elif "Day 4" in outreach_type:
            msg = OUTREACH_TEMPLATES["followup_day4"].format(
                company=company["company"],
                first_name=first_name,
                trigger_short=trigger_short
            )
            st.subheader(f"📧 Follow-Up Day 4 for {company['company']}")
            st.markdown(f'<div class="outreach-box">{msg}</div>', unsafe_allow_html=True)

        elif "Day 5" in outreach_type:
            msg = OUTREACH_TEMPLATES["followup_day5_breakup"].format(
                company=company["company"],
                first_name=first_name,
                trigger_short=trigger_short
            )
            st.subheader(f"📧 Follow-Up Day 5 (Breakup) for {company['company']}")
            st.markdown(f'<div class="outreach-box">{msg}</div>', unsafe_allow_html=True)

        elif "Objection" in outreach_type:
            obj = OBJECTION_RESPONSES["bank_cards_tally"]
            st.subheader("🛡️ Objection Handler")
            st.markdown(f"**Objection:** *\"{obj['objection']}\"*")
            st.markdown("---")
            st.markdown(obj["response"])

        # Store draft
        st.session_state.outreach_drafts[f"{company['company']}_{outreach_type}"] = True


# ════════════════════════════════════════
# PAGE 5: PROSPECT MANAGEMENT
# ════════════════════════════════════════
elif page == "📋 Prospect Management":
    st.markdown('<p class="main-header">📋 Prospect Management</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Track outreach status, notes, and last contact for each prospect</p>', unsafe_allow_html=True)

    status_options = ["Not contacted", "Contacted", "Replied", "Meeting scheduled", "Not interested"]

    for company in COMPANIES:
        name = company["company"]
        with st.expander(f"{'🔴' if company['priority'] == 'High' else '🟡'} {name} — {st.session_state.prospect_status.get(name, 'Not contacted')}"):
            col1, col2, col3 = st.columns([1, 1, 1])
            with col1:
                new_status = st.selectbox(
                    "Status",
                    status_options,
                    index=status_options.index(st.session_state.prospect_status.get(name, "Not contacted")),
                    key=f"status_{name}"
                )
                st.session_state.prospect_status[name] = new_status

            with col2:
                contact_date = st.date_input(
                    "Last Contact Date",
                    value=st.session_state.last_contact.get(name),
                    key=f"date_{name}"
                )
                st.session_state.last_contact[name] = contact_date

            with col3:
                st.markdown(f"**Decision Maker:** {company['decision_maker']}")
                st.markdown(f"**Trigger:** {company['trigger_type']}")

            notes = st.text_area(
                "Notes",
                value=st.session_state.prospect_notes.get(name, ""),
                key=f"notes_{name}",
                height=80
            )
            st.session_state.prospect_notes[name] = notes

    st.markdown("---")
    st.info("💡 All changes are saved in your session. Use the Export page to download the current state.")


# ════════════════════════════════════════
# PAGE 6: EXPORT DATA
# ════════════════════════════════════════
elif page == "📥 Export Data":
    st.markdown('<p class="main-header">📥 Export Data</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Download research data, outreach messages, and prospect status as CSV</p>', unsafe_allow_html=True)

    export_type = st.selectbox(
        "What would you like to export?",
        ["Company Research Data", "Prospect Status & Notes", "Full Export (All Data)"]
    )

    if st.button("Generate Export", type="primary"):
        if export_type == "Company Research Data":
            rows = []
            for c in COMPANIES:
                rows.append({
                    "Company": c["company"],
                    "Category": c["category"],
                    "HQ": c["hq"],
                    "Founded": c["founded"],
                    "Revenue (Cr)": c["revenue_cr"],
                    "Revenue Period": c["revenue_year"],
                    "Employees": c["employees"],
                    "Funding Total": c["funding_total"],
                    "Last Round": c["last_round"],
                    "Trigger Type": c["trigger_type"],
                    "Trigger Details": c["trigger"],
                    "CEO/Founder": c["ceo_founder"],
                    "CFO/Finance": c["cfo_finance"],
                    "Decision Maker": c["decision_maker"],
                    "Pain Points": " | ".join(c["pain_points"]),
                    "Volopay Fit": c["volopay_fit"],
                    "Sources": " | ".join(c["source_urls"]),
                    "Priority": c["priority"],
                    "Verified": c["verified"]
                })
            df = pd.DataFrame(rows)
            csv_data = df.to_csv(index=False)
            st.download_button(
                "⬇️ Download Company Research CSV",
                csv_data,
                "volopay_company_research.csv",
                "text/csv"
            )
            st.dataframe(df, use_container_width=True)

        elif export_type == "Prospect Status & Notes":
            rows = []
            for c in COMPANIES:
                name = c["company"]
                rows.append({
                    "Company": name,
                    "Status": st.session_state.prospect_status.get(name, "Not contacted"),
                    "Last Contact": str(st.session_state.last_contact.get(name, "")),
                    "Notes": st.session_state.prospect_notes.get(name, ""),
                    "Decision Maker": c["decision_maker"],
                    "Priority": c["priority"]
                })
            df = pd.DataFrame(rows)
            csv_data = df.to_csv(index=False)
            st.download_button(
                "⬇️ Download Prospect Status CSV",
                csv_data,
                "volopay_prospect_status.csv",
                "text/csv"
            )
            st.dataframe(df, use_container_width=True)

        else:  # Full Export
            rows = []
            for c in COMPANIES:
                name = c["company"]
                rows.append({
                    "Company": c["company"],
                    "Category": c["category"],
                    "HQ": c["hq"],
                    "Founded": c["founded"],
                    "Revenue (Cr)": c["revenue_cr"],
                    "Revenue Period": c["revenue_year"],
                    "Employees": c["employees"],
                    "Funding Total": c["funding_total"],
                    "Last Round": c["last_round"],
                    "Trigger Type": c["trigger_type"],
                    "Trigger Details": c["trigger"],
                    "CEO/Founder": c["ceo_founder"],
                    "CFO/Finance": c["cfo_finance"],
                    "Decision Maker": c["decision_maker"],
                    "Pain Points": " | ".join(c["pain_points"]),
                    "Volopay Fit": c["volopay_fit"],
                    "Sources": " | ".join(c["source_urls"]),
                    "Priority": c["priority"],
                    "Verified": c["verified"],
                    "Outreach Status": st.session_state.prospect_status.get(name, "Not contacted"),
                    "Last Contact": str(st.session_state.last_contact.get(name, "")),
                    "Notes": st.session_state.prospect_notes.get(name, "")
                })
            df = pd.DataFrame(rows)
            csv_data = df.to_csv(index=False)
            st.download_button(
                "⬇️ Download Full Export CSV",
                csv_data,
                "volopay_full_export.csv",
                "text/csv"
            )
            st.dataframe(df, use_container_width=True)
