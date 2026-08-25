import pandas as pd

df = pd.read_csv("/Users/anmolchadgal/Downloads/WA_Fn-UseC_-Telco-Customer-Churn.csv")

print(df["gender"].unique())
print(df["gender"].value_counts())