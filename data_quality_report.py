import pandas as pd

original = pd.read_csv("dataset/INvideos.csv")
cleaned = pd.read_csv("dataset/final_data.csv")

report = {
    "Original Rows": len(original),
    "Cleaned Rows": len(cleaned),
    "Rows Removed": len(original) - len(cleaned),
    "Missing Descriptions": original["description"].isnull().sum(),
    "Duplicate Rows in Original": original.duplicated().sum(),
    "Removed or Unavailable Videos": original["video_error_or_removed"].sum(),
    "Zero View Videos": (original["views"] == 0).sum()
}

for key, value in report.items():
    print(key + ":", value)

pd.DataFrame(list(report.items()), columns=["Metric", "Value"]).to_csv(
    "documentation/data_quality_report.csv", index=False
)

print("\nData quality report saved!")