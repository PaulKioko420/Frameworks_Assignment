# ============================================
# CORD-19 Data Analysis (analysis.py)
# ============================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
import re
from wordcloud import WordCloud

# --------------------------------------------
# Part 1: Load and Explore Data
# --------------------------------------------
print("Loading dataset...")
df = pd.read_csv("metadata.csv")

print("\nDataset shape:", df.shape)
print("\nInfo:")
print(df.info())
print("\nMissing values:")
print(df.isnull().sum().head(15))  # show top 15 columns with missing values

# --------------------------------------------
# Part 2: Data Cleaning & Preparation
# --------------------------------------------
# Drop rows without title or publish_time
df = df.dropna(subset=["title", "publish_time"])

# Convert publish_time to datetime
df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")

# Extract year
df["year"] = df["publish_time"].dt.year

# Create abstract word count
df["abstract_word_count"] = df["abstract"].fillna("").apply(lambda x: len(x.split()))

print("\nCleaned dataset shape:", df.shape)

# --------------------------------------------
# Part 3: Data Analysis & Visualization
# --------------------------------------------

# 1. Publications by year
year_counts = df["year"].value_counts().sort_index()
plt.figure(figsize=(8,5))
sns.barplot(x=year_counts.index, y=year_counts.values, palette="viridis")
plt.title("Publications by Year")
plt.xlabel("Year")
plt.ylabel("Number of Papers")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("publications_by_year.png")
plt.show()

# 2. Top journals
top_journals = df["journal"].value_counts().head(10)
plt.figure(figsize=(8,5))
sns.barplot(y=top_journals.index, x=top_journals.values, palette="magma")
plt.title("Top Journals Publishing COVID-19 Research")
plt.xlabel("Number of Papers")
plt.ylabel("Journal")
plt.tight_layout()
plt.savefig("top_journals.png")
plt.show()

# 3. Word frequency in titles
titles = " ".join(df["title"].dropna()).lower()
words = re.findall(r"\b\w+\b", titles)
word_counts = Counter(words)
print("\nMost common words in titles:")
print(word_counts.most_common(20))

# 4. Word cloud
wc = WordCloud(width=800, height=400, background_color="white").generate(" ".join(words))
plt.figure(figsize=(10,6))
plt.imshow(wc, interpolation="bilinear")
plt.axis("off")
plt.title("Word Cloud of Paper Titles")
plt.tight_layout()
plt.savefig("wordcloud_titles.png")
plt.show()
