import pandas as pd

data = pd.read_csv("dataset/INvideos.csv")

data = data.drop_duplicates()

data["description"] = data["description"].fillna("")

data = data[data["video_error_or_removed"] == False]

data.to_csv("dataset/cleaned_data.csv", index=False)

print("Original dataset rows: 37352")
print("Cleaned dataset rows:", len(data))
print("Cleaning completed!")