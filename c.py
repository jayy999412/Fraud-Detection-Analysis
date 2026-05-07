import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("creditcard.csv")

# Show first rows
print(df.head())

# Total transactions
print("Total Transactions:", len(df))

# Fraud transactions
fraud = df[df['Class'] == 1]
print("Fraud Transactions:", len(fraud))

# Normal transactions
normal = df[df['Class'] == 0]
print("Normal Transactions:", len(normal))

# Fraud percentage
fraud_percent = (len(fraud) / len(df)) * 100
print("Fraud Percentage:", fraud_percent)

# Average fraud amount
print("Average Fraud Amount:", fraud['Amount'].mean())

# Pie chart
labels = ['Normal', 'Fraud']
sizes = [len(normal), len(fraud)]

plt.figure(figsize=(6,6))
plt.pie(sizes, labels=labels, autopct='%1.1f%%')
plt.title("Fraud vs Normal Transactions")
plt.show()

# Top fraud transaction amounts
fraud['Amount'].head(10).plot(kind='bar')
plt.title("Fraud Transaction Amounts")
plt.xlabel("Transaction")
plt.ylabel("Amount")
plt.show()