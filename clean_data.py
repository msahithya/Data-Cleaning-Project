import pandas as pd
import matplotlib.pyplot as plt

# Load dataset

df = pd.read_csv("sales_data_sample.csv", encoding='latin1')

# Display first rows

print(df.head())

# Remove duplicates

df = df.drop_duplicates()

# Fill missing values

df = df.ffill()

# Save cleaned dataset

df.to_csv("cleaned_sales_data.csv", index=False)

# Create chart

sales = df.groupby('STATUS')['SALES'].sum()

sales.plot(kind='bar')

plt.title("Sales by Status")
plt.xlabel("Status")
plt.ylabel("Sales")

plt.savefig("sales_chart.png")

print("Project completed successfully!")
