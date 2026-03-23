from google.colab import files
uploaded = files.upload()

import pandas as pd
import numpy as np
import os

print(os. listdir())

df= pd.read_csv("analysis_id(in).csv");

df["bidder"] = df["bidder"].replace(r"^\s*$", np.nan, regex=True)

result = df.groupby("bidder")[["win_count", "response_count"]].sum(). reset_index()

result["win_rate"] = np.where(result["response_count"]>0, result["win_count"] / result["response_count"],0)

result = result.sort_values("win_rate", ascending=False)

print(result[["bidder","win_count","response_count","win_rate"]].head(10))

top_bidder =result.iloc[0]
print("\nTop Bidder:", top_bidder["bidder"])
print("Wins:",top_bidder["win_count"])
print("Total bids:",top_bidder["response_count"])
print("Win rate:",top_bidder["win_rate"])



top_rows =df["bidder"].value_counts().head(5)
print("Top bidders by row count:")
print(top_rows)

print("\nTop bidder name by row count:", top_rows.index[0])
print("Top bidder row count: ", top_rows.iloc[0])



print("Shape:",df.shape)
print("\nDtypes: \n",df.dtypes)

print("\nMissing values: \n",df.isna().sum().sort_values(ascending=False))
num_cols= df.select_dtypes(include=[np.number]).columns.tolist()

print("\n Negative values count :")
for col in num_cols:
    neg_count = (df[col] <0).sum()
    print(col, ":" , neg_count)
print("\nDuplicate rows:",df.duplicated().sum())
if "Unnamed: 0" in df.columns:
   print("Duplicate rows without Unnamed: 0",
df.drop(columns=["Unnamed: 0"]).duplicated().sum())
else:
   print("Unnamed: 0' column not found")

print("\n Blank values in object columns:")
obj_cols = df.select_dtypes(include=["object"]).columns
for col in obj_cols:
    blank_count = (df[col].astype(str).str.strip()=="").sum()
    print(col, ":", blank_count)
print("\n Outlier check using IQR:")
for col in num_cols:
    s = df[col].dropna()
    if len(s) == 0:
       print(col,": skipped(all null)")
       continue
    q1 =s.quantile(0.25)
    q3 =s.quantile(0.75)
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    outliers =((s < lower) | (s > upper)).sum()
    print(f"{col}: {outliers} outliers, min={s.min()}, max={s.max()}, lower={lower}, upper={upper}")

    parsed = pd.to_datetime(df["date_hour"],errors="coerce")
    print("\nInvalid date_hour values after parsing:", parsed.isna().sum())
    print("\nUnique timestamps:", parsed.nunique())

