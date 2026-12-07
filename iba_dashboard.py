"""Online Retail II: A 4-Stage Sales Story (IBA course project).

Run with:  streamlit run app.py
All figures are copied from the project's HTML report; no dataset file is needed.
"""
import altair as alt
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Online Retail II: A Sales Story", page_icon="🧾", layout="wide")

BLUE, TEAL, ROSE, AMBER, GREY = "#2563eb", "#0d9488", "#e11d48", "#d97706", "#94a3b8"


def table(columns, rows):
    st.dataframe(pd.DataFrame(rows, columns=columns), hide_index=True, width="stretch")


def thought(title, text):
    st.info(f"**💡 My thought process: {title}**\n\n{text}")


# ---------------------------------------------------------------- data
# month, gross, net, cancel amount, cancel %, cancel invoices, sales invoices, note
MONTHS = pd.DataFrame([
    ("2009-12", 801102.97, 781541.69, 19561.28, 2.44, 379, 1666, "First recorded holiday month."),
    ("2010-01", 613850.81, 606385.18, 7465.63, 1.22, 241, 1049, "Post-holiday winter reset."),
    ("2010-02", 539744.68, 527160.29, 12584.39, 2.33, 219, 1189, "Quiet late-winter month."),
    ("2010-03", 764333.85, 754676.65, 9657.20, 1.26, 351, 1647, "Spring restocking rebound."),
    ("2010-04", 648993.82, 638968.56, 10025.26, 1.54, 263, 1435, "Baseline for the April 2011 bridge (avg invoice 452.26)."),
    ("2010-05", 645645.39, 608351.25, 37294.14, 5.78, 387, 1484, "Moderate spring demand, 5.78% cancellation share."),
    ("2010-06", 699316.02, 672935.41, 26380.61, 3.77, 319, 1612, "Mid-year summer trading."),
    ("2010-07", 634896.99, 617764.26, 17132.73, 2.70, 314, 1507, "Steady summer volume."),
    ("2010-08", 676060.72, 663642.07, 12418.65, 1.84, 242, 1402, "Late summer prelude before the autumn surge."),
    ("2010-09", 871878.34, 844100.37, 27777.97, 3.19, 319, 1789, "Autumn gift and holiday stocking begins."),
    ("2010-10", 1098017.67, 1072467.65, 25550.02, 2.33, 406, 2244, "First 1M+ net sales month of 2010."),
    ("2010-11", 1435680.12, 1400559.24, 35120.88, 2.45, 544, 2719, "2010 annual peak."),
    ("2010-12", 777931.77, 760323.91, 17607.86, 2.26, 301, 1550, "Records run through Dec 23, 2010."),
    ("2011-01", 671933.19, 580406.89, 91526.30, 13.62, 247, 1081, "Includes 74,215 storage jars cancelled 16 minutes later."),
    ("2011-02", 508886.20, 500510.33, 8375.87, 1.65, 191, 1093, "Quiet winter trough."),
    ("2011-03", 691257.61, 680582.31, 10675.30, 1.54, 281, 1440, "Spring recovery."),
    ("2011-04", 516218.12, 482901.21, 33316.91, 6.45, 220, 1235, "Weakest complete month (-156,067.35 net vs April 2010)."),
    ("2011-05", 741177.41, 732229.18, 8948.23, 1.21, 267, 1668, "Strong bounce (+123,877.93 net over May 2010)."),
    ("2011-06", 738601.87, 724841.03, 13760.84, 1.86, 299, 1525, "Beat June 2010 by 51,905.62 net."),
    ("2011-07", 689191.91, 677797.70, 11394.21, 1.65, 235, 1452, "Beat July 2010 by 60,033.44 net."),
    ("2011-08", 725371.00, 702448.98, 22922.02, 3.16, 239, 1339, "Beat August 2010 by 38,806.91 net."),
    ("2011-09", 1030347.86, 1013303.18, 17044.68, 1.65, 299, 1818, "Crossed 1M net a month earlier than in 2010."),
    ("2011-10", 1106542.32, 1062557.66, 43984.66, 3.97, 308, 2005, "Second 1M+ net month in a row."),
    ("2011-11", 1457333.03, 1432322.49, 25010.54, 1.72, 396, 2751, "25-month peak."),
    ("2011-12", 615335.77, 441209.01, 174126.76, 28.30, 137, 816, "Incomplete (stops Dec 9, 12:50) and includes the 168,469.60 Little Birdie reversal."),
], columns=["month", "gross", "net", "cancel_amt", "cancel_pct", "cancel_inv", "sales_inv", "note"])


# ---------------------------------------------------------------- header
st.caption("Introduction to Business Analytics (IBA) • Dec 2009 – Dec 2011 • 1,044,848 deduplicated rows")
st.title("Walking Through 1 Million Store Receipts")
st.markdown(
    "**Professor, here is how I approached this dataset.** An online giftware store hands us "
    "**1,067,371 invoice lines**. Summing the raw columns tricks us three times: **22,523 duplicate rows**, "
    "**two mega-orders worth 245,653.20** cancelled minutes after being placed, and a 2011 that looks like a "
    "slump only because the file stops on **December 9**. All money is in workbook price units "
    "(the file states no currency)."
)

prep, desc, diag, pred, pres = st.tabs(
    ["0. Cleaning", "1. Descriptive", "2. Diagnostic", "3. Predictive", "4. Prescriptive"])

# ---------------------------------------------------------------- 0. cleaning
with prep:
    st.header("Opening the box of 1,067,371 receipts")
    thought("why I didn't delete every messy row",
            "**235,287 rows (22.04%)** have no customer ID. Dropping them would erase over a fifth of the "
            "rows, so they stay in storewide totals and are excluded only from customer grouping.")
    c = st.columns(4)
    c[0].metric("Original rows", "1,067,371")
    c[1].metric("Cross-sheet duplicates removed", "22,523")
    c[2].metric("Clean analysis rows", "1,044,848")
    c[3].metric("No customer ID", "235,287")

    st.subheader("Sensitivity check: within-sheet repeats")
    rule = st.radio("Repeat-row rule", ["Keep every row (default)", "Keep 1 copy only", "Show difference"], horizontal=True)
    values = {
        "Keep every row (default)": ("1,044,848", "19,699,649.44", "18,979,986.50"),
        "Keep 1 copy only": ("1,033,036", "19,642,556.62", "18,926,124.05"),
        "Show difference": ("11,812", "57,092.82", "53,862.45"),
    }[rule]
    for col, label, value in zip(st.columns(3), ["Rows counted", "Gross merchandise", "Net merchandise"], values):
        col.metric(label, value)
    st.success("Dropping all 11,812 repeats shifts net merchandise by only 0.28%.")

    st.subheader("Product lines vs. accounting and postage codes")
    table(["Category", "Example codes", "Rows", "Signed amount"], [
        ("Merchandise (product or unclassified)", "85123A, 22423", "1,038,903", "18,979,986.50"),
        ("Postage or carriage", "POST, DOT, C2", "3,886", "434,685.51"),
        ("Manual adjustment", "M", "1,403", "-82,935.57"),
        ("Discount", "D", "173", "-12,879.63"),
        ("Samples", "S, SAMPLES", "103", "-6,000.85"),
        ("Gift voucher", "GIFT_0001_*", "100", "1,686.61"),
        ("Bank charge", "BANK CHARGES", "100", "-35,482.25"),
        ("Accounting adjustment", "ADJUST, ADJUST2", "70", "7,566.29"),
        ("Marketplace fee", "AMAZONFEE", "36", "-221,520.50"),
        ("Inventory / catalog adjustment", "ADJUSTMENT, EBAY", "35", "0.00"),
        ("Test record", "TEST001, TEST002", "17", "203.50"),
        ("Commission", "CRUK", "16", "-7,933.43"),
        ("Bad debt adjustment", "B", "6", "-147,614.08"),
    ])
    st.caption("Gross = positive-quantity product lines. Net = gross minus cancellation (C-prefix) lines (-719,662.94).")

# ---------------------------------------------------------------- 1. descriptive
with desc:
    st.header("What happened across the 25 months?")
    thought("why gross AND net",
            "Cancellations hit **13.62%** of gross in January 2011 and **28.30%** in December 2011, driven by "
            "two huge orders cancelled within 16 minutes. **Net sales** is the honest compass.")

    view = st.radio("Chart view", ["Gross vs. Net", "Net only", "Cancellation %"], horizontal=True)
    x = alt.X("month:N", title=None)
    if view == "Cancellation %":
        chart = alt.Chart(MONTHS).mark_line(point=True, color=ROSE).encode(
            x=x, y=alt.Y("cancel_pct:Q", title="Cancellations, % of gross"), tooltip=["month", "cancel_pct", "cancel_amt"])
    else:
        keys = ["gross", "net"] if view == "Gross vs. Net" else ["net"]
        long = MONTHS.melt("month", keys, "measure", "amount")
        chart = alt.Chart(long).mark_bar().encode(
            x=x, xOffset="measure:N", y=alt.Y("amount:Q", title="Price units"),
            color=alt.Color("measure:N", scale=alt.Scale(domain=["gross", "net"], range=[GREY, BLUE]), title=None),
            tooltip=["month", "measure", alt.Tooltip("amount:Q", format=",.2f")])
    st.altair_chart(chart.properties(height=340), width="stretch")

    month = st.selectbox("Inspect a month", MONTHS["month"], index=23)
    m = MONTHS.set_index("month").loc[month]
    c = st.columns(4)
    c[0].metric("Gross", f"{m.gross:,.2f}")
    c[1].metric("Net", f"{m.net:,.2f}")
    c[2].metric(f"Cancelled ({m.cancel_pct:.2f}%)", f"{m.cancel_amt:,.2f}")
    c[3].metric(f"Sales invoices ({m.cancel_inv} cancel)", f"{m.sales_inv:,}")
    st.caption(m.note)

    st.subheader("The two 15-minute mega-orders")
    table(["Date & time", "Invoice", "Product", "Quantity", "Unit price", "Line amount", "What happened"], [
        ("2011-01-18 10:01", "541431", "23166 Medium ceramic top storage jar", "74,215", "1.04", "+77,183.60", "Order by customer 12346"),
        ("2011-01-18 10:17", "C541433", "23166 Medium ceramic top storage jar", "-74,215", "1.04", "-77,183.60", "Reversed 16 minutes later"),
        ("2011-12-09 09:15", "581483", "23843 Paper craft, little birdie", "80,995", "2.08", "+168,469.60", "Order by customer 16446"),
        ("2011-12-09 09:27", "C581484", "23843 Paper craft, little birdie", "-80,995", "2.08", "-168,469.60", "Reversed 12 minutes later"),
    ])

    left, right = st.columns(2)
    with left:
        st.subheader("Top 5 products (gross)")
        table(["Product", "Gross", "Net"], [
            ("22423 Regency cakestand 3 tier", "331,084.27", "314,513.47"),
            ("85123A White hanging heart T-light holder", "261,509.93", "252,122.83"),
            ("85099B Jumbo bag red retrospot", "182,999.67", "180,830.85"),
            ("23843 Paper craft, little birdie ⚠️", "168,469.60", "0.00"),
            ("47566 Party bunting", "148,395.98", "147,157.43"),
        ])
    with right:
        st.subheader("Top 5 countries (gross)")
        table(["Country", "Gross", "Share", "Sales invoices"], [
            ("United Kingdom", "16,855,040.94", "85.56%", "36,184"),
            ("EIRE (Ireland)", "623,788.35", "3.17%", "581"),
            ("Netherlands", "549,775.06", "2.79%", "216"),
            ("Germany", "383,847.67", "1.95%", "753"),
            ("France", "311,280.88", "1.58%", "598"),
        ])

# ---------------------------------------------------------------- 2. diagnostic
with diag:
    st.header("Why the autumn surge and the April 2011 dip?")
    thought("facts vs. guesswork",
            "A popular theory said big buyers cancelled April orders to wait for a discount. "
            "I tested it against what those same customers paid next time.")

    st.subheader("Mystery 1: did 2011 actually shrink?")
    window = st.radio("Comparison window", ["Jan 1 – Dec 9", "Jan – Nov", "Nov vs. Nov"], horizontal=True)
    a, b, pct, diff = {
        "Jan 1 – Dec 9": ("8,809,374.44", "9,031,109.97", "+2.52%", "+221,735.53"),
        "Jan – Nov": ("8,407,010.93", "8,589,900.96", "+2.18%", "+182,890.03"),
        "Nov vs. Nov": ("1,400,559.24", "1,432,322.49", "+2.27%", "+31,763.25"),
    }[window]
    c = st.columns(3)
    c[0].metric("2010 net sales", a)
    c[1].metric("2011 net sales", b, pct)
    c[2].metric("Difference", diff)
    st.caption("On equal date windows 2011 grew. The apparent slump comes from the missing December days.")

    st.subheader("Seasonal clue: top October → November product jumps")
    table(["Year", "Product", "Net increase"], [
        ("2010", "Paper chain kit 50's Christmas", "+19,893.89"),
        ("2010", "Rotating silver angels T-light holder", "+16,802.86"),
        ("2010", "Paper chain kit vintage Christmas", "+7,267.65"),
        ("2011", "Rabbit night light", "+22,299.85"),
        ("2011", "Paper chain kit 50's Christmas", "+18,953.65"),
        ("2011", "White hanging heart T-light holder", "+9,513.98"),
    ])

    st.subheader("Mystery 2: April 2010 → April 2011 bridge")
    steps = pd.DataFrame([
        ("April 2010 net", 400000, 638968.56, "638,969", BLUE),
        ("Fewer orders", 548516.46, 638968.56, "-90,452", ROSE),
        ("Smaller invoices", 506192.86, 548516.46, "-42,324", ROSE),
        ("More cancellations", 482901.21, 506192.86, "-23,292", AMBER),
        ("April 2011 net", 400000, 482901.21, "482,901", TEAL),
    ], columns=["step", "low", "high", "label", "color"])
    base = alt.Chart(steps).encode(x=alt.X("step:N", sort=None, title=None, axis=alt.Axis(labelAngle=0)))
    bars = base.mark_bar().encode(
        y=alt.Y("low:Q", scale=alt.Scale(domain=[400000, 680000]), title="Price units (axis starts at 400k)"),
        y2="high:Q", color=alt.Color("color:N", scale=None))
    labels = base.mark_text(dy=-8, fontWeight="bold", color=GREY).encode(y="high:Q", text="label:N")
    st.altair_chart((bars + labels).properties(height=320), width="stretch")
    table(["Component", "Amount", "Share of drop"], [
        ("Fewer sales invoices (1,235 vs. 1,435)", "-90,452.10", "57.96%"),
        ("Smaller average invoice (417.99 vs. 452.26)", "-42,323.60", "27.12%"),
        ("More cancellations (6.45% vs. 1.54%)", "-23,291.65", "14.92%"),
        ("Total net change", "-156,067.35", "100.00%"),
    ])

    st.subheader("Mystery 3: did big buyers cancel to get a discount later?")
    st.markdown("Of **181** April cancellers with earlier purchases, **67 (37.0%)** were top-10% spenders. "
                "Then I matched **235 cancelled lines** later rebought by the same customer:")
    for col, label, value in zip(st.columns(3), ["Same price", "Lower price", "Higher price"],
                                 ["213 (90.6%)", "13 (5.5%)", "9 (3.8%)"]):
        col.metric(label, value)
    st.warning("The receipts do **not support** the discount-waiting theory. The workbook records no stockouts, "
               "holidays, marketing or customer type, so the cause of April's dip stays unresolved.")

# ---------------------------------------------------------------- 3. predictive
with pred:
    st.header("What might happen next?")
    thought("race two simple rules first",
            "I back-tested simple rules on months where the answer is known and kept the one with the smallest miss.")

    st.subheader("Test 1: monthly rules, Feb – Nov 2011")
    net = MONTHS.set_index("month")["net"]
    months_2011 = [f"2011-{i:02d}" for i in range(2, 12)]
    bt = pd.DataFrame({
        "month": months_2011,
        "Actual": [net[k] for k in months_2011],
        "Same month last year": [net[k.replace("2011", "2010")] for k in months_2011],
        "Previous month": [net.shift(1)[k] for k in months_2011],
    })
    names = ["Actual", "Same month last year", "Previous month"]
    st.altair_chart(alt.Chart(bt.melt("month", names, "series", "amount")).mark_line(point=True).encode(
        x=alt.X("month:N", title=None), y=alt.Y("amount:Q", title="Net sales"),
        color=alt.Color("series:N", scale=alt.Scale(domain=names, range=[BLUE, TEAL, ROSE]),
                        legend=alt.Legend(orient="top", title=None)),
        tooltip=["month", "series", alt.Tooltip("amount:Q", format=",.2f")],
    ).properties(height=320), width="stretch")
    results = []
    for rule_name in names[1:]:
        err = (bt[rule_name] - bt["Actual"]).abs()
        results.append((rule_name, f"{err.mean():,.2f}", f"{err.sum() / bt['Actual'].sum():.2%}"))
    table(["Rule", "Average absolute miss", "Total miss, % of actual"], results)

    st.subheader("Test 2: daily weekday rules, Nov 12 – Dec 9, 2011")
    table(["Rule", "Average daily miss", "Total miss %"], [
        ("Average for this weekday over prior 56 days", "11,248.68", "23.90%"),
        ("Same weekday last week", "11,706.66", "24.88%"),
    ])

    st.subheader("Forecast")
    c = st.columns(4)
    c[0].metric("Dec 1–9 actual", "441,209.01")
    c[1].metric("Dec 10–31 forecast", "942,410.32")
    c[2].metric("Full December 2011", "1,383,619.33")
    c[3].metric("January 2012", "580,406.89")
    st.warning("Treat 1.38M as an upper-bound baseline: Christmas shipping cutoffs and year-end closures "
               "can make late December much lower than the recent weekday average.")

# ---------------------------------------------------------------- 4. prescriptive
with pres:
    st.header("What should the business test next?")
    thought("plain-English customer groups",
            "I split **5,852 identified customers** by how many months they ordered in and whether they are "
            "in the top 10% of spenders (cutoff **5,393.08**).")

    segments = {
        "Regular repeat buyer": ("3+ months, below cutoff", "2,451", "41.88%", "1,623.86",
            "Early-access previews of new seasonal lines and bundle suggestions to lift invoice size."),
        "Single-month buyer": ("1 month, below cutoff", "1,750", "29.90%", "239.44",
            "A 30-day welcome message featuring repeat staples, against a no-message holdout."),
        "Occasional repeat buyer": ("2 months, below cutoff", "1,065", "18.20%", "560.14",
            "A restock reminder just before the September–November ramp."),
        "High-spend repeat buyer": ("2+ months, at or above cutoff", "578", "9.88%", "9,243.88",
            "A limited off-season volume discount against a randomized no-offer control, with a margin floor."),
        "High-spend single-month": ("1 month, at or above cutoff", "8", "0.14%", "10,636.84",
            "A direct check-in call to learn whether these were one-off events or lost accounts."),
    }
    table(["Group", "Rule", "Customers", "Share", "Median spend"], [(k, *v[:4]) for k, v in segments.items()])
    chosen = st.selectbox("Pick a group to see its pilot test", list(segments), index=3)
    st.success(f"**Recommended pilot:** {segments[chosen][4]}")

    st.subheader("Top 5 non-UK markets")
    table(["Country", "Gross sales", "Sales invoices", "Identified buyers", "Export share"], [
        ("EIRE (Ireland)", "623,788.35", "581", "3", "21.93%"),
        ("Netherlands", "549,775.06", "216", "22", "19.33%"),
        ("Germany", "383,847.67", "753", "107", "13.49%"),
        ("France", "311,280.88", "598", "93", "10.94%"),
        ("Australia", "167,867.51", "89", "15", "5.90%"),
    ])
    st.caption("Germany and France have broad customer bases; EIRE depends on only 3 identified IDs.")

    st.subheader("Pilot simulator")
    left, right = st.columns(2)
    with left:
        nudge = st.slider("Single-month buyers converting to a 2nd order (%)", 2, 20, 8)
        occ = st.slider("Occasional buyers placing an extra order (%)", 2, 25, 12)
        vip = st.slider("Extra spend from 289 high-spend test buyers (%)", 0, 15, 6)
        margin = st.slider("Assumed gross margin (%)", 15, 50, 30, step=5)
    single_lift = 1750 * nudge / 100 * 239.44
    occ_lift = 1065 * occ / 100 * (560.14 / 2)
    vip_lift = 289 * 9243.88 * vip / 100
    total = single_lift + occ_lift + vip_lift
    with right:
        st.metric("Single-month welcome pilot", f"+{single_lift:,.2f}")
        st.metric("Occasional reminder pilot", f"+{occ_lift:,.2f}")
        st.metric("High-spend off-season pilot", f"+{vip_lift:,.2f}")
        st.metric("Total incremental sales", f"+{total:,.2f}")
        st.metric("Margin on that lift", f"+{total * margin / 100:,.2f}")
    st.caption("Illustrative what-if using segment median spend. Margin does not subtract discount or campaign costs.")

    st.subheader("My 6 recommendations")
    for title, body in [
        ("Monitor fairly on equal date windows", "Track net sales, invoices, order size, repeat rate and cancellations on matched dates."),
        ("Target by customer group with holdout controls", "Welcome message, second-order reminder, and a margin-protected off-season discount."),
        ("Log why invoices are cancelled", "A mandatory reason: entry error, out of stock, damage, or change of mind."),
        ("Collect the missing evidence", "Promo history, stock events, campaigns, delivery cost, margin, cancel reason, customer type."),
        ("Pilot in 1–2 proven overseas markets", "Start with Germany, France or the Netherlands and check shipping cost and net profit."),
        ("Test non-Christmas ranges in small batches", "Try Halloween, Easter and spring party lines before large inventory commitments."),
    ]:
        with st.expander(title):
            st.write(body)

st.divider()
st.caption("Prepared for Introduction to Business Analytics (IBA) • Based on online_retail_II.xlsx and online_retail_II_analysis.ipynb")
