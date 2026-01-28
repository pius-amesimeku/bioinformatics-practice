import pandas as pd

df = pd.read_csv("../data/expression.csv")

# Compute mean expression across samples
df["mean_expression"] = df[["sample1", "sample2", "sample3"]].mean(axis=1)

# Rank genes by expression
df_sorted = df.sort_values(by="mean_expression", ascending=False)

# Save results
df_sorted.to_csv("../results/expression_summary.csv", index=False)

print(df_sorted)

