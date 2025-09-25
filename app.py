# app.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="CORD-19 Data Explorer", page_icon="🦠", layout="wide")

st.title("🦠 CORD-19 Data Explorer")
st.write("Exploring COVID-19 research papers from the CORD-19 dataset.")

# ------------------------
# Load Data
# ------------------------
@st.cache_data
def load_data():
    # only keep important columns to reduce memory usage
    usecols = ["title", "journal", "publish_time", "source_x"]
    df = pd.read_csv("metadata.csv", usecols=usecols, low_memory=False)
    # convert publish_time to datetime
    df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
    df["year"] = df["publish_time"].dt.year
    return df

df = load_data()

# ------------------------
# Show sample
# ------------------------
st.subheader("📋 Sample of the Data")
st.dataframe(df.head())

# ------------------------
# Filters
# ------------------------
st.sidebar.header("Filters")
years = st.sidebar.slider("Select year range", 2015, 2023, (2019, 2021))
filtered = df[(df["year"] >= years[0]) & (df["year"] <= years[1])]

# ------------------------
# Publications by Year
# ------------------------
st.subheader("📊 Publications by Year")
year_counts = filtered["year"].value_counts().sort_index()

fig, ax = plt.subplots()
ax.bar(year_counts.index, year_counts.values, color="steelblue")
ax.set_xlabel("Year")
ax.set_ylabel("Number of Papers")
ax.set_title("Publications Over Time")
st.pyplot(fig)

# ------------------------
# Top Journals
# ------------------------
st.subheader("🏛️ Top Journals")
top_journals = filtered["journal"].value_counts().head(10)

fig2, ax2 = plt.subplots()
top_journals.plot(kind="bar", ax=ax2, color="skyblue")
ax2.set_xlabel("Journal")
ax2.set_ylabel("Paper Count")
ax2.set_title("Top Journals Publishing COVID-19 Research")
st.pyplot(fig2)

# ------------------------
# Source Distribution
# ------------------------
st.subheader("📂 Distribution by Source")
source_counts = filtered["source_x"].value_counts().head(10)

fig3, ax3 = plt.subplots()
source_counts.plot(kind="bar", ax=ax3, color="orange")
ax3.set_xlabel("Source")
ax3.set_ylabel("Count")
ax3.set_title("Top Sources of Papers")
st.pyplot(fig3)

# ------------------------
# Data Info
# ------------------------
st.subheader("ℹ️ Dataset Info")
st.write(f"Total papers in selected range: **{len(filtered)}**")
