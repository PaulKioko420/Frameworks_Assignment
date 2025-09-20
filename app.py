# ============================================
# Streamlit App: CORD-19 Data Explorer
# ============================================

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --------------------------------------------
# Load and Prepare Data
# --------------------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("metadata.csv")
    df = df.dropna(subset=["title", "publish_time"])
    df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
    df["year"] = df["publish_time"].dt.year
    return df

df = load_data()

# --------------------------------------------
# Streamlit Layout
# --------------------------------------------
st.title("🧪 CORD-19 Data Explorer")
st.write("Explore COVID-19 research papers from the CORD-19 dataset.")

# Show dataset sample
if st.checkbox("Show raw data sample"):
    st.write(df.head(10))

# Interactive filter: year range
min_year, max_year = int(df["year"].min()), int(df["year"].max())
year_range = st.slider("Select year range", min_year, max_year, (2020, 2021))
filtered = df[(df["year"] >= year_range[0]) & (df["year"] <= year_range[1])]

# Publications over time
st.subheader("📊 Publications by Year")
year_counts = filtered["year"].value_counts().sort_index()
st.bar_chart(year_counts)

# Top journals
st.subheader("🏛️ Top Journals")
top_journals = filtered["journal"].value_counts().head(10)
fig, ax = plt.subplots()
sns.barplot(y=top_journals.index, x=top_journals.values, palette="magma", ax=ax)
ax.set_xlabel("Number of Papers")
ax.set_ylabel("Journal")
st.pyplot(fig)

# Word cloud of titles
st.subheader("☁️ Word Cloud of Paper Titles")
from wordcloud import WordCloud
import matplotlib.pyplot as plt

titles = " ".join(filtered["title"].dropna())
wc = WordCloud(width=800, height=400, background_color="white").generate(titles)
fig, ax = plt.subplots(figsize=(10,6))
ax.imshow(wc, interpolation="bilinear")
ax.axis("off")
st.pyplot(fig)
