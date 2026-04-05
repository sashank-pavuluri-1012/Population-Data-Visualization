import pandas as pd
import matplotlib.pyplot as plt
data = pd.read_csv("D:/python files/API_SP.POP.TOTL_DS2_en_csv_v2_207128.csv", skiprows=4)

# Select needed columns
df = data[['Country Name', '2022']].dropna()

# Remove unwanted rows (like World, income groups)
df = df[~df['Country Name'].isin(['World', 'High income', 'Low income', 'Middle income'])]

# Get top 10 countries
top10 = df.sort_values(by='2022', ascending=False).head(10)

# Data for plotting
countries = top10['Country Name']
values = top10['2022']

# Colors
colors = plt.cm.tab10.colors

# Plot
plt.figure(figsize=(12,6))
bars = plt.bar(countries, values, color=colors, edgecolor='black')

# Add values on bars
for bar, value in zip(bars, values):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height(),
             f'{int(value):,}', ha='center', va='bottom', fontsize=9)

# Titles and labels
plt.title("Top 10 Countries by Population (2022)", fontsize=14, fontweight='bold')
plt.xlabel("Country", fontsize=12)
plt.ylabel("Population", fontsize=12)

plt.xticks(rotation=45)
plt.grid(axis='y', linestyle='--', alpha=0.5)

plt.tight_layout()
plt.show()
