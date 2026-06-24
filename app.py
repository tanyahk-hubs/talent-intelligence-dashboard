import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from collections import Counter

st.set_page_config(
    page_title="Talent Intelligence | India AI/ML",
    page_icon="◉",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=DM+Sans:wght@300;400;500&display=swap');
html, body, .stApp { background-color: #F0F6FB !important; }
.block-container { padding: 1.5rem 2rem 3rem !important; }
h1, h2, h3 { font-family: 'DM Serif Display', serif !important; color: #1A2332 !important; }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    return pd.read_csv("india_ai_ml_jobs.csv")

df = load_data()

COLORS = ["#2C6EAB","#C8E64A","#7BB8E0","#3D5068","#A8BDD1"]
CITY_COLORS = {"Bangalore": "#2C6EAB", "Kolkata": "#C8E64A"}

LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="DM Sans", color="#6B84A0", size=12),
    title_font=dict(family="DM Sans", color="#1A2332", size=14, weight="bold"),
    xaxis=dict(gridcolor="#E4EFF8", linecolor="#D6E6F2"),
    yaxis=dict(gridcolor="#E4EFF8", linecolor="#D6E6F2"),
    margin=dict(t=45, b=30, l=10, r=10),
    legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color="#6B84A0", size=11)),
    hoverlabel=dict(bgcolor="#FAFCFE", font_color="#1A2332", bordercolor="#D6E6F2")
)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### Filters")
    city_filter   = st.multiselect("City",         df["city"].unique().tolist(),          default=df["city"].unique().tolist())
    role_filter   = st.multiselect("Role",         sorted(df["role"].unique().tolist()),  default=sorted(df["role"].unique().tolist()))
    sector_filter = st.multiselect("Sector",       sorted(df["sector"].unique().tolist()),default=sorted(df["sector"].unique().tolist()))
    exp_filter    = st.multiselect("Experience",   df["experience_band"].unique().tolist(),default=df["experience_band"].unique().tolist())
    work_filter   = st.multiselect("Work Mode",    df["work_mode"].unique().tolist(),     default=df["work_mode"].unique().tolist())
    st.markdown("---")
    st.caption("600 postings · 2024–2025 · Bangalore & Kolkata")
    st.caption("**Tanya Hembrom Koomar** · Talent Intelligence Project")

filtered = df[
    df["city"].isin(city_filter) &
    df["role"].isin(role_filter) &
    df["sector"].isin(sector_filter) &
    df["experience_band"].isin(exp_filter) &
    df["work_mode"].isin(work_filter)
]

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown(f"""
<div style="background:#C8DFF0;border-radius:20px;padding:2.5rem 3rem;margin-bottom:1.5rem;">
  <p style="font-size:0.7rem;font-weight:500;letter-spacing:0.14em;text-transform:uppercase;color:#3D5068;margin:0 0 0.5rem;">India · AI & ML · 2024–2025</p>
  <span style="background:#C8E64A;color:#1A2332;font-size:0.75rem;font-weight:500;padding:0.35rem 1rem;border-radius:100px;display:inline-block;margin-bottom:1.2rem;">Showing {len(filtered):,} of {len(df):,} postings</span>
  <h1 style="font-family:'DM Serif Display',serif;font-size:2.8rem;line-height:1.08;color:#1A2332;margin:0 0 0.7rem;">Startup <em style="color:#2C6EAB;">Talent</em> Intelligence</h1>
  <p style="font-size:0.95rem;color:#3D5068;font-weight:300;line-height:1.6;margin:0;">Mapping AI & ML hiring trends across Bangalore and Kolkata — skills, salaries, and where the market is moving.</p>
</div>
""", unsafe_allow_html=True)

# ── KPIs ──────────────────────────────────────────────────────────────────────
k1, k2, k3, k4, k5 = st.columns(5)
kpis = [
    (f"{len(filtered):,}", "Total Postings"),
    (str(filtered["company"].nunique()), "Companies Hiring"),
    (str(filtered["role"].nunique()), "Distinct Roles"),
    (f"₹{filtered['salary_lpa'].median():.0f}L", "Median Salary"),
    (f"{filtered['experience_years'].median():.1f} yrs", "Median Experience"),
]
for col, (val, lab) in zip([k1, k2, k3, k4, k5], kpis):
    with col:
        st.markdown(f"""
        <div style="background:#FAFCFE;border:1px solid #D6E6F2;border-radius:14px;padding:1rem 1.2rem;text-align:center;">
          <div style="font-family:'DM Serif Display',serif;font-size:1.8rem;color:#1A2332;line-height:1;margin-bottom:0.25rem;">{val}</div>
          <div style="font-size:0.65rem;font-weight:500;letter-spacing:0.1em;text-transform:uppercase;color:#A8BDD1;">{lab}</div>
        </div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── Section 1: Distribution ───────────────────────────────────────────────────
st.markdown("#### 📍 Market Distribution")
c1, c2 = st.columns(2)

with c1:
    city_c = filtered["city"].value_counts().reset_index()
    city_c.columns = ["city", "count"]
    fig = px.pie(city_c, values="count", names="city", title="Postings by City",
                 color_discrete_sequence=["#2C6EAB", "#C8E64A"], hole=0.55)
    fig.update_layout(**LAYOUT)
    st.plotly_chart(fig, use_container_width=True)

with c2:
    role_c = filtered["role"].value_counts().head(10).reset_index()
    role_c.columns = ["role", "count"]
    fig = px.bar(role_c, x="count", y="role", orientation="h", title="Top Roles by Volume",
                 color="count", color_continuous_scale=["#C8DFF0", "#2C6EAB"])
    fig.update_layout(**LAYOUT, yaxis_autorange="reversed")
    fig.update_coloraxes(showscale=False)
    st.plotly_chart(fig, use_container_width=True)

# ── Section 2: Skills ─────────────────────────────────────────────────────────
st.markdown("#### 🛠️ Skills in Demand")
all_skills = []
for s in filtered["skills"].dropna():
    all_skills.extend([x.strip() for x in s.split(",")])
sc = Counter(all_skills).most_common(16)
sdf = pd.DataFrame(sc, columns=["skill", "count"])

fig = px.bar(sdf, x="skill", y="count", title="Most In-Demand Skills",
             color="count", color_continuous_scale=["#C8DFF0", "#2C6EAB"])
fig.update_layout(**LAYOUT, xaxis_tickangle=-35)
fig.update_coloraxes(showscale=False)
st.plotly_chart(fig, use_container_width=True)

pills_html = " &nbsp; ".join([
    f'<span style="background:#E4EFF8;color:#2C6EAB;border:1px solid #C8DFF0;border-radius:100px;padding:0.2rem 0.8rem;font-size:0.75rem;font-weight:500;">#{s} ×{c}</span>'
    for s, c in sc[:12]
])
st.markdown(f"<div style='line-height:2.6;'>{pills_html}</div>", unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

# ── Section 3: Salary ─────────────────────────────────────────────────────────
st.markdown("#### 💰 Salary Intelligence")
c5, c6 = st.columns(2)

with c5:
    fig = px.box(filtered, x="salary_lpa", y="role", title="Salary Range by Role (LPA)",
                 color="city", color_discrete_map=CITY_COLORS, points=False)
    fig.update_layout(**LAYOUT, yaxis_autorange="reversed")
    st.plotly_chart(fig, use_container_width=True)

with c6:
    fig = px.scatter(filtered, x="experience_years", y="salary_lpa",
                     color="city", opacity=0.55, title="Experience vs Salary",
                     color_discrete_map=CITY_COLORS,
                     hover_data=["company", "role"])
    fig.update_layout(**LAYOUT)
    st.plotly_chart(fig, use_container_width=True)

# ── Section 4: Sector & Work Mode ─────────────────────────────────────────────
st.markdown("#### 🏢 Sector & Work Mode")
c7, c8 = st.columns(2)

with c7:
    sv = filtered.groupby(["sector", "city"]).size().reset_index(name="count")
    fig = px.bar(sv, x="sector", y="count", color="city", title="Postings by Sector",
                 color_discrete_map=CITY_COLORS, barmode="stack")
    fig.update_layout(**LAYOUT, xaxis_tickangle=-25)
    st.plotly_chart(fig, use_container_width=True)

with c8:
    wm = filtered.groupby(["work_mode", "city"]).size().reset_index(name="count")
    fig = px.bar(wm, x="work_mode", y="count", color="city", title="Work Mode Preference",
                 color_discrete_map=CITY_COLORS, barmode="group", text="count")
    fig.update_layout(**LAYOUT)
    fig.update_traces(textposition="outside", textfont_color="#1A2332")
    st.plotly_chart(fig, use_container_width=True)

# ── Section 5: Insights ───────────────────────────────────────────────────────
st.markdown("#### 💡 Recruiter Insights")

top_role   = filtered["role"].value_counts().idxmax() if len(filtered) else "—"
top_skill  = sc[0][0] if sc else "Python"
top_sector = filtered["sector"].value_counts().idxmax() if len(filtered) else "—"
blr_med    = filtered[filtered["city"] == "Bangalore"]["salary_lpa"].median()
kol_med    = filtered[filtered["city"] == "Kolkata"]["salary_lpa"].median()
hybrid_pct = round(len(filtered[filtered["work_mode"] == "Hybrid"]) / len(filtered) * 100) if len(filtered) else 0
entry_pct  = round(len(filtered[filtered["experience_band"] == "Entry Level (0-2 yrs)"]) / len(filtered) * 100) if len(filtered) else 0

i1, i2, i3 = st.columns(3)
card_style = "background:#FAFCFE;border:1px solid #D6E6F2;border-left:3px solid #2C6EAB;border-radius:12px;padding:1rem 1.1rem;margin-bottom:0.75rem;"
tag_style  = "font-size:0.65rem;font-weight:500;letter-spacing:0.1em;text-transform:uppercase;color:#2C6EAB;margin-bottom:0.3rem;"
txt_style  = "font-size:0.85rem;color:#3D5068;line-height:1.6;margin:0;"

with i1:
    st.markdown(f"""
    <div style="{card_style}"><div style="{tag_style}">Hottest Role</div>
    <p style="{txt_style}"><b style="color:#1A2332;">{top_role}</b> leads posting volume. Prioritise sourcing here.</p></div>
    <div style="{card_style}"><div style="{tag_style}">Entry-Level Demand</div>
    <p style="{txt_style}"><b style="color:#1A2332;">{entry_pct}%</b> of postings target 0–2 year candidates.</p></div>
    """, unsafe_allow_html=True)

with i2:
    st.markdown(f"""
    <div style="{card_style}"><div style="{tag_style}">Salary Gap</div>
    <p style="{txt_style}">Bangalore <b style="color:#1A2332;">₹{blr_med:.0f}L</b> vs Kolkata <b style="color:#1A2332;">₹{kol_med:.0f}L</b> — a ₹{abs(blr_med - kol_med):.0f}L gap. Key lever when pitching Kolkata roles.</p></div>
    <div style="{card_style}"><div style="{tag_style}">Must-Have Skill</div>
    <p style="{txt_style}"><b style="color:#1A2332;">{top_skill}</b> appears in more postings than any other. Candidates without it face heavy drop-off.</p></div>
    """, unsafe_allow_html=True)

with i3:
    st.markdown(f"""
    <div style="{card_style}"><div style="{tag_style}">Leading Sector</div>
    <p style="{txt_style}"><b style="color:#1A2332;">{top_sector}</b> drives most AI/ML hiring. Target this vertical first.</p></div>
    <div style="{card_style}"><div style="{tag_style}">Work Mode</div>
    <p style="{txt_style}"><b style="color:#1A2332;">{hybrid_pct}%</b> of roles are hybrid. Lead with flexibility when engaging passive candidates.</p></div>
    """, unsafe_allow_html=True)

# ── Section 6: Top Companies ──────────────────────────────────────────────────
st.markdown("#### 🏭 Top Hiring Companies")
c9, c10 = st.columns(2)

for col, city_name, color in zip([c9, c10], ["Bangalore", "Kolkata"], ["#2C6EAB", "#7BB8E0"]):
    with col:
        top_co = filtered[filtered["city"] == city_name]["company"].value_counts().head(10).reset_index()
        top_co.columns = ["company", "count"]
        fig = px.bar(top_co, x="count", y="company", orientation="h",
                     title=f"Top Companies — {city_name}",
                     color_discrete_sequence=[color])
        fig.update_layout(**LAYOUT, yaxis_autorange="reversed")
        st.plotly_chart(fig, use_container_width=True)

st.markdown("""
<div style="text-align:center;padding:2rem 0 1rem;color:#A8BDD1;font-size:0.78rem;">
Talent Intelligence Dashboard · India AI/ML · 2024–2025 · Tanya Hembrom Koomar
</div>
""", unsafe_allow_html=True)