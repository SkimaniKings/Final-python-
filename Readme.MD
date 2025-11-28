# CORD-19 Research Dataset Analysis & Streamlit Application  
Frameworks Assignment

## 1. Overview
This repository contains a complete beginner-friendly data analysis workflow using the **CORD-19 metadata dataset** and a **Streamlit application** for visualizing research insights.  
The project demonstrates essential data science skills: loading data, cleaning, exploratory data analysis (EDA), visualization, and building an interactive web interface.

All work is implemented in a single Python script:  
`cord19_analysis_app.py`

---

## 2. Objectives
By completing this project, the following learning outcomes are achieved:

- Load and explore real-world research data  
- Perform structured data cleaning and preprocessing  
- Create meaningful visualizations  
- Build an interactive Streamlit application  
- Document findings clearly  
- Practice the end-to-end data science workflow  

---

## 3. Dataset Description

The project uses **metadata.csv** from the CORD-19 Research Challenge provided by the Allen Institute for AI.

Dataset link (Kaggle):  
https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge

### Key fields used:
- `title` – Title of the paper  
- `abstract` – Summary of research  
- `publish_time` – Publication date  
- `journal` – Journal name  
- `source_x` – Source type (e.g., medRxiv, arXiv, PubMed)  

Only **metadata.csv** is required for this assignment.

---

## 4. Tools and Requirements
Install all required libraries using:

```bash
pip install pandas matplotlib seaborn streamlit wordcloud
You will need:

Python 3.7+

pandas

matplotlib

seaborn

wordcloud

Streamlit

###