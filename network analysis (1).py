import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(r"C:\Users\acer\Downloads\NETWORK ANALYSIS.csv")

# Preview data
print(df.head())

# Remove missing values (prevents plotting errors)
df = df.dropna()

# --- SCATTER PLOT ---
plt.figure(figsize=(7,5))
plt.scatter(df['packet_count'], df['bytes_per_second'])

plt.xlabel("Packet Count")
plt.ylabel("Bytes per Second")
plt.title("Packet Count vs Bytes per Second")

plt.show()


# --- HISTOGRAM 1 ---
plt.figure(figsize=(7,5))
plt.hist(df['total_bytes'], bins=15)

plt.xlabel("Total Bytes")
plt.ylabel("Frequency")
plt.title("Distribution of Total Bytes")

plt.show()


# --- HISTOGRAM 2 ---
plt.figure(figsize=(7,5))
plt.hist(df['packet_count'], bins=15)

plt.xlabel("Packet Count")
plt.ylabel("Frequency")
plt.title("Packet Count Distribution")

plt.show()
