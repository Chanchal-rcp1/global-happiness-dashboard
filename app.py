import streamlit as st
import pandas as pd
import plotly.express as px

# =====================================
# PAGE CONFIGURATION
# =====================================
st.set_page_config(
    page_title="🌍 Global Happiness & Well-being Report",
    page_icon="🌍",
    layout="wide"
)

# =====================================
# LOAD DATASET
# =====================================
@st.cache_data
def load_data():
    return pd.read_csv("data/cleaned_world_happiness.csv")

df = load_data()

# =====================================
# HEADER
# =====================================
st.title("🌍 Global Happiness & Well-being Report")
st.markdown(
    """
Analyze the **World Happiness Report 2015** using interactive charts,
country search, region filters and data visualizations.
"""
)

st.markdown("---")

# =====================================
# SIDEBAR
# =====================================
st.sidebar.title("🎛 Dashboard Filters")

# Region Filter
region = st.sidebar.selectbox(
    "🌎 Select Region",
    ["All"] + sorted(df["Region"].unique())
)

# Country Search
country = st.sidebar.selectbox(
    "🔍 Search Country",
    ["All"] + sorted(df["Country"].unique())
)

# =====================================
# APPLY FILTERS
# =====================================
filtered_df = df.copy()

if region != "All":
    filtered_df = filtered_df[
        filtered_df["Region"] == region
    ]

if country != "All":
    filtered_df = filtered_df[
        filtered_df["Country"] == country
    ]

# =====================================
# KPI CARDS
# =====================================
st.subheader("📊 Dashboard Overview")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric(
        "🌍 Countries",
        filtered_df["Country"].nunique()
    )

with col2:
    st.metric(
        "🌎 Regions",
        filtered_df["Region"].nunique()
    )

with col3:
    st.metric(
        "😊 Avg Happiness",
        round(filtered_df["Happiness Score"].mean(), 2)
    )

with col4:
    happiest = filtered_df.loc[
        filtered_df["Happiness Score"].idxmax()
    ]
    st.metric(
        "🏆 Happiest",
        happiest["Country"]
    )

with col5:
    lowest = filtered_df.loc[
        filtered_df["Happiness Score"].idxmin()
    ]
    st.metric(
        "😔 Lowest",
        lowest["Country"]
    )

st.markdown("---")

# =====================================
# COUNTRY DETAILS
# =====================================
if country != "All":

    details = filtered_df.iloc[0]

    st.subheader(f"📍 Country Details : {country}")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.info(
            f"""
**Region**

{details['Region']}
"""
        )

        st.success(
            f"""
**Happiness Rank**

{int(details['Happiness Rank'])}
"""
        )

    with c2:
        st.info(
            f"""
**Happiness Score**

{details['Happiness Score']:.2f}
"""
        )

        st.success(
            f"""
**GDP Per Capita**

{details['Economy (GDP per Capita)']:.2f}
"""
        )

    with c3:
        st.info(
            f"""
**Life Expectancy**

{details['Health (Life Expectancy)']:.2f}
"""
        )

        st.success(
            f"""
**Freedom**

{details['Freedom']:.2f}
"""
        )

    st.markdown("---")

# =====================================
# DOWNLOAD DATA
# =====================================
st.sidebar.download_button(
    label="📥 Download Filtered Data",
    data=filtered_df.to_csv(index=False),
    file_name="filtered_happiness_data.csv",
    mime="text/csv"
)

# =====================================
# DATASET PREVIEW
# =====================================
st.subheader("📄 Dataset Preview")

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

st.markdown("---")

# =====================================
# NEXT:
# =====================================

# =====================================
# PLOTLY CHARTS
# =====================================

import plotly.express as px

tab1, tab2, tab3 = st.tabs(
    ["📊 Rankings", "📈 Relationships", "📉 Distribution"]
)

# ======================================================
# TAB 1
# ======================================================

with tab1:

    col1, col2 = st.columns(2)

    # -----------------------------
    # Top 10 Happiest Countries
    # -----------------------------
    with col1:

        st.subheader("🏆 Top 10 Happiest Countries")

        top10 = filtered_df.nlargest(10, "Happiness Score")

        fig = px.bar(
            top10,
            x="Country",
            y="Happiness Score",
            color="Happiness Score",
            text="Happiness Score",
            title="Top 10 Happiest Countries"
        )

        fig.update_layout(
            xaxis_title="Country",
            yaxis_title="Happiness Score"
        )

        st.plotly_chart(fig, use_container_width=True)

    # -----------------------------
    # Bottom 10 Countries
    # -----------------------------
    with col2:

        st.subheader("📉 Bottom 10 Countries")

        bottom10 = filtered_df.nsmallest(10, "Happiness Score")

        fig = px.bar(
            bottom10,
            x="Country",
            y="Happiness Score",
            color="Happiness Score",
            text="Happiness Score",
            title="Bottom 10 Countries"
        )

        fig.update_layout(
            xaxis_title="Country",
            yaxis_title="Happiness Score"
        )

        st.plotly_chart(fig, use_container_width=True)

# ======================================================
# TAB 2
# ======================================================

with tab2:

    st.subheader("💰 GDP vs Happiness")

    fig = px.scatter(
        filtered_df,
        x="Economy (GDP per Capita)",
        y="Happiness Score",
        color="Region",
        hover_name="Country",
        size="Happiness Score",
        title="GDP vs Happiness Score"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    st.subheader("❤️ Health vs Happiness")

    fig = px.scatter(
        filtered_df,
        x="Health (Life Expectancy)",
        y="Happiness Score",
        color="Region",
        hover_name="Country",
        size="Happiness Score",
        title="Health vs Happiness"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    st.subheader("🕊 Freedom vs Happiness")

    fig = px.scatter(
        filtered_df,
        x="Freedom",
        y="Happiness Score",
        color="Region",
        hover_name="Country",
        size="Happiness Score",
        title="Freedom vs Happiness"
    )

    st.plotly_chart(fig, use_container_width=True)

# ======================================================
# TAB 3
# ======================================================

with tab3:

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("📈 Happiness Score Distribution")

        fig = px.histogram(
            filtered_df,
            x="Happiness Score",
            nbins=20,
            color_discrete_sequence=["green"]
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        st.subheader("📦 Happiness Score Box Plot")

        fig = px.box(
            filtered_df,
            y="Happiness Score",
            color_discrete_sequence=["orange"]
        )

        st.plotly_chart(fig, use_container_width=True)

# =====================================
# PART 3
# WORLD MAP + REGION ANALYSIS
# =====================================

st.markdown("---")
st.header("🌍 Global Happiness Insights")

tab4, tab5, tab6 = st.tabs(
    ["🗺 World Map", "🌎 Region Analysis", "🔥 Correlation Heatmap"]
)

# =====================================================
# TAB 4 : WORLD MAP
# =====================================================

with tab4:

    st.subheader("🌍 World Happiness Map")

    fig = px.choropleth(
        filtered_df,
        locations="Country",
        locationmode="country names",
        color="Happiness Score",
        hover_name="Country",
        color_continuous_scale="Viridis",
        title="Global Happiness Score"
    )

    fig.update_layout(height=650)

    st.plotly_chart(fig, use_container_width=True)


# =====================================================
# TAB 5 : REGION ANALYSIS
# =====================================================

with tab5:

    region_avg = (
        filtered_df.groupby("Region")["Happiness Score"]
        .mean()
        .reset_index()
        .sort_values(
            by="Happiness Score",
            ascending=False
        )
    )

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("🌎 Average Happiness by Region")

        fig = px.bar(
            region_avg,
            x="Region",
            y="Happiness Score",
            color="Happiness Score",
            text_auto=".2f"
        )

        fig.update_layout(
            xaxis_tickangle=-45,
            height=500
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        st.subheader("🥧 Region Distribution")

        region_count = (
            filtered_df["Region"]
            .value_counts()
            .reset_index()
        )

        region_count.columns = ["Region", "Countries"]

        fig = px.pie(
            region_count,
            names="Region",
            values="Countries",
            hole=0.4
        )

        fig.update_layout(height=500)

        st.plotly_chart(fig, use_container_width=True)


# =====================================================
# TAB 6 : HEATMAP
# =====================================================

with tab6:

    st.subheader("🔥 Correlation Heatmap")

    numeric_df = filtered_df.select_dtypes(include="number")

    corr = numeric_df.corr()

    fig = px.imshow(
        corr,
        text_auto=".2f",
        color_continuous_scale="RdBu_r",
        aspect="auto"
    )

    fig.update_layout(height=700)

    st.plotly_chart(fig, use_container_width=True)


# =====================================
# PROJECT SUMMARY
# =====================================

st.markdown("---")

st.header("📈 Project Summary")

c1, c2 = st.columns(2)

with c1:

    st.success(f"""
### 🌍 Total Countries

**{filtered_df['Country'].nunique()}**
""")

    st.success(f"""
### 😊 Average Happiness

**{filtered_df['Happiness Score'].mean():.2f}**
""")

with c2:

    happiest = filtered_df.loc[
        filtered_df["Happiness Score"].idxmax()
    ]

    lowest = filtered_df.loc[
        filtered_df["Happiness Score"].idxmin()
    ]

    st.info(f"""
### 🏆 Happiest Country

**{happiest['Country']}**

Score : **{happiest['Happiness Score']:.2f}**
""")

    st.info(f"""
### 😔 Lowest Happiness

**{lowest['Country']}**

Score : **{lowest['Happiness Score']:.2f}**
""")


# =====================================
# FOOTER
# =====================================

st.markdown("---")

st.markdown(
"""
<div style='text-align:center;'>

## 🌍 Global Happiness & Well-being Report

Developed using **Python, Pandas, Plotly and Streamlit**

Made for **Data Science Project**

</div>
""",
unsafe_allow_html=True
)


# ============================================
# PART 4
# FINAL PROFESSIONAL FEATURES
# ============================================

st.markdown("---")

st.header("📊 Dataset Statistics")

col1, col2 = st.columns(2)

with col1:
    st.write("### Statistical Summary")
    st.dataframe(filtered_df.describe(), use_container_width=True)

with col2:
    st.write("### Missing Values")
    missing = filtered_df.isnull().sum().reset_index()
    missing.columns = ["Column", "Missing Values"]
    st.dataframe(missing, use_container_width=True)

st.markdown("---")

# ============================================
# TOP 5 COUNTRIES TABLE
# ============================================

st.subheader("🏆 Top 5 Happiest Countries")

st.dataframe(
    filtered_df.nlargest(5, "Happiness Score")[
        ["Country","Region","Happiness Rank","Happiness Score"]
    ],
    use_container_width=True,
    hide_index=True
)

st.markdown("---")

# ============================================
# BOTTOM 5 COUNTRIES TABLE
# ============================================

st.subheader("😔 Bottom 5 Happiest Countries")

st.dataframe(
    filtered_df.nsmallest(5, "Happiness Score")[
        ["Country","Region","Happiness Rank","Happiness Score"]
    ],
    use_container_width=True,
    hide_index=True
)

st.markdown("---")

# ============================================
# INSIGHTS
# ============================================

st.header("📌 Key Insights")

highest = filtered_df.loc[
    filtered_df["Happiness Score"].idxmax()
]

lowest = filtered_df.loc[
    filtered_df["Happiness Score"].idxmin()
]

st.success(f"""
🏆 **Highest Happiness Score**

Country : **{highest['Country']}**

Score : **{highest['Happiness Score']:.2f}**
""")

st.error(f"""
😔 **Lowest Happiness Score**

Country : **{lowest['Country']}**

Score : **{lowest['Happiness Score']:.2f}**
""")

st.info(f"""
🌍 Dataset contains **{filtered_df['Country'].nunique()} Countries**

🌎 **{filtered_df['Region'].nunique()} Regions**

😊 Average Happiness Score is **{filtered_df['Happiness Score'].mean():.2f}**
""")

st.markdown("---")

# ============================================
# ABOUT PROJECT
# ============================================

with st.expander("ℹ About this Project"):

    st.markdown("""

### Global Happiness & Well-being Report

This dashboard analyzes the World Happiness Report dataset.

### Technologies Used

- Python
- Pandas
- Plotly
- Streamlit

### Features

- Region Filter
- Country Search
- Interactive Charts
- World Map
- Correlation Analysis
- Dataset Download
- KPI Dashboard

""")

st.markdown("---")

# ============================================
# FOOTER
# ============================================

st.markdown(
"""
<div style="text-align:center;padding:20px">

<h3>🌍 Global Happiness & Well-being Report</h3>

Made with ❤️ using
<b>Python • Pandas • Plotly • Streamlit</b>

<br><br>

© 2026 Data Science Project

</div>
""",
unsafe_allow_html=True
)