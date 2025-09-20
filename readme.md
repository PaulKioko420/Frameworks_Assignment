# 🧪 CORD-19 Data Explorer

## 📌 Project Overview
This project is part of the **Python Frameworks Assignment**.  
The goal is to analyze the [CORD-19 dataset](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) and build a simple **Streamlit application** that displays insights about COVID-19 research papers.  

The dataset file (metadata.csv) is too large to upload to GitHub.
You can download it directly from CORD-19 on Kaggle
.
Place it inside the project folder before running the code.

By completing this project, I practiced:  
- Loading and exploring a real-world dataset  
- Cleaning and preparing data for analysis  
- Creating meaningful visualizations  
- Building an interactive Streamlit dashboard  
- Documenting and presenting insights effectively  

---

## 📂 Dataset Information
The project uses the **metadata.csv** file from the CORD-19 dataset.  

This file contains:  
- 📄 Paper titles and abstracts  
- 📅 Publication dates  
- 👩‍🔬 Authors and journals  
- 🌍 Source information  

⚠️ Note: The full dataset is very large. For testing, you can load only part of it:  
```python
df = pd.read_csv("metadata.csv", nrows=5000)  # load first 5000 rows
