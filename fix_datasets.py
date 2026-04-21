import pandas as pd
import os

data_dir = "B:/CODE/shieldai/data"

# 1. Fix sms_spam.csv - has v1 (label), v2 (text)
print("Fixing sms_spam.csv...")
df = pd.read_csv(f"{data_dir}/sms_spam.csv", encoding='latin-1', usecols=['v1', 'v2'])
df.columns = ['label', 'text']
df['label'] = df['label'].map({'ham': 0, 'spam': 1})
df = df.dropna(subset=['text', 'label'])
df['text'] = df['text'].astype(str).str.strip()
df.to_csv(f"{data_dir}/sms_spam.csv", index=False)
print(f"  -> {len(df)} rows (scam: {int(df['label'].sum())})")

# 2. Create enron_email.csv from CEAS_08.csv (combine subject + body as text)
print("Creating enron_email.csv...")
df = pd.read_csv(f"{data_dir}/CEAS_08.csv", usecols=['subject', 'body', 'label'])
df['text'] = df['subject'].astype(str) + " " + df['body'].astype(str)
df['text'] = df['text'].str.strip()
df = df[['text', 'label']]
df = df.dropna(subset=['text', 'label'])
df.to_csv(f"{data_dir}/enron_email.csv", index=False)
print(f"  -> {len(df)} rows (scam: {int(df['label'].sum())})")

# 3. Create spamassassin.csv from dataset_phishing.csv
print("Creating spamassassin.csv...")
df = pd.read_csv(f"{data_dir}/dataset_phishing.csv", usecols=['url', 'status'])
df.columns = ['text', 'label']
# Convert legitimate=0, phishing=1
df['label'] = df['label'].map({'legitimate': 0, 'phishing': 1})
df = df.dropna(subset=['text', 'label'])
df.to_csv(f"{data_dir}/spamassassin.csv", index=False)
print(f"  -> {len(df)} rows (scam: {int(df['label'].sum())})")

print("\nAll datasets prepared successfully!")