# cord19_analysis_and_app.py
# -----------------------------------------------------------
# CORD-19 Metadata Analysis + Streamlit Application
# -----------------------------------------------------------
# This script:
# 1. Loads the metadata.csv dataset
# 2. Cleans and prepares the data
# 3. Performs basic analysis
# 4. Creates several visualizations
# 5. Runs a Streamlit app to display the results
#
# Requirements:
# pip install pandas matplotlib seaborn wordcloud streamlit
# -----------------------------------------------------------

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
import streamlit as st

# -----------------------------------------------------------
# PART 1: LOAD DATA AND BASIC EXPLORATION
# -----------------------------------------------------------

@st.cache_data
def load_data(path):
    df = pd.read_csv(path, low_memory=False)
    return df

st.title("CORD-19 Research Metadata Analysis")
st.write("A simplified exploration of COVID-19 research papers using the metadata.csv file.")

uploaded_file = st.file_uploader("Upload metadata.csv", type=["csv"])

if uploaded_file:
    df = load_data(uploaded_file)

    st.subheader("Raw Dataset Preview")
    st.write(df.head())

    st.subheader("Dataset Dimensions")
    st.write(df.shape)

    st.subheader("Data Types")
    st.write(df.dtypes)

    st.subheader("Missing Values Summary")
    st.write(df.isnull().sum())

    # -----------------------------------------------------------
    # PART 2: DATA CLEANING AND PREPARATION
    # -----------------------------------------------------------

    st.header("Data Cleaning & Preparation")

    # Convert publish_time to datetime
    if "publish_time" in df.columns:
        df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
        df["year"] = df["publish_time"].dt.year
    else:
        df["year"] = None

    # Fill missing title/abstract with empty strings
    df["title"] = df["title"].fillna("")
    df["abstract"] = df["abstract"].fillna("")

    # Add simple abstract word count
    df["abstract_word_count"] = df["abstract"].apply(lambda x: len(str(x).split()))

    st.write("Converted date fields and created new columns.")

    # -----------------------------------------------------------
    # PART 3: DATA ANALYSIS & VISUALIZATION
    # -----------------------------------------------------------

    st.header("Data Analysis & Visualizations")

    # 3.1 Publications per Year
    st.subheader("Publications by Year")
    year_counts = df["year"].value_counts().sort_index()

    fig1, ax1 = plt.subplots()
    ax1.bar(year_counts.index, year_counts.values)
    ax1.set_title("Publications Over Time")
    ax1.set_xlabel("Year")
    ax1.set_ylabel("Number of Papers")
    st.pyplot(fig1)

    # 3.2 Top Journals
    st.subheader("Top Publishing Journals")
    if "journal" in df.columns:
        top_journals = df["journal"].value_counts().head(10)

        fig2, ax2 = plt.subplots()
        top_journals.plot(kind="bar", ax=ax2)
        ax2.set_title("Top Journals")
        ax2.set_xlabel("Journal")
        ax2.set_ylabel("Paper Count")
        plt.xticks(rotation=45, ha='right')
        st.pyplot(fig2)
    else:
        st.write("Journal column is missing in this dataset.")

    # 3.3 Word Cloud of Titles
    st.subheader("Word Cloud of Paper Titles")

    all_titles = " ".join(df["title"].astype(str).tolist())
    wc = WordCloud(background_color="white", width=800, height=400).generate(all_titles)

    fig3, ax3 = plt.subplots(figsize=(10, 5))
    ax3.imshow(wc, interpolation="bilinear")
    ax3.axis("off")
    st.pyplot(fig3)

    # 3.4 Distribution by Source (e.g., pmc, arxiv)
    st.subheader("Paper Count by Source")
    if "source_x" in df.columns:
        source_counts = df["source_x"].value_counts().head(10)

        fig4, ax4 = plt.subplots()
        sns.barplot(x=source_counts.values, y=source_counts.index, ax=ax4)
        ax4.set_title("Top Data Sources")
        ax4.set_xlabel("Number of Papers")
        ax4.set_ylabel("Source")
        st.pyplot(fig4)
    else:
        st.write("source_x column not found.")

    # -----------------------------------------------------------
    # PART 4: STREAMLIT INTERACTIVE SECTION
    # -----------------------------------------------------------

    st.header("Interactive Exploration")

    # Filter by year range
    year_min = int(df["year"].min()) if df["year"].notnull().any() else 2015
    year_max = int(df["year"].max()) if df["year"].notnull().any() else 2023

    year_range = st.slider("Select Year Range", year_min, year_max, (year_min, year_max))

    filtered_df = df[(df["year"] >= year_range[0]) & (df["year"] <= year_range[1])]

    st.write("Filtered Data:")
    st.write(filtered_df.head())

    st.write(f"Total papers in selected years: {len(filtered_df)}")

    # -----------------------------------------------------------
    # PART 5: Documentation / Reflection
    # -----------------------------------------------------------

    st.header("Reflection")
    st.write("""
    **Learning Reflection:**
    - I learned how to work with real-world datasets using pandas.
    - I practiced data cleaning (handling missing values, converting dates).
    - I created visualizations using Matplotlib and Seaborn.
    - I built an interactive Streamlit application for data exploration.
    - Challenges included dealing with large data and missing fields.
    """)

else:
    st.info("Please upload the metadata.csv file to begin.")
