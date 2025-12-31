# Unemployment Analysis with Python (Matplotlib Only)

import os
import pandas as pd
import matplotlib.pyplot as plt
import zipfile

# --- Step 1: Path to your ZIP file ---
zip_path = r"C:\Users\k3019\Downloads\archive (3).zip"

# --- Step 2: Extract ZIP contents ---
extract_folder = r"C:\Users\k3019\Downloads\unemployment_data_extracted"
with zipfile.ZipFile(zip_path, 'r') as zip_ref:
    zip_ref.extractall(extract_folder)

# --- Step 3: Detect CSV files ---
csv_files = [f for f in os.listdir(extract_folder) if f.endswith(".csv")]
print("Extracted CSV files:", csv_files)

# Pick unemployment dataset explicitly
dataset = "Unemployment in India.csv" if "Unemployment in India.csv" in csv_files else csv_files[0]
csv_path = os.path.join(extract_folder, dataset)
print("Loading:", csv_path)

# --- Step 4: Load dataset ---
df = pd.read_csv(csv_path)

# --- Step 5: Clean column names ---
df.columns = df.columns.str.strip()

# --- Step 6: Convert Date column to datetime (day-first format) ---
df['Date'] = pd.to_datetime(df['Date'], dayfirst=True)

# --- Step 7: Display basic info ---
print(df.head())
print(df.describe())

# -----------------------------
# Overall Unemployment Trend
# -----------------------------
plt.figure(figsize=(10,5))
plt.plot(df['Date'], df['Estimated Unemployment Rate (%)'], label="Unemployment Rate", color="blue")

# Add rolling average
df['Rolling_Avg'] = df['Estimated Unemployment Rate (%)'].rolling(window=3).mean()
plt.plot(df['Date'], df['Rolling_Avg'], label="3-Month Rolling Avg", color="red")

plt.title("Unemployment Rate in India Over Time")
plt.xlabel("Date")
plt.ylabel("Unemployment Rate (%)")
plt.legend()
plt.grid(True)
plt.show()

# -----------------------------
# Covid-19 Impact (2020)
# -----------------------------
covid_df = df[df['Date'].dt.year == 2020]

plt.figure(figsize=(10,5))
plt.plot(covid_df['Date'], covid_df['Estimated Unemployment Rate (%)'], color="green")
plt.title("Impact of Covid-19 on Unemployment Rate (2020)")
plt.xlabel("Date")
plt.ylabel("Unemployment Rate (%)")
plt.grid(True)
plt.show()

# -----------------------------
# Region-wise Unemployment (Bar Chart)
# -----------------------------
plt.figure(figsize=(10,5))
region_avg = df.groupby('Region')['Estimated Unemployment Rate (%)'].mean().sort_values()
region_avg.plot(kind='bar', color="skyblue")

plt.title("Average Unemployment Rate by Region")
plt.ylabel("Unemployment Rate (%)")
plt.grid(axis="y")
plt.show()