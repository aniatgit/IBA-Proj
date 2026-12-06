"""
MBA IBA Project: 4 Stages of Business Analytics - Online Retail II
------------------------------------------------------------------
Streamlit port of the HTML dashboard, now with a Dark Mode toggle.

Install:  pip install streamlit plotly
Run:      streamlit run iba_dashboard.py
"""

import streamlit as st
import plotly.graph_objects as go

st.set_page_config(
    page_title="MBA IBA: 4 Stages of Business Analytics",
    page_icon="📊",
    layout="wide",
)

# =============================================================================
# VERIFIED DATASET (from online_retail_II.xlsx)
# =============================================================================
SLICES = {
    ("All", "All"): dict(gross=20972594.57, cancel=1527415.00, net=19445179.57, valid=40077, canc_orders=11685, customers=5878, aov=523.31, label="All Years (2009–2011) • All Markets (43 Countries)"),
    ("All", "UK"): dict(gross=17870977.78, cancel=1330464.88, net=16540512.90, valid=36535, canc_orders=10708, customers=5350, aov=489.15, label="All Years (2009–2011) • United Kingdom Only"),
    ("All", "Intl"): dict(gross=3101616.79, cancel=196950.12, net=2904666.67, valid=3542, canc_orders=977, customers=529, aov=875.67, label="All Years (2009–2011) • International (Ex-UK)"),
    ("2009-2010", "All"): dict(gross=10305892.02, cancel=630602.51, net=9675289.51, valid=20951, canc_orders=6713, customers=4312, aov=491.90, label="Year 2009–2010 • All Markets (43 Countries)"),
    ("2009-2010", "UK"): dict(gross=8845755.69, cancel=515173.28, net=8330582.41, valid=19290, canc_orders=6191, customers=3969, aov=458.57, label="Year 2009–2010 • United Kingdom Only"),
    ("2009-2010", "Intl"): dict(gross=1460136.33, cancel=115429.23, net=1344707.10, valid=1661, canc_orders=522, customers=344, aov=879.07, label="Year 2009–2010 • International (Ex-UK)"),
    ("2010-2011", "All"): dict(gross=10666702.54, cancel=896812.49, net=9769890.05, valid=19960, canc_orders=5172, customers=4338, aov=534.40, label="Year 2010–2011 • All Markets (43 Countries)"),
    ("2010-2011", "UK"): dict(gross=9025222.08, cancel=815291.60, net=8209930.48, valid=18019, canc_orders=4708, customers=3920, aov=500.87, label="Year 2010–2011 • United Kingdom Only"),
    ("2010-2011", "Intl"): dict(gross=1641480.46, cancel=81520.89, net=1559959.57, valid=1941, canc_orders=464, customers=418, aov=845.69, label="Year 2010–2011 • International (Ex-UK)"),
}

# (ym, sheet, ukGross, intlGross, ukCancel, intlCancel)
MONTHLY = [
    ("2009-12", "2009-2010", 750317.22, 75368.54, 22661.26, 3177.39),
    ("2010-01", "2009-2010", 511797.66, 140910.84, 20688.96, 7986.65),
    ("2010-02", "2009-2010", 454762.72, 98577.02, 11260.02, 9735.43),
    ("2010-03", "2009-2010", 721530.21, 112039.92, 44573.54, 23147.83),
    ("2010-04", "2009-2010", 584609.73, 96919.26, 33861.18, 3493.02),
    ("2010-05", "2009-2010", 560187.81, 99671.05, 39509.12, 5026.91),
    ("2010-06", "2009-2010", 652412.49, 99857.65, 70750.86, 1732.67),
    ("2010-07", "2009-2010", 559442.54, 91270.40, 25644.58, 5800.21),
    ("2010-08", "2009-2010", 596550.35, 100724.56, 35289.70, 5208.87),
    ("2010-09", "2009-2010", 773073.50, 151259.51, 46545.19, 24137.39),
    ("2010-10", "2009-2010", 1000408.88, 165075.03, 66916.16, 14473.53),
    ("2010-11", "2009-2010", 1275581.14, 194691.34, 36373.51, 11244.33),
    ("2010-12", "both", 1153350.42, 109248.37, 132625.56, 3527.76),
    ("2011-01", "2010-2011", 561289.98, 130074.58, 126981.68, 4382.62),
    ("2011-02", "2010-2011", 430027.95, 93603.94, 21780.04, 3789.20),
    ("2011-03", "2010-2011", 586230.28, 131409.08, 26522.89, 7849.39),
    ("2011-04", "2010-2011", 476517.76, 61290.86, 34263.72, 10337.78),
    ("2011-05", "2010-2011", 639314.36, 131221.66, 42854.50, 4348.01),
    ("2011-06", "2010-2011", 619510.67, 142229.23, 65032.32, 5584.46),
    ("2011-07", "2010-2011", 601994.84, 117226.35, 36515.00, 1406.08),
    ("2011-08", "2010-2011", 608047.48, 151090.90, 46792.86, 7540.89),
    ("2011-09", "2010-2011", 897076.47, 161513.70, 35058.32, 3844.23),
    ("2011-10", "2010-2011", 938975.01, 216004.29, 61536.82, 22737.81),
    ("2011-11", "2010-2011", 1325346.21, 184150.12, 42540.43, 5199.65),
    ("2011-12*", "2010-2011", 592622.09, 46188.59, 203886.66, 1238.01),
]

# country, gross, share, orders, customers, aov, cancel%
TOP_COUNTRIES = [
    ("United Kingdom", 17870977.78, 85.21, 36535, 5350, 489.15, 7.44),
    ("EIRE (Ireland)", 664431.78, 3.17, 626, 5, 1061.39, 7.36),
    ("Netherlands", 554232.34, 2.64, 228, 22, 2430.84, 1.03),
    ("Germany", 431262.46, 2.06, 789, 107, 546.59, 3.08),
    ("France", 356944.60, 1.70, 622, 95, 573.87, 8.06),
    ("Australia", 169968.11, 0.81, 95, 15, 1789.14, 1.67),
    ("Spain", 109178.53, 0.52, 154, 41, 708.95, 15.86),
    ("Switzerland", 101011.29, 0.48, 93, 22, 1086.14, 1.27),
    ("Sweden", 91903.72, 0.44, 105, 19, 875.27, 4.45),
    ("Denmark", 69862.19, 0.33, 43, 12, 1624.70, 5.90),
    ("Belgium", 65753.42, 0.31, 149, 29, 441.30, 3.31),
    ("Norway", 60109.62, 0.29, 45, 13, 1335.77, 34.71),
]

# code, desc, gross, units, orders
PRODUCTS_MERCH = [
    ("22423", "REGENCY CAKESTAND 3 TIER", 344563.25, 27577, 3918),
    ("85123A", "WHITE HANGING HEART T-LIGHT HOLDER", 262931.16, 96086, 5356),
    ("23843", "PAPER CRAFT , LITTLE BIRDIE (Whale)", 168469.60, 80995, 1),
    ("47566", "PARTY BUNTING", 149187.05, 28378, 2674),
    ("85099B", "JUMBO BAG RED RETROSPOT", 148823.92, 78860, 3245),
    ("84879", "ASSORTED COLOUR BIRD ORNAMENT", 132187.92, 81809, 2807),
    ("22086", "PAPER CHAIN KIT 50'S CHRISTMAS", 123141.54, 36581, 2018),
    ("79321", "CHILLI LIGHTS", 85489.91, 16840, 1135),
    ("23166", "MEDIUM CERAMIC TOP STORAGE JAR", 81700.92, 78033, 247),
    ("84347", "ROTATING SILVER ANGELS T-LIGHT HLDR", 74448.92, 32525, 756),
]
PRODUCTS_ALL = [
    ("22423", "REGENCY CAKESTAND 3 TIER", 344563.25, 27577, 3918),
    ("M", "Manual (ERP Override Entry)", 340716.28, 10050, 784),
    ("DOT", "DOTCOM POSTAGE (Shipping Fee)", 322657.48, 1436, 1415),
    ("85123A", "WHITE HANGING HEART T-LIGHT HOLDER", 262931.16, 96086, 5356),
    ("23843", "PAPER CRAFT , LITTLE BIRDIE", 168469.60, 80995, 1),
    ("47566", "PARTY BUNTING", 149187.05, 28378, 2674),
    ("85099B", "JUMBO BAG RED RETROSPOT", 148823.92, 78860, 3245),
    ("84879", "ASSORTED COLOUR BIRD ORNAMENT", 132187.92, 81809, 2807),
    ("POST", "POSTAGE (International Shipping)", 127597.42, 5461, 1851),
    ("22086", "PAPER CHAIN KIT 50'S CHRISTMAS", 123141.54, 36581, 2018),
]
FEE_CODES = {"M", "DOT", "POST"}

DOW_LABELS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
DOW_VALUES = [3644756.59, 4185862.91, 3601790.37, 4306392.17, 3376979.18, 9803.05, 1847010.29]
HOUR_LABELS = ["06:00", "07:00", "08:00", "09:00", "10:00", "11:00", "12:00", "13:00", "14:00", "15:00", "16:00", "17:00", "18:00", "19:00", "20:00"]
HOUR_VALUES = [4.25, 76232.57, 532450.68, 1802195.01, 2629271.80, 2584521.45, 2910225.35, 2602570.25, 2385595.47, 2478204.48, 1641125.32, 879212.12, 282138.99, 128991.01, 39855.80]

DIAG_BUCKETS = {
    "fees": dict(
        name="Bucket 1 • Accounting & Fees",
        title="Forensic Drilldown: Bucket 1 — Fee & Manual Accounting Adjustments (£798,741)",
        badge="989 Events • 52.29% of Total Loss",
        narrative='More than half of all "cancellations" in the dataset are not customer product returns at all! Staff used negative invoice lines with code M (Manual, £423.5K) and AMAZONFEE (£294.8K) to book marketplace fees, ad-hoc credits, and bank charges directly inside the sales ledger—plus 5 separate B (Adjust bad debt) rows totaling -£158,676.14.',
        rows=[
            ("M", "Manual (Ad-hoc ERP overrides & credits)", 423512.60, 5450, 496, "Uncontrolled manual invoice write-offs without dual sign-off"),
            ("AMAZONFEE", "AMAZON FEE (Marketplace commission booked as C-invoice)", 294772.71, 39, 33, "Channel platform fees misclassified as sales cancellations"),
            ("BANK CHARGES", "Bank Charges (Payment processing & wire fees)", 33997.91, 73, 58, "Treasury fees booked into customer invoice ledger"),
            ("POST", "POSTAGE (Shipping fee refunds & adjustments)", 15256.42, 303, 226, "Export freight disputes & damaged shipment postage credits"),
            ("D", "Discount (Retroactive volume rebates)", 13882.43, 3068, 146, "Post-invoice B2B rebate credits booked as negative lines"),
            ("CRUK / S", "CRUK Charity Commission (£7,933) & Samples (£6,203)", 14136.08, 117, 50, "Marketing samples & charity deductions mixed with returns"),
        ],
    ),
    "merch": dict(
        name="Bucket 2 • Fragile SKU Returns",
        title="Forensic Drilldown: Bucket 2 — Fragile Merchandise Returns & Transit Damage (£482,725)",
        badge="10,832 Events • 31.60% of Total Loss",
        narrative="Physical merchandise returns span 10,832 cancelled invoices and 21,767 line items. Inspecting the top cancelled SKUs reveals a clear physical vulnerability: multi-tier ceramic cakestands, glass tea-light holders, and delicate string lights suffer disproportionate breakage during parcel transit.",
        rows=[
            ("22423", "REGENCY CAKESTAND 3 TIER (Ceramic/Metal)", 16749.60, 1468, 341, "Highest recurring breakage SKU (341 separate return invoices)"),
            ("85123A", "WHITE HANGING HEART T-LIGHT HOLDER", 9389.65, 3638, 134, "Fragile hanging glass/metal finish damage in bulk cartons"),
            ("71477", "COLOUR GLASS. STAR T-LIGHT HOLDER", 6976.41, 2523, 60, "Glass star fractures from inadequate inner box dividers"),
            ("21108", "FAIRY CAKE FLANNEL ASSORTED COLOUR", 6614.37, 3159, 4, "Assortment mismatch & B2B batch rejections"),
            ("79323W", "WHITE CHERRY LIGHTS (Electrical String)", 6331.30, 1072, 119, "Bulb/wiring defect claims across 119 customer returns"),
            ("84078A", "SET/4 WHITE RETRO STORAGE CUBES", 5187.65, 147, 20, "Bulky corner dents during carrier handling"),
        ],
    ),
    "whales": dict(
        name="Bucket 3 • Whale Reversals",
        title="Forensic Drilldown: Bucket 3 — Single-Order Bulk Whale Reversals (£245,949)",
        badge="11 Events • 16.10% of Total Loss",
        narrative="Just two extreme outlier orders account for £245,949.24 (over half of all physical product cancellations!). Both orders were placed for 74,000–81,000 units in a single invoice without deposit verification, then 100% reversed on the very same day—creating massive financial and inventory distortion.",
        rows=[
            ("23843", "PAPER CRAFT , LITTLE BIRDIE (Dec 9, 2011 — Invoice C581484)", 168469.60, 80995, 1, "80,995 units ordered & cancelled 12 mins later by Customer 16446"),
            ("23166", "MEDIUM CERAMIC TOP STORAGE JAR (Jan 18, 2011 — Invoice C541433)", 77479.64, 74494, 10, "74,215 units ordered & cancelled same day by Customer 12346 (£77,183.60)"),
        ],
    ),
}

FC_MONTHS = ["Dec", "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov"]
Y1_SERIES = [825685.76, 652708.50, 553339.74, 833570.13, 681528.99, 659858.86, 752270.14, 650712.94, 697274.91, 924333.01, 1165483.91, 1470272.48]
Y2_SERIES = [823746.14, 691364.56, 523631.89, 717639.36, 537808.62, 770536.02, 761739.90, 719221.19, 759138.38, 1058590.17, 1154979.30, 1509496.33]
BASE_FORECAST = [831154.62, 677702.94, 543362.49, 783113.25, 615951.70, 723014.54, 765751.88, 693309.37, 737530.38, 1004775.20, 1176536.15, 1511752.05]
LEAK_RATIO = 0.075885

# segment, custs, rev, share, avgRev, avgFreq, avgRec, color
RFM = [
    ("Champions (VIP Wholesale)", 755, 10808478.88, 60.92, 14315.87, 23.8, 17.9, "#10b981"),
    ("Loyal Accounts", 1173, 3082776.36, 17.37, 2628.11, 7.1, 43.2, "#3b82f6"),
    ("Hibernating / Churned (>365d)", 2100, 1624435.65, 9.16, 773.54, 2.5, 395.9, "#94a3b8"),
    ("At-Risk High-Value (121-365d)", 652, 1513702.38, 8.53, 2321.63, 5.6, 219.0, "#f43f5e"),
    ("Promising / Recent Buyers", 702, 540891.92, 3.05, 770.50, 1.5, 40.3, "#14b8a6"),
    ("Needs Attention / Slipping", 496, 173143.98, 0.98, 349.08, 1.4, 235.6, "#f59e0b"),
]

FREQ_RATES = {
    "1 Order (One-Time Buyer — 61.73% base churn)": 61.73,
    "2 Orders (Early Repeat — 40.99% base churn)": 40.99,
    "3 to 5 Orders (Established B2B — 22.52% base churn)": 22.52,
    "6 to 10 Orders (Loyal Retailer — 9.72% base churn)": 9.72,
    "11+ Orders (VIP Wholesale Champion — 4.78% base churn)": 4.78,
}
REC_RATES = {
    "0 to 30 Days Active (14.79% base churn)": 14.79,
    "31 to 60 Days Inactive (32.43% base churn)": 32.43,
    "61 to 120 Days Inactive (39.95% base churn)": 39.95,
    "121 to 240 Days Inactive (56.95% base churn)": 56.95,
    "241+ Days Inactive (71.89% base churn)": 71.89,
}

LEVER_POOLS = dict(whale=122974.62, erp=399370.43, pack=241362.45, churn=756851.19)
LEVER_DEFAULTS = dict(whale=80, erp=75, pack=45, churn=31)
PRESETS = {
    "conservative": dict(whale=50, erp=45, pack=25, churn=15),
    "recommended": dict(whale=80, erp=75, pack=45, churn=31),
    "aggressive": dict(whale=95, erp=90, pack=65, churn=45),
}
BASE_GROSS_2012 = 10063954.56
BASE_LEAK_2012 = 763707.50
IMPL_COST = 85000

BANNERS = {
    "overview": dict(
        question="Core Question: How do all 4 stages connect to solve a £1.53M business problem?",
        title="The 4-Stage Business Analytics Maturity Escalator (IBA Project)",
        simple="Think of Business Analytics like a doctor's visit for a company: <b>Descriptive</b> checks the vital signs (what happened to sales?), <b>Diagnostic</b> runs lab tests to find the cause of the fever (why did we lose £1.53M in cancellations and 35.7% of customers?), <b>Predictive</b> forecasts how the patient will feel next year if untreated (what will 2012 sales &amp; churn look like?), and <b>Prescriptive</b> writes the exact medicine prescription to cure it (what actions should we take right now?).",
        mba="<b>MBA Executive Framing:</b> This project applies the Gartner/INFORMS 4-Stage Analytics Value Escalator to 1,067,371 transaction rows from <code>online_retail_II.xlsx</code>. We progress from historical OLAP aggregation (<b>Descriptive</b>) to root-cause variance decomposition and cohort retention auditing (<b>Diagnostic</b>), multiplicative seasonal decomposition &amp; RFM churn scoring (<b>Predictive</b>, R² = 97.7%), and constrained ROI policy simulation (<b>Prescriptive</b>, unlocking <b>+£741.1K/yr</b>).",
    ),
    "descriptive": dict(
        question="Stage 1 Question: What happened to sales, orders, products, and markets over 2009–2011?",
        title='Stage 1: Descriptive Analytics — "What Happened?"',
        simple="<b>In Simple Terms:</b> Descriptive analytics summarizes the raw scoreboard. Over two years, the store rang up <b>£20.97M</b> in gross sales across <b>40,077 valid orders</b> (average basket <b>£523.31</b>), but lost <b>£1.53M (7.28%)</b> to cancelled orders. Most buyers are UK wholesale shops ordering on weekday afternoons (10am–3pm) and stocking up heavily every September–November for Christmas.",
        mba="<b>MBA Executive Framing:</b> Descriptive aggregation reveals a highly seasonal, UK-centric B2B giftware wholesaler: <b>85.21%</b> domestic UK revenue share, extreme Q4 holiday clustering (<b>44.95%</b> of annual volume in Sep–Dec; November peak of <b>£1.51M</b> vs. February trough of <b>£524K</b>), and a <b>1.79x higher Average Order Value</b> in international export markets (£875.67 vs. £489.15 UK).",
    ),
    "diagnostic": dict(
        question="Stage 2 Question: Why did we lose £1.53M to cancellations and why did 35.7% of customers quit?",
        title='Stage 2: Diagnostic Analytics — "Why Did It Happen?"',
        simple="<b>In Simple Terms:</b> Why did £1.53M leak out of the register? When we open the cancelled receipts, we discover three big surprises: (1) <b>52.3% (£799K)</b> isn't returned merchandise at all—it's staff manually typing in Amazon fees and write-offs; (2) <b>16.1% (£246K)</b> came from just <b>two gigantic orders</b> that were typed in and cancelled the same day; and (3) <b>31.6% (£483K)</b> comes from fragile glass and ceramic items breaking in the mail. Plus, <b>61.7%</b> of first-time buyers never come back for a second order!",
        mba="<b>MBA Executive Framing:</b> Root-cause variance decomposition falsifies the assumption that the 7.28% cancellation rate is uniform retail return friction. Instead, leakage bifurcates into <b>ERP governance failures</b> (£798.7K non-merchandise adjustments + 13.36% loss rate on 243,007 unauthenticated guest rows), <b>unverified whale order reversals</b> (£245.9K across 2 SKUs), and <b>fragile SKU transit breakage</b> (£482.7K), compounded by a <b>35.71% YoY customer cohort churn rate</b>.",
    ),
    "predictive": dict(
        question="Stage 3 Question: What will happen in 2012 if current trends, seasonality, and churn continue?",
        title='Stage 3: Predictive Analytics — "What Will Happen Next?"',
        simple="<b>In Simple Terms:</b> Using the repeating holiday wave from 2010 and 2011, our forecasting model (97.7% accuracy) predicts 2012 gross sales will reach <b>£10.06M</b>—with nearly half arriving between September and December. However, if we don't change how we operate, we will lose another <b>~£764K</b> to cancellations, and <b>652 high-spending customers</b> (who previously spent <b>£1.51M</b>) are on track to walk away forever.",
        mba="<b>MBA Executive Framing:</b> After deduplicating the 9-day Dec 2010 sheet overlap (£438.9K), a multiplicative seasonal time-series model (MAPE = 4.23%, R² = 97.66%) projects <b>£10,063,955</b> in next-12M gross volume. Concurrently, our empirical Y1→Y2 RFM transition matrix flags <b>£1,513,702</b> in historical spend across <b>652 At-Risk High-Value accounts</b> (121–365 days inactive) and quantifies how frequency thresholds collapse churn from <b>61.73% (1 order)</b> to <b>22.52% (3–5 orders)</b>.",
    ),
    "prescriptive": dict(
        question="Stage 4 Question: What specific actions and rules should management implement to prevent losses?",
        title='Stage 4: Prescriptive Analytics — "What Should Be Done to Prevent It?"',
        simple="<b>In Simple Terms:</b> Knowing what will go wrong is only useful if we prevent it. By putting four simple rules in place—(1) requiring a deposit before shipping mega-orders over £10K, (2) locking down manual fee write-offs in the computer system, (3) adding foam padding to fragile cake stands &amp; glass holders, and (4) sending an automatic 60-day restock coupon to slipping buyers—the company can save and recover <b>£741,144 per year</b> (an <b>8.7x return</b> on an £85K investment).",
        mba="<b>MBA Executive Framing:</b> Prescriptive policy simulation optimizes four targeted operational interventions against our verified annualized leakage pools. Under the <b>MBA Recommended Plan</b>, implementing an ERP whale-order escrow gate (80% capture), dual-approval fee governance (75% capture), fragile-SKU protective packaging (45% capture), and automated 60-day RFM win-back triggers (31% capture) recovers <b>+£741,144/yr</b>, lifting projected 2012 net revenue from <b>£9.30M to £10.04M</b>.",
    ),
}

# =============================================================================
# SESSION STATE DEFAULTS
# =============================================================================
for _k, _v in LEVER_DEFAULTS.items():
    st.session_state.setdefault(f"lv_{_k}", _v)
st.session_state.setdefault("period", "All")
st.session_state.setdefault("market", "All")


def _reset_filters():
    st.session_state["period"] = "All"
    st.session_state["market"] = "All"


def _apply_preset(name):
    for k, v in PRESETS[name].items():
        st.session_state[f"lv_{k}"] = v


# =============================================================================
# HELPERS
# =============================================================================
def gbp(v, d=0):
    sign = "-" if v < 0 else ""
    return f"{sign}£{abs(v):,.{d}f}"


def H(html):
    """Render raw HTML (collapsed to one line so Markdown never treats it as code)."""
    st.markdown("".join(line.strip() for line in html.splitlines()), unsafe_allow_html=True)


def table(headers, rows, aligns=None):
    aligns = aligns or ["left"] * len(headers)
    head = "".join(f'<th style="text-align:{a}">{h}</th>' for h, a in zip(headers, aligns))
    body = ""
    for r in rows:
        body += "<tr>" + "".join(f'<td style="text-align:{a}">{c}</td>' for c, a in zip(r, aligns)) + "</tr>"
    return f'<div class="tbl-wrap"><table class="tbl"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'


def card(label, value, sub="", color="#2563eb", value_color=None):
    vc = f"color:{value_color};" if value_color else ""
    return (
        f'<div class="card"><div class="muted small">{label}</div>'
        f'<div class="big" style="{vc}">{value}</div>'
        f'<div class="small" style="color:{color};font-weight:600">{sub}</div></div>'
    )


def presc_calc(lv):
    saved = {k: LEVER_POOLS[k] * lv[k] / 100 for k in LEVER_POOLS}
    leak_only = saved["whale"] + saved["erp"] + saved["pack"]
    total = leak_only + saved["churn"]
    base_net = BASE_GROSS_2012 - BASE_LEAK_2012
    return dict(
        saved=saved,
        total=total,
        leak_pct=leak_only / BASE_LEAK_2012 * 100,
        base_net=base_net,
        opt_net=base_net + total,
        roi_x=total / IMPL_COST,
        roi_pct=(total - IMPL_COST) / IMPL_COST * 100,
    )


def forecast_calc(scenario, q4_shock):
    mult = {"Baseline Trend (+1.63% YoY)": 1.0, "Optimistic Export Expansion (+8.0%)": 1.063, "UK Retail Contraction (-6.0%)": 0.925}[scenario]
    q4m = 1 + q4_shock / 100
    adj = [v * mult * (q4m if (i == 0 or i >= 9) else 1.0) for i, v in enumerate(BASE_FORECAST)]
    gross = sum(adj)
    leak = gross * LEAK_RATIO
    q4_sum = adj[0] + adj[9] + adj[10] + adj[11]
    return adj, gross, leak, gross - leak, q4_sum, q4_sum / gross * 100


# =============================================================================
# SIDEBAR: CONTROLS (dark mode lives here)
# =============================================================================
with st.sidebar:
    st.markdown("### ⚙️ Dashboard Controls")
    dark = st.toggle("🌙 Dark mode", value=False, key="dark")
    explain_mode = st.radio("Explanation lens", ["Simple Terms", "MBA Executive Lens"], horizontal=False, key="explain")
    st.selectbox(
        "Period filter",
        ["All", "2009-2010", "2010-2011"],
        format_func=lambda x: {"All": "All Years (2009–2011)", "2009-2010": "Sheet 1: Year 2009–2010", "2010-2011": "Sheet 2: Year 2010–2011"}[x],
        key="period",
    )
    st.selectbox(
        "Market filter",
        ["All", "UK", "Intl"],
        format_func=lambda x: {"All": "All Markets (43 Countries)", "UK": "United Kingdom Only (85.2%)", "Intl": "International Ex-UK (14.8%)"}[x],
        key="market",
    )
    st.button("Reset global filters", on_click=_reset_filters, use_container_width=True)

# =============================================================================
# THEME (CSS + Plotly)
# =============================================================================
if dark:
    T = dict(bg="#0b1120", surface="#131c31", surface2="#1a2540", border="#27344f", text="#e2e8f0", muted="#94a3b8",
             grid="#27344f", head="#020617", accent="#60a5fa", tpl="plotly_dark")
else:
    T = dict(bg="#f8fafc", surface="#ffffff", surface2="#f1f5f9", border="#e2e8f0", text="#0f172a", muted="#64748b",
             grid="#e2e8f0", head="#0f172a", accent="#2563eb", tpl="plotly_white")

st.markdown(
    f"""
<style>
:root {{
  --bg:{T['bg']}; --surface:{T['surface']}; --surface2:{T['surface2']}; --border:{T['border']};
  --text:{T['text']}; --muted:{T['muted']}; --accent:{T['accent']};
}}
.stApp, [data-testid="stAppViewContainer"] {{ background: var(--bg); color: var(--text); }}
[data-testid="stHeader"] {{ background: var(--bg); }}
[data-testid="stSidebar"] {{ background: var(--surface); border-right: 1px solid var(--border); }}
.stApp p, .stApp li, .stApp label, .stApp h1, .stApp h2, .stApp h3, .stApp h4,
.stApp [data-testid="stMarkdownContainer"], .stApp [data-testid="stWidgetLabel"] p,
.stApp [data-testid="stWidgetLabel"] {{ color: var(--text); }}
div[data-baseweb="select"] > div, div[data-baseweb="input"] > div, .stNumberInput input {{
  background: var(--surface2) !important; color: var(--text) !important; border-color: var(--border) !important; }}
div[data-baseweb="select"] span, div[data-baseweb="select"] div {{ color: var(--text) !important; }}
div[data-baseweb="popover"] ul, div[data-baseweb="popover"] li {{ background: var(--surface) !important; color: var(--text) !important; }}
.stButton > button, .stDownloadButton > button {{
  background: var(--surface2); color: var(--text); border: 1px solid var(--border); border-radius: 8px; }}
.stButton > button:hover, .stDownloadButton > button:hover {{ border-color: var(--accent); color: var(--accent); }}
button[data-baseweb="tab"] {{ color: var(--muted); font-weight: 600; }}
button[data-baseweb="tab"][aria-selected="true"] {{ color: var(--accent); }}
div[data-baseweb="tab-list"] {{ border-bottom: 1px solid var(--border); }}
.card {{ background: var(--surface); border: 1px solid var(--border); border-radius: 14px; padding: 14px 16px;
        box-shadow: 0 1px 3px rgba(0,0,0,.08); height: 100%; }}
.big {{ font-size: 1.35rem; font-weight: 800; margin-top: 2px; color: var(--text); }}
.small {{ font-size: .75rem; }}
.muted {{ color: var(--muted); }}
.kicker {{ font-size: .7rem; font-weight: 700; letter-spacing: .06em; text-transform: uppercase; color: var(--accent); }}
.h3 {{ font-size: 1.05rem; font-weight: 700; color: var(--text); margin: 2px 0 6px; }}
.topbar {{ background: {T['head']}; color: #fff; border-radius: 14px; padding: 14px 18px; margin-bottom: 14px; }}
.topbar .tag {{ font-size: .68rem; font-weight: 700; text-transform: uppercase; letter-spacing: .05em;
               background: rgba(59,130,246,.2); color: #93c5fd; border: 1px solid rgba(96,165,250,.3);
               padding: 2px 8px; border-radius: 6px; }}
.topbar h1 {{ color: #fff !important; font-size: 1.25rem; margin: 6px 0 0; padding: 0; }}
.banner {{ background: linear-gradient(90deg,#0b1a4a,#0f172a,#1e1b4b); color: #fff; border-radius: 14px; padding: 16px 20px;
          border: 1px solid rgba(30,58,138,.5); margin-bottom: 14px; }}
.banner * {{ color: #e2e8f0; }}
.banner h2 {{ color: #fff !important; font-size: 1.2rem; margin: 6px 0; padding: 0; }}
.banner .pill {{ font-size: .68rem; font-weight: 700; text-transform: uppercase; padding: 2px 8px; border-radius: 6px;
                background: rgba(16,185,129,.2); color: #6ee7b7 !important; border: 1px solid rgba(52,211,153,.3); }}
.banner .q {{ color: #bfdbfe !important; font-size: .8rem; margin-left: 8px; }}
.banner .p {{ font-size: .85rem; line-height: 1.55; }}
.banner .hl {{ text-align: right; background: rgba(255,255,255,.08); border-radius: 10px; padding: 8px 14px; }}
.banner .hl b {{ color: #6ee7b7 !important; font-size: 1.1rem; }}
.tbl-wrap {{ overflow-x: auto; border: 1px solid var(--border); border-radius: 10px; }}
.tbl {{ width: 100%; border-collapse: collapse; font-size: .78rem; color: var(--text); }}
.tbl th {{ background: var(--surface2); color: var(--muted); font-weight: 600; padding: 8px 10px; border-bottom: 1px solid var(--border); }}
.tbl td {{ padding: 7px 10px; border-bottom: 1px solid var(--border); vertical-align: top; }}
.tbl tr:last-child td {{ border-bottom: none; }}
.box {{ border-radius: 10px; padding: 12px; font-size: .78rem; border: 1px solid var(--border); background: var(--surface2); }}
.note {{ border-radius: 10px; padding: 10px 12px; font-size: .78rem; margin-top: 8px; border: 1px solid; }}
.note.amber {{ background: rgba(245,158,11,.12); border-color: rgba(245,158,11,.4); }}
.note.purple {{ background: rgba(139,92,246,.12); border-color: rgba(139,92,246,.4); }}
.chip {{ display:inline-block; padding: 1px 8px; border-radius: 6px; font-size: .7rem; font-weight: 700; color:#fff; }}
.progress {{ width:100%; height:10px; background: var(--surface2); border-radius: 999px; overflow:hidden; border:1px solid var(--border); }}
.progress > div {{ height:100%; }}
code {{ background: var(--surface2) !important; color: var(--accent) !important; padding: 1px 5px; border-radius: 4px; font-size: .78em; }}
</style>
""",
    unsafe_allow_html=True,
)


def style_fig(fig, height=320, legend_bottom=False):
    fig.update_layout(
        template=T["tpl"],
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color=T["text"], size=12),
        margin=dict(l=10, r=10, t=30, b=10),
        legend=dict(orientation="h", yanchor="bottom" if legend_bottom else "top",
                    y=-0.25 if legend_bottom else 1.12, x=0),
    )
    fig.update_xaxes(gridcolor=T["grid"], zerolinecolor=T["grid"])
    fig.update_yaxes(gridcolor=T["grid"], zerolinecolor=T["grid"])
    return fig


def show(fig):
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})


def banner(stage):
    info = BANNERS[stage]
    simple = explain_mode == "Simple Terms"
    pill = "MBA IBA Framework • " + ("Simple Terms Mode" if simple else "Executive Analytics Lens")
    p = presc_calc({k: st.session_state[f"lv_{k}"] for k in LEVER_POOLS})
    H(f"""
    <div class="banner"><div style="display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap">
      <div style="flex:1;min-width:300px">
        <span class="pill">{pill}</span><span class="q">{info['question']}</span>
        <h2>{info['title']}</h2>
        <div class="p">{info['simple'] if simple else info['mba']}</div>
      </div>
      <div class="hl"><div style="font-size:.68rem;text-transform:uppercase;font-weight:600">Primary Value Unlocked</div>
        <b>+{gbp(p['total'])} / yr ROI</b></div>
    </div></div>
    """)


# =============================================================================
# HEADER + KPI RIBBON
# =============================================================================
H("""
<div class="topbar">
  <span class="tag">MBA Course Deliverable • Intro to Business Analytics</span>
  <span style="font-size:.75rem;color:#94a3b8;margin-left:8px">Dataset: UCI Online Retail II (1,067,371 Rows • Dec 2009 – Dec 2011)</span>
  <h1>From Hindsight to Foresight: 4-Stage Analytics of UK &amp; Global E-Commerce</h1>
</div>
""")

period, market = st.session_state["period"], st.session_state["market"]
S = SLICES[(period, market)]
H(f'<div class="small muted" style="margin-bottom:6px"><b>ACTIVE DATASET SLICE:</b> '
  f'<span style="color:{T["accent"]};font-weight:700">{S["label"]}</span></div>')

k = st.columns(6)
cancel_rate = S["cancel"] / S["gross"] * 100
kpis = [
    ("Gross Sales Revenue", gbp(S["gross"]), f"{S['valid']:,} valid invoices", "#10b981", None),
    ("Cancellation Leakage", "-" + gbp(S["cancel"]), f"{cancel_rate:.2f}% of gross revenue lost", "#f43f5e", "#f43f5e"),
    ("Net Realized Revenue", gbp(S["net"]), "Realized after cancellations", T["muted"], None),
    ("Valid vs. Cancelled Orders", f"{S['valid']:,}", f"{S['canc_orders']:,} cancelled invoices", "#f59e0b", None),
    ("Average Order Value", gbp(S["aov"], 2), "1.79x higher than UK AOV" if market == "Intl" else "B2B wholesale basket size", T["muted"], None),
    ("Identified Customers", f"{S['customers']:,}", "Identified accounts in slice", T["muted"], None),
]
for col, (lab, val, sub, c, vc) in zip(k, kpis):
    with col:
        H(card(lab, val, sub, c, vc))

st.write("")
tabs = st.tabs(["0. IBA Overview", "1. Descriptive (What?)", "2. Diagnostic (Why?)", "3. Predictive (What Next?)", "4. Prescriptive (What To Do?)"])

# =============================================================================
# STAGE 0: OVERVIEW
# =============================================================================
with tabs[0]:
    banner("overview")
    stage_cards = [
        ("#2563eb", "Stage 1 • Hindsight", "What Happened?", "1. Descriptive Analytics",
         "Looking in the rearview mirror. Summarizes 2 years of store receipts to see total sales, peak holiday months, and top products.",
         ["<b>£20.97M</b> gross sales across <b>40,077</b> valid orders (AOV <b>£523.31</b>).",
          "<b>85.21%</b> revenue concentration inside the UK; <b>45.0%</b> in Q4 (Sep–Dec).",
          "B2B daytime buying rhythm: peaks Thursdays &amp; 10am–3pm (nearly closed Saturdays)."]),
        ("#f59e0b", "Stage 2 • Insight", "Why Did It Happen?", "2. Diagnostic Analytics",
         "Opening the hood to see why the engine leaked. Drills into cancelled invoices, missing customer IDs, and customer drop-off.",
         ["<b>£1.53M</b> leakage split: <b>52.3%</b> manual/fee write-offs, <b>31.6%</b> fragile returns, <b>16.1%</b> 2 whale cancellations.",
          "Unidentified guest orders suffer a <b>13.36%</b> loss rate (<b>2.17x</b> worse than members).",
          "<b>35.71%</b> of Year-1 buyers churned in Year 2 (<b>61.7%</b> churn among 1-time buyers)."]),
        ("#7c3aed", "Stage 3 • Foresight", "What Will Happen?", "3. Predictive Analytics",
         "Checking the weather forecast. Uses past seasonal waves and buyer habits (RFM) to predict next year's sales and who will quit.",
         ["Seasonal Time-Series Model (<b>R² = 97.7%</b>, <b>MAPE = 4.23%</b>) projects <b>£10.06M</b> gross sales in 2012.",
          "Without intervention, <b>~£764K/yr</b> will leak in cancellations &amp; fee reversals.",
          "<b>652</b> \"At-Risk High-Value\" accounts representing <b>£1.51M</b> historical spend face imminent churn."]),
        ("#059669", "Stage 4 • Action", "What Should We Do?", "4. Prescriptive Analytics",
         "Setting the GPS route to avoid traffic. Tests concrete business rules and calculates exact pound savings before spending a penny.",
         ["<b>Whale Order Escrow Gate (&gt;£10K):</b> Prevents £168K+ single-order cancellation shocks.",
          "<b>ERP Fee Approval Controls:</b> Caps manual <code>M</code> &amp; <code>AMAZONFEE</code> write-offs.",
          "<b>60-Day RFM Win-Back &amp; Fragile SKU Packaging:</b> Recovers <b>£740.6K/yr</b> under recommended plan."]),
    ]
    cols = st.columns(4)
    for col, (c, badge, q, title, desc, bullets) in zip(cols, stage_cards):
        with col:
            lis = "".join(f'<li style="margin-bottom:6px">{b}</li>' for b in bullets)
            H(f"""
            <div class="card" style="border-top:4px solid {c}">
              <div style="display:flex;justify-content:space-between"><span class="chip" style="background:{c}">{badge}</span>
              <span class="small muted">{q}</span></div>
              <div class="h3" style="margin-top:10px">{title}</div>
              <div class="small muted"><b>Simple Terms:</b> {desc}</div>
              <ul class="small" style="padding-left:16px;margin-top:10px">{lis}</ul>
            </div>
            """)

    st.write("")
    c1, c2 = st.columns([2, 1])
    with c1:
        H("""
        <div class="card"><div class="kicker">IBA Data Engineering &amp; Audit Note</div>
        <div class="h3">What Is Inside <code>online_retail_II.xlsx</code>? (1,067,371 Line Items)</div>
        <div class="small muted" style="margin-bottom:10px">Before building models, an MBA analyst audits raw data quality. Inspecting both workbook tabs
        (<code>Year 2009-2010</code> and <code>Year 2010-2011</code>) revealed four structural anomalies that distort naive averages if left uncleaned:</div>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px">
          <div class="box"><b>1. Valid Positive Sales Rows</b> <span style="color:#10b981;font-weight:800;float:right">1,041,670 rows (97.59%)</span><br>
            Standard fulfilled B2B &amp; retail giftware transactions with positive quantity and price, generating <b>£20,972,594.57</b> across 40,077 invoices.</div>
          <div class="box"><b>2. C-Invoices &amp; Negative Quantities</b> <span style="color:#f43f5e;font-weight:800;float:right">22,951 rows (2.15%)</span><br>
            Invoices prefixed with <code>C</code> (11,685 invoices) or inventory write-downs totaling <b>-£1,526,667.86</b> net (<b>£1,527,415.00</b> absolute reversal value).</div>
          <div class="box"><b>3. Dec 1–9, 2010 Sheet Overlap</b> <span style="color:#f59e0b;font-weight:800;float:right">22,523 duplicate rows</span><br>
            Both Excel sheets include Dec 1–9, 2010 (<b>£438,852.65</b> valid sales). Our Stage 3 forecast deduplicates Dec 2010 (<b>£823,746.14</b> clean) so trend slopes aren't artificially inflated.</div>
          <div class="box"><b>4. Bad Debt &amp; Missing Customer IDs</b> <span style="color:#a78bfa;font-weight:800;float:right">243,007 guest rows (22.8%)</span><br>
            Includes 2,750 zero/negative price rows—featuring 5 explicit <code>Adjust bad debt</code> (Code <code>B</code>) entries totaling <b>-£158,676.14</b>.</div>
        </div></div>
        """)
    with c2:
        H('<div class="kicker" style="color:#64748b">Year-over-Year Snapshot</div><div class="h3">Sheet 1 vs. Sheet 2 Performance</div>'
          '<div class="small muted">Gross revenue grew +3.50%, but cancellation losses surged +42.38% in Year 2.</div>')
        fig = go.Figure()
        fig.add_bar(name="Gross Sales", x=["2009–2010", "2010–2011"], y=[10305892, 10666703], marker_color="#2563eb")
        fig.add_bar(name="Net Realized", x=["2009–2010", "2010–2011"], y=[9675290, 9769890], marker_color="#10b981")
        fig.add_bar(name="Cancellation Loss", x=["2009–2010", "2010–2011"], y=[630603, 896812], marker_color="#f43f5e")
        fig.update_layout(barmode="group", yaxis_tickprefix="£", yaxis_tickformat=".2s")
        show(style_fig(fig, 280, legend_bottom=True))
        H(f'<div class="small" style="display:flex;justify-content:space-between"><span class="muted"><b>Year 2 Cancellation Surge:</b></span>'
          f'<b style="color:#f43f5e">£629.9K → £896.8K (+42.4%)</b></div>')

# =============================================================================
# STAGE 1: DESCRIPTIVE
# =============================================================================
with tabs[1]:
    banner("descriptive")
    a, b, c = st.columns(3)
    with a:
        H('<div class="card"><div class="kicker">1. Extreme Q4 Seasonality</div><div class="big">Nov Peaks at £1.51M / mo</div>'
          '<div class="small muted">Sales double every September–November as retail boutiques stock up for Christmas, then drop by <b>65%</b> in February (<b>£523.6K</b> in Feb 2011).</div></div>')
    with b:
        H('<div class="card"><div class="kicker">2. Heavy UK Core vs. High-AOV Export</div><div class="big">85.2% UK • £875.67 Intl AOV</div>'
          '<div class="small muted">The UK drives <b>£17.87M</b> at a <b>£489.15</b> average order, whereas international buyers (led by EIRE, Netherlands, Germany, France) place bulk orders averaging <b>£875.67</b> (<b>1.79x</b> UK).</div></div>')
    with c:
        H('<div class="card"><div class="kicker">3. B2B Wholesale Clockwork</div><div class="big">65.2% Sales 10am–3pm</div>'
          '<div class="small muted">Thursday is the #1 day (<b>£4.31M</b> across 8,288 orders) and 12:00 PM is the #1 hour (<b>£2.91M</b>). Saturday has only 30 orders (<b>£9,803</b>), proving this is a B2B wholesaler.</div></div>')

    st.write("")
    H('<div class="kicker">Descriptive Time-Series (25 Months)</div>'
      '<div class="h3">Monthly Gross Revenue vs. Cancellation Leakage (Dec 2009 – Dec 2011)</div>'
      '<div class="small muted">Use the sidebar Market Filter to compare United Kingdom vs. International monthly trajectories. Note: Dec 2011 contains only 9 trading days (Dec 1–9, 2011).</div>')
    rows = [m for m in MONTHLY if period == "All" or m[1] == period or m[1] == "both"]
    xs = [m[0] for m in rows]
    if market == "UK":
        gross = [m[2] for m in rows]; canc = [m[4] for m in rows]
    elif market == "Intl":
        gross = [m[3] for m in rows]; canc = [m[5] for m in rows]
    else:
        gross = [m[2] + m[3] for m in rows]; canc = [m[4] + m[5] for m in rows]
    fig = go.Figure()
    fig.add_bar(x=xs, y=canc, name="Cancellation Leakage (£)", marker_color="#f43f5e")
    fig.add_scatter(x=xs, y=gross, name="Gross Sales Revenue (£)", mode="lines+markers", line=dict(color="#3b82f6", width=3), fill="tozeroy",
                    fillcolor="rgba(59,130,246,.12)")
    fig.update_layout(yaxis_tickprefix="£", yaxis_tickformat=".2s", hovermode="x unified")
    show(style_fig(fig, 380))

    left, right = st.columns(2)
    with left:
        H('<div class="kicker" style="color:#6366f1">Geographic Distribution (43 Countries)</div>'
          '<div class="h3">Top International Export Markets (Ex-UK) &amp; AOV</div>'
          '<div class="small muted">UK = £17.87M (85.2%). Plotting top international markets reveals where high-AOV wholesale expansion is thriving (Netherlands AOV = <b>£2,430.84</b>) vs. where high cancellation friction occurs (Norway <b>34.71%</b>, Spain <b>15.86%</b>).</div>')
        exp = TOP_COUNTRIES[1:10][::-1]
        fig = go.Figure(go.Bar(x=[c[1] for c in exp], y=[c[0] for c in exp], orientation="h", marker_color="#6366f1"))
        fig.update_layout(xaxis_tickprefix="£", xaxis_tickformat=".2s")
        show(style_fig(fig, 300))
        trs = []
        for cn, g, sh, o, cu, aov, cp in TOP_COUNTRIES:
            col_ = "#f43f5e" if cp >= 10 else ("#10b981" if cp <= 2 else T["text"])
            trs.append([f"<b>{cn}</b>", gbp(g), f"{sh:.2f}%", f"{o:,}", f"<b>{gbp(aov, 2)}</b>", f'<b style="color:{col_}">{cp:.2f}%</b>'])
        H(table(["Country", "Gross Sales", "Share", "Orders", "AOV", "Cancel %"], trs, ["left"] + ["right"] * 5))
    with right:
        H('<div class="kicker" style="color:#0d9488">Product Portfolio Analysis (4,917 SKUs)</div><div class="h3">Top Revenue-Generating Items</div>')
        pf = st.radio("Product view", ["Physical Merchandise", "All Codes (Incl. Postage/Manual)"], horizontal=True, label_visibility="collapsed")
        plist = PRODUCTS_MERCH if pf == "Physical Merchandise" else PRODUCTS_ALL
        H('<div class="small muted">Toggle between physical giftware SKUs (led by <code>22423</code> <i>Regency Cakestand 3 Tier</i> at <b>£344,563</b>) and all codes (which exposes <b>£790,971</b> in non-merchandise codes <code>M</code> Manual, <code>DOT</code> Dotcom Postage, and <code>POST</code>).</div>')
        top = plist[:8][::-1]
        fig = go.Figure(go.Bar(
            x=[p[2] for p in top], y=[f"{p[0]}: {p[1][:18]}…" for p in top], orientation="h",
            marker_color=["#f43f5e" if p[0] in FEE_CODES else "#0d9488" for p in top]))
        fig.update_layout(xaxis_tickprefix="£", xaxis_tickformat=".2s")
        show(style_fig(fig, 300))
        trs = [[f'<b style="color:{"#f43f5e" if p[0] in FEE_CODES else "#14b8a6"};font-family:monospace">{p[0]}</b>', p[1],
                f"<b>{gbp(p[2])}</b>", f"{p[3]:,}", f"{p[4]:,}"] for p in plist]
        H(table(["Code", "Description", "Gross Rev", "Units", "Orders"], trs, ["left", "left", "right", "right", "right"]))

    st.write("")
    l2, r2 = st.columns(2)
    with l2:
        H('<div class="kicker">Weekly Operational Cadence</div><div class="h3">Revenue &amp; Orders by Day of the Week</div>'
          '<div class="small muted">Thursday leads the week (<b>£4,306,392</b>; 8,288 orders) followed by Tuesday (<b>£4,185,863</b>). Saturday is virtually inactive (<b>£9,803</b>; 30 orders).</div>')
        cols_ = ["#cbd5e1" if d == "Saturday" else ("#1d4ed8" if d == "Thursday" else "#3b82f6") for d in DOW_LABELS]
        fig = go.Figure(go.Bar(x=DOW_LABELS, y=DOW_VALUES, marker_color=cols_))
        fig.update_layout(yaxis_tickprefix="£", yaxis_tickformat=".2s")
        show(style_fig(fig, 280))
    with r2:
        H('<div class="kicker" style="color:#7c3aed">Intraday B2B Purchasing Window</div><div class="h3">Revenue Distribution by Hour of Day (06:00 – 20:00)</div>'
          '<div class="small muted">Purchasing surges at 09:00, peaks at 12:00 PM (<b>£2,910,225</b>; 6,427 orders), and tapers off rapidly after 16:00—characteristic of corporate wholesale buyers ordering from their desks.</div>')
        fig = go.Figure(go.Scatter(x=HOUR_LABELS, y=HOUR_VALUES, mode="lines", line=dict(color="#8b5cf6", width=3, shape="spline"),
                                   fill="tozeroy", fillcolor="rgba(139,92,246,.18)"))
        fig.update_layout(yaxis_tickprefix="£", yaxis_tickformat=".2s")
        show(style_fig(fig, 280))

# =============================================================================
# STAGE 2: DIAGNOSTIC
# =============================================================================
with tabs[2]:
    banner("diagnostic")
    H('<div class="kicker" style="color:#f59e0b">Diagnostic Root-Cause Decomposition</div>'
      '<div class="h3">Why Did £1,527,415 Leak Through Cancelled &amp; Negative Invoices?</div>'
      '<div class="small muted">Select one of the three root-cause buckets below to inspect the exact stock codes, anomalies, and operational failures behind that portion of the loss. '
      'Total Reversal Pool: £1,527,415.00 (11,685 Cancelled Invoices).</div>')
    bc = st.columns(3)
    bucket_cards = [
        ("fees", "#f43f5e", "52.29% of Loss", "£798,740.86", "989 non-merchandise adjustment events (M Manual, AMAZONFEE, BANK CHARGES, POST, D Discount)."),
        ("merch", "#f59e0b", "31.60% of Loss", "£482,724.90", "10,832 recurring operational return events concentrated in fragile glass, ceramic, and decorative lighting SKUs."),
        ("whales", "#8b5cf6", "16.10% of Loss", "£245,949.24", "Just 2 massive B2B bulk orders (23843 Little Birdie &amp; 23166 Ceramic Storage Jar) entered without pre-shipment verification!"),
    ]
    for col, (key, c, share, val, desc) in zip(bc, bucket_cards):
        with col:
            H(f'<div class="card" style="border-left:4px solid {c}"><div class="small" style="font-weight:700;color:{c}">{DIAG_BUCKETS[key]["name"]} '
              f'<span class="chip" style="background:{c};float:right">{share}</span></div><div class="big">{val}</div><div class="small muted">{desc}</div></div>')
    bucket = st.radio(
        "Inspect bucket", list(DIAG_BUCKETS.keys()), horizontal=True,
        format_func=lambda x: DIAG_BUCKETS[x]["name"], key="diag_bucket",
    )
    B = DIAG_BUCKETS[bucket]
    d1, d2 = st.columns([5, 7])
    with d1:
        H('<div class="small muted" style="font-weight:700;text-transform:uppercase">Loss Composition &amp; Top Culprits</div>')
        fig = go.Figure(go.Pie(
            labels=["Fee & Manual Adjustments (£798.7K • 52.3%)", "Fragile Merchandise Returns (£482.7K • 31.6%)", "2 Bulk Whale Reversals (£245.9K • 16.1%)"],
            values=[798740.86, 482724.90, 245949.24], hole=0.55,
            marker=dict(colors=["#f43f5e", "#f59e0b", "#8b5cf6"], line=dict(color=T["surface"], width=2)), textinfo="percent"))
        show(style_fig(fig, 320, legend_bottom=True))
    with d2:
        trs = [[f'<b style="color:#f43f5e;font-family:monospace">{r[0]}</b>', f"<b>{r[1]}</b>", f'<b style="color:#f43f5e">-{gbp(r[2], 2)}</b>',
                f"{r[3]:,}", f"{r[4]:,}", f'<span class="muted">{r[5]}</span>'] for r in B["rows"]]
        H(f'<div class="card"><div style="display:flex;justify-content:space-between;gap:8px"><div class="h3">{B["title"]}</div>'
          f'<span class="chip" style="background:#f43f5e;height:fit-content">{B["badge"]}</span></div>'
          f'<div class="small muted" style="margin-bottom:10px">{B["narrative"]}</div>'
          + table(["StockCode", "Item / Adjustment", "Loss Value", "Units / Qty", "Events", "Diagnostic Root Cause"], trs,
                  ["left", "left", "right", "right", "right", "left"]) + "</div>")

    st.write("")
    g1, g2 = st.columns(2)
    with g1:
        H('<div class="kicker" style="color:#f43f5e">Diagnostic Finding #2: Identity &amp; Credit Governance</div>'
          '<div class="h3">Why Unidentified Guest Orders Bleed 2.17x More Revenue</div>'
          '<div class="small muted"><b>243,007 rows (22.77%)</b> have no <code>Customer ID</code>. Unidentified transactions bring in <b>£3,229,165</b> (15.4% of gross revenue) but suffer <b>£431,531</b> in cancellations—a <b>13.36% loss rate</b> vs. <b>6.17%</b> for registered accounts, and generate more cancelled invoices (3,784) than valid orders (3,108)!</div>')
        fig = go.Figure(go.Bar(x=["Registered Member (Has Customer ID)", "Unidentified / Guest (Missing ID)"], y=[6.17, 13.36],
                               marker_color=["#3b82f6", "#f43f5e"], text=["6.17%", "13.36%"], textposition="outside"))
        fig.update_layout(yaxis=dict(range=[0, 16], ticksuffix="%"))
        show(style_fig(fig, 280))
        H('<div class="note amber"><b>Business Explanation:</b> Allowing unauthenticated orders and booking marketplace fee write-offs without tying them to a verified <code>Customer ID</code> creates an accountability black hole and prevents automated CRM remarketing on £3.23M of revenue.</div>')
    with g2:
        H('<div class="kicker" style="color:#8b5cf6">Diagnostic Finding #3: Pareto Concentration &amp; Cohort Drop-Off</div>'
          '<div class="h3">Extreme Whale Dependence: Top 5% Drive 51.9% of Sales</div>'
          '<div class="small muted">Across <b>5,878</b> identified customers (<b>£17.74M</b>), the top <b>1% (58 accounts)</b> drive <b>31.77%</b> of revenue and the top <b>20% (1,175 accounts)</b> drive <b>77.24%</b>. Out of 4,312 Year-1 customers, <b>1,540 (35.71%) never bought again in Year 2</b>; 1-time buyers churn at <b>61.73%</b>.</div>')
        fig = go.Figure(go.Scatter(x=["Top 1% (58 VIPs)", "Top 5% (293)", "Top 10% (587)", "Top 20% (1,175)", "All 100% (5,878)"],
                                   y=[31.77, 51.93, 63.89, 77.24, 100.0], mode="lines+markers", fill="tozeroy",
                                   line=dict(color="#8b5cf6", width=3), fillcolor="rgba(139,92,246,.18)", name="Cumulative Share of Identified Revenue (%)"))
        fig.update_layout(yaxis=dict(range=[0, 105], ticksuffix="%"))
        show(style_fig(fig, 280))
        H('<div class="note purple"><b>Business Explanation:</b> The business is running on a "leaky treadmill"—acquiring 1,566 new buyers in Year 2 just to replace the 1,540 Year-1 buyers who churned (+26 net active customer growth), leaving growth hostage to 58 VIP whale accounts.</div>')

# =============================================================================
# STAGE 3: PREDICTIVE
# =============================================================================
with tabs[3]:
    banner("predictive")
    H('<div class="kicker" style="color:#7c3aed">Predictive Model #1: Multiplicative Seasonal Time-Series Forecast</div>'
      '<div class="h3">12-Month Forward Revenue Projection (Dec 2011 Full Month – Nov 2012)</div>'
      '<div class="small muted">Trained on 24 clean deduplicated months (Dec 2009 – Nov 2011): Deseasonalized trend Base(t) = £822,484 + £517.74·t, In-Sample R² = 97.66%, MAPE = 4.23%, RMSE = £39,508.</div>')
    s1, s2 = st.columns([1, 1])
    with s1:
        scenario = st.selectbox("Macro growth scenario",
                                ["Baseline Trend (+1.63% YoY)", "Optimistic Export Expansion (+8.0%)", "UK Retail Contraction (-6.0%)"])
    with s2:
        q4_shock = st.slider("Q4 holiday demand shock (%)", -20, 25, 0, 5)
    adj, tg, tl, tn, q4s, q4p = forecast_calc(scenario, q4_shock)
    f = st.columns(4)
    with f[0]: H(card("Projected 12M Gross Revenue", gbp(tg), "Dec 2011 (Est.) – Nov 2012", "#8b5cf6"))
    with f[1]: H(card("Expected Unchecked Leakage (7.59%)", "-" + gbp(tl), "If current cancellation rate persists", "#f43f5e", "#f43f5e"))
    with f[2]: H(card("Projected 12M Net Realized Sales", gbp(tn), "Baseline unmitigated net inflow", "#10b981"))
    with f[3]: H(card("Q4 Holiday Concentration (Sep–Dec)", f"{q4p:.2f}% ({gbp(q4s)})", "Peak month: Nov 2012 (£1.51M)", "#f59e0b"))
    fig = go.Figure()
    fig.add_scatter(x=FC_MONTHS, y=Y1_SERIES, name="Year 1 Actual (Dec 2009 – Nov 2010)", line=dict(color="#94a3b8", dash="dash", width=2))
    fig.add_scatter(x=FC_MONTHS, y=Y2_SERIES, name="Year 2 Actual Clean (Dec 2010 – Nov 2011)", line=dict(color="#3b82f6", width=3))
    fig.add_scatter(x=FC_MONTHS, y=adj, name="Stage 3 Forecast (Dec 2011 Est. – Nov 2012)", mode="lines+markers",
                    line=dict(color="#8b5cf6", width=4), fill="tozeroy", fillcolor="rgba(139,92,246,.12)")
    fig.update_layout(yaxis_tickprefix="£", yaxis_tickformat=".2s", hovermode="x unified")
    show(style_fig(fig, 380))

    st.write("")
    p1, p2 = st.columns([7, 5])
    with p1:
        H('<div class="kicker" style="color:#6366f1">Predictive Model #2: RFM Customer Segmentation &amp; Revenue at Risk</div>'
          '<div class="h3">6 Behavioral Customer Segments (5,878 Identified Accounts)</div>'
          '<div class="small muted">Segmenting by Recency, Frequency, and Monetary value exposes <b>652 "At-Risk High-Value" accounts</b> worth <b>£1,513,702</b> who haven\'t ordered in 121–365 days, plus <b>2,100 already-hibernating accounts</b> (£1.62M).</div>')
        fig = go.Figure(go.Bar(x=[r[0].split(" (")[0] for r in RFM], y=[r[2] for r in RFM], marker_color=[r[7] for r in RFM]))
        fig.update_layout(yaxis_tickprefix="£", yaxis_tickformat=".2s")
        show(style_fig(fig, 280))
        trs = [[f'<span class="chip" style="background:{r[7]}">{r[0]}</span>', f"{r[1]:,}", f"<b>{gbp(r[2])}</b>", f"{r[3]:.2f}%", gbp(r[4]), f"{r[6]:.0f} days"] for r in RFM]
        H(table(["RFM Segment", "Accounts", "Total Spend", "Rev Share", "Avg Spend", "Avg Recency"], trs, ["left"] + ["right"] * 5))
    with p2:
        H('<div class="kicker" style="color:#a78bfa">Interactive ML Risk Scorer • Empirical Y1→Y2 Cohort Model</div>'
          '<div class="h3">Customer Next-12M Churn Probability Calculator</div>'
          '<div class="small muted">Select a customer\'s current <b>Order Frequency</b> and <b>Recency</b> to predict their probability of churning in the next 12 months based on our 4,312-customer Year-1 to Year-2 transition matrix.</div>')
        freq_key = st.selectbox("1. Historical order frequency (invoices placed)", list(FREQ_RATES.keys()), index=2)
        rec_key = st.selectbox("2. Days since last purchase (recency)", list(REC_RATES.keys()), index=3)
        spend = st.number_input("3. Account annual spend (£)", min_value=100, max_value=200000, step=100, value=2320)
        prob = min(94.0, max(3.5, FREQ_RATES[freq_key] * 0.52 + REC_RATES[rec_key] * 0.48))
        at_risk = spend * prob / 100
        if prob >= 50:
            col_, act = "#f43f5e", "<b>High Churn Alert:</b> Send immediate 10% B2B restock credit + assign account manager phone check-in within 48 hours."
        elif prob >= 25:
            col_, act = "#f59e0b", "<b>Moderate Slipping Risk:</b> Trigger automated 60-day RFM catalogue reminder + free shipping threshold offer."
        else:
            col_, act = "#10b981", "<b>Healthy VIP Retention:</b> Enroll in Q4 early-allocation wholesale preview program to expand basket size."
        H(f"""
        <div class="card"><div style="display:flex;justify-content:space-between;align-items:center">
          <span class="small muted"><b>Predicted 12-Month Churn Probability:</b></span>
          <span style="font-size:1.5rem;font-weight:800;color:{col_}">{prob:.1f}%</span></div>
          <div class="progress" style="margin:8px 0"><div style="width:{prob:.1f}%;background:{col_}"></div></div>
          <div class="small" style="display:flex;justify-content:space-between"><span class="muted">Expected Annual Revenue at Risk:</span>
          <b style="color:#f43f5e">{gbp(at_risk, 2)}</b></div>
          <div class="small" style="margin-top:8px;padding-top:8px;border-top:1px solid var(--border);color:{col_}">{act}</div></div>
        <div class="small muted" style="margin-top:8px"><b>Key Predictive Insight:</b> Moving a 1-order buyer (61.7% churn) to their 3rd order (22.5% churn) slashes churn probability by <b>39.2 percentage points</b> and quadruples average annual spend (£352 → £1,438).</div>
        """)

# =============================================================================
# STAGE 4: PRESCRIPTIVE
# =============================================================================
with tabs[4]:
    banner("prescriptive")
    H('<div class="kicker" style="color:#059669">Interactive Prescriptive Optimization Simulator</div>'
      '<div class="h3">Adjust the 4 Operational Levers to Quantify Annual Profit Recovery</div>'
      '<div class="small muted">Each slider maps directly to an annualized leakage or churn pool verified in Stage 2 &amp; Stage 3.</div>')
    pb = st.columns(3)
    pb[0].button("Conservative", on_click=_apply_preset, args=("conservative",), use_container_width=True)
    pb[1].button("MBA Recommended", on_click=_apply_preset, args=("recommended",), use_container_width=True)
    pb[2].button("Max Turnaround", on_click=_apply_preset, args=("aggressive",), use_container_width=True)

    lv_col, out_col = st.columns([7, 5])
    with lv_col:
        st.slider("1. Pre-Shipment Deposit & Verification on Whale Orders (>£10,000) — % prevented", 0, 100, step=5, key="lv_whale")
        st.caption("Targets £122,975/yr annualized bulk order reversal pool (23843 Little Birdie & 23166 Ceramic Jar).")
        st.slider("2. ERP Dual-Approval & Mandatory Customer ID for Manual (M) & Fee Credits — % curbed", 0, 100, step=5, key="lv_erp")
        st.caption("Targets £399,370/yr annualized manual/fee adjustment pool (M Manual £423.5K, AMAZONFEE £294.8K) & guest leakage.")
        st.slider("3. Foam-Insert Packaging & Pre-Dispatch QC for Top 25 Fragile SKUs — % reduced", 0, 100, step=5, key="lv_pack")
        st.caption("Targets £241,362/yr annualized physical merchandise returns (22423 Regency Cakestand, 85123A T-Light Holder, 71477).")
        st.slider("4. Automated 60-Day B2B Restock Triggers & VIP At-Risk Win-Back — % retained", 0, 50, step=1, key="lv_churn")
        st.caption("Targets £756,851/yr annualized At-Risk High-Value customer pool (652 slipping accounts worth £1.51M over 2 yrs).")
    lv = {k_: st.session_state[f"lv_{k_}"] for k_ in LEVER_POOLS}
    P = presc_calc(lv)
    with lv_col:
        sv = P["saved"]
        H(f'<div class="small muted">Value per lever: Whale <b style="color:#10b981">+{gbp(sv["whale"])}</b> • ERP <b style="color:#10b981">+{gbp(sv["erp"])}</b> • '
          f'Packaging <b style="color:#10b981">+{gbp(sv["pack"])}</b> • Win-Back <b style="color:#10b981">+{gbp(sv["churn"])}</b> (per year)</div>')
    with out_col:
        H(f"""
        <div class="kicker" style="color:#64748b">Prescriptive Financial Impact (2012 Projection)</div>
        <div class="h3">Net Revenue Bridge: Baseline vs. Prescriptive Plan</div>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px">
          <div class="card" style="border-color:#10b981"><div class="small" style="color:#10b981;font-weight:600">Total Annual Value Recovered</div>
            <div class="big" style="color:#10b981">+{gbp(P['total'])} / yr</div>
            <div class="small" style="color:#10b981">Cuts cancellation loss by {P['leak_pct']:.1f}%</div></div>
          <div class="card" style="border-color:#3b82f6"><div class="small" style="color:#3b82f6;font-weight:600">Optimized 2012 Net Revenue</div>
            <div class="big">{gbp(P['opt_net'])}</div>
            <div class="small" style="color:#3b82f6">vs. {gbp(P['base_net'])} unmitigated</div></div>
        </div>
        """)
        fig = go.Figure(go.Bar(
            x=[round(sv["churn"]), round(sv["pack"]), round(sv["whale"]), round(sv["erp"])][::-1],
            y=["ERP Fee & Manual Controls", "60-Day RFM Churn Win-Back", "Fragile SKU Packaging QC", "Whale Order Escrow Gate"][::-1],
            orientation="h", marker_color=["#2563eb", "#8b5cf6", "#f59e0b", "#10b981"][::-1]))
        # reorder so the chart reads ERP, Churn, Packaging, Whale from the top
        fig.data[0].x = [round(sv["whale"]), round(sv["pack"]), round(sv["churn"]), round(sv["erp"])]
        fig.data[0].y = ["Whale Order Escrow Gate", "Fragile SKU Packaging QC", "60-Day RFM Churn Win-Back", "ERP Fee & Manual Controls"]
        fig.data[0].marker.color = ["#10b981", "#f59e0b", "#8b5cf6", "#2563eb"]
        fig.update_layout(xaxis_tickprefix="£", xaxis_tickformat=".2s")
        show(style_fig(fig, 250))
        H(f"""
        <div class="card" style="background:{T['head']};color:#fff;display:flex;justify-content:space-between;align-items:center">
          <div><b style="color:#6ee7b7">Estimated Implementation Cost: £85,000 / yr</b><br>
          <span class="small" style="color:#cbd5e1">ERP rules + protective packaging + automated CRM workflows</span></div>
          <div style="text-align:right"><div class="small" style="color:#94a3b8;font-weight:700">NET PROJECT ROI</div>
          <b style="color:#fff;font-size:1.1rem">{P['roi_x']:.1f}x ({round(P['roi_pct'])}% ROI)</b></div>
        </div>
        """)

    st.write("")
    H('<div class="kicker" style="color:#059669">Executive Decision Matrix</div>'
      '<div class="h3">What Should Be Done to Prevent Leakage &amp; Churn: 5 Concrete Prescriptions</div>')
    pri = lambda txt, c: f'<span class="chip" style="background:{c}">{txt}</span> '
    roadmap = [
        [pri("P1 • Immediate", "#f43f5e") + "<b>ERP Fee Segregation &amp; Dual Approval</b>",
         "<b>£798,741</b> (52.3% of all cancellations) came from manual <code>M</code> (£423.5K) &amp; <code>AMAZONFEE</code> (£294.8K) entries, plus <b>13.36%</b> guest cancellation rate.",
         "Prevents ~<b>£399K/yr</b> in unapproved manual write-offs and eliminates unauthenticated credit reversals in 2012.",
         "Separate marketplace fees into a dedicated GL expense account; require Finance CFO approval on any manual <code>M</code> credit &gt;£250; mandate <code>Customer ID</code> on all B2B checkouts.",
         f'<b style="color:#10b981">+{gbp(sv["erp"])} / yr</b>'],
        [pri("P2 • Immediate", "#f59e0b") + "<b>Whale Order Escrow Gate (&gt;£10K)</b>",
         "Two single-order reversals (<code>23843</code> Little Birdie <b>£168,470</b> &amp; <code>23166</code> Ceramic Jar <b>£77,480</b>) destroyed <b>£245,949</b> (16.1% of all losses).",
         "Eliminates massive Q4/Q1 inventory whipsaw and protects <b>£123K/yr</b> in custom bulk production runs.",
         "Enforce an automated ERP hold on orders &gt;£10,000 or &gt;5,000 units requiring a 25% non-refundable deposit and phone confirmation before picking/packing.",
         f'<b style="color:#10b981">+{gbp(sv["whale"])} / yr</b>'],
        [pri("P3 • 30 Days", "#8b5cf6") + "<b>60-Day RFM Win-Back &amp; 2nd-Order Trigger</b>",
         "<b>35.71%</b> (1,540) of Year-1 buyers churned in Year 2; 1-order buyers churn at <b>61.73%</b> vs. <b>22.52%</b> at 3–5 orders.",
         "Recovers revenue from <b>652 At-Risk High-Value accounts</b> (£1.51M historical spend; avg 219 days inactive).",
         'Send automated Day-30 "2nd-Order 10% Voucher" to all 1-time buyers; trigger Account Manager outreach at Day 60 of inactivity for top-20% accounts.',
         f'<b style="color:#10b981">+{gbp(sv["churn"])} / yr</b>'],
        [pri("P4 • 60 Days", "#3b82f6") + "<b>Fragile SKU Moulded-Foam Packaging</b>",
         "<b>£482,725</b> (10,832 events) lost to physical returns, led by fragile <code>22423</code> 3-Tier Cakestand (£16.7K, 341 returns) &amp; glass T-light holders.",
         "Prevents ~<b>£241K/yr</b> in damaged-in-transit replacements during peak Q4 carrier congestion.",
         "Upgrade top 25 fragile ceramic/glass SKUs to drop-tested double-wall cartons with custom foam dividers; renegotiate carrier SLA damage claims.",
         f'<b style="color:#10b981">+{gbp(sv["pack"])} / yr</b>'],
        [pri("P5 • 90 Days", "#14b8a6") + "<b>EU High-AOV B2B Portal &amp; Q1 Smoothing</b>",
         "<b>85.21%</b> UK reliance and <b>44.95%</b> Q4 holiday concentration create severe Q1 cash troughs (Feb drops to £524K).",
         "De-risks UK macro exposure by scaling Netherlands (AOV <b>£2,431</b>; 1.03% cancel) &amp; Germany (AOV <b>£547</b>; 3.08% cancel).",
         "Launch localized EUR wholesale portal with spring/summer garden &amp; wedding giftware bundles in Jan–Apr and bonded customs clearing for Norway/Spain.",
         '<b style="color:#3b82f6">+£310,000 / yr Growth</b>'],
    ]
    H(table(["Priority & Action Lever", "Diagnostic Problem Solved (Why?)", "Predictive Risk Mitigated (What Next?)",
             "Prescriptive Prevention Mechanism (How?)", "Target Annual Impact"], roadmap,
            ["left", "left", "left", "left", "right"]))

# =============================================================================
# SIDEBAR: EXPORT SUMMARY (placed last so it reflects current lever values)
# =============================================================================
_p = presc_calc({k_: st.session_state[f"lv_{k_}"] for k_ in LEVER_POOLS})
report = "\n".join([
    "=" * 80,
    "MBA COURSE PROJECT: INTRODUCTION TO BUSINESS ANALYTICS (IBA)",
    "4-STAGE ANALYTICS REPORT — UCI ONLINE RETAIL II (1,067,371 ROWS)",
    "=" * 80,
    "",
    "1. DESCRIPTIVE ANALYTICS (WHAT HAPPENED?):",
    "   - Gross Revenue (Dec 2009 - Dec 2011): £20,972,594.57 across 40,077 valid orders (AOV £523.31)",
    "   - Cancellation / Return Leakage: -£1,527,415.00 (7.28% of gross) across 11,685 C-invoices",
    "   - Net Realized Revenue: £19,445,179.57 across 5,878 identified customers and 4,917 SKUs",
    "   - Geographic Split: United Kingdom £17,870,977.78 (85.21%, AOV £489.15) vs. International £3,101,616.79 (14.79%, AOV £875.67)",
    "   - Seasonality & Cadence: 44.95% of volume in Q4 (Sep-Dec); peak on Thursdays and 10:00-15:00 B2B hours.",
    "",
    "2. DIAGNOSTIC ANALYTICS (WHY DID IT HAPPEN?):",
    "   - Bucket 1 (52.29% / £798,740.86): Non-merchandise ERP manual overrides (M: £423.5K) & Amazon fees (AMAZONFEE: £294.8K)",
    "   - Bucket 2 (31.60% / £482,724.90): Recurring physical transit damage in fragile ceramic/glass SKUs (22423 Regency Cakestand, 85123A)",
    "   - Bucket 3 (16.10% / £245,949.24): Two single-order bulk whale reversals (23843 Little Birdie £168.5K & 23166 Storage Jar £77.5K)",
    "   - Guest Checkout Blind Spot: 22.77% rows lack Customer ID; guest loss rate is 13.36% vs. 6.17% for registered members.",
    "   - Cohort Churn Trap: 35.71% (1,540 of 4,312) Year-1 buyers churned in Year 2; 1-time buyer churn is 61.73%.",
    "",
    "3. PREDICTIVE ANALYTICS (WHAT WILL HAPPEN NEXT?):",
    "   - Multiplicative Seasonal Forecast (R^2 = 97.66%, MAPE = 4.23%): Projects £10,063,954.56 gross sales over next 12 months.",
    "   - Unmitigated Leakage Forecast: -£763,707.50/yr expected cancellation loss if current operations persist.",
    "   - RFM Churn Risk Pool: 652 At-Risk High-Value customers (£1,513,702.38 historical spend) face imminent churn.",
    "",
    "4. PRESCRIPTIVE ANALYTICS (WHAT SHOULD BE DONE TO PREVENT IT?):",
    f"   - Active Simulator Settings: Whale Escrow={st.session_state['lv_whale']}%, ERP Governance={st.session_state['lv_erp']}%, "
    f"Packaging QC={st.session_state['lv_pack']}%, RFM Win-Back={st.session_state['lv_churn']}%",
    f"   - Total Annual Profit Recovery: +{gbp(_p['total'])} / yr",
    f"   - Optimized 2012 Net Revenue: {gbp(_p['opt_net'])} (Net ROI: {_p['roi_x']:.1f}x / {round(_p['roi_pct'])}%)",
    "=" * 80,
])
with st.sidebar:
    st.download_button("⬇️ Export Summary", report, file_name="MBA_IBA_4Stages_Retail_Analytics_Summary.txt",
                       mime="text/plain", use_container_width=True)
    st.caption("100% grounded in online_retail_II.xlsx")
