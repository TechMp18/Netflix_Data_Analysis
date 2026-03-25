import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Load dataset
df = pd.read_csv("netflix_titles.csv")

print("First 5 rows:")
print(df.head())

# Step 2: Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Step 3: Clean data
df = df.dropna()
df = df.drop_duplicates()

# Step 4: Analysis

# Movies vs TV Shows
type_counts = df["type"].value_counts()
print("\nMovies vs TV Shows:")
print(type_counts)

# Top 5 countries
top_countries = df["country"].value_counts().head(5)
print("\nTop Countries:")
print(top_countries)

# Year-wise releases
year_data = df["release_year"].value_counts().sort_index()

# Step 5: Visualization

# Chart 1
type_counts.plot(kind="bar")
plt.title("Movies vs TV Shows")
plt.show()

# Chart 2
top_countries.plot(kind="bar")
plt.title("Top Countries on Netflix")
plt.show()

# Chart 3
year_data.plot()
plt.title("Content Release Trend Over Years")
plt.show()