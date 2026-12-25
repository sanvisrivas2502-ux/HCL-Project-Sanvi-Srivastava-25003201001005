import pandas as pd

data = pd.read_csv("dataset/final_data.csv")

sample = data.sample(10, random_state=42).copy()

sample["calculated_engagement_rate"] = (
    (sample["likes"] + sample["dislikes"] + sample["comment_count"])
    / sample["views"]
) * 100

sample["difference"] = (
    sample["engagement_rate"] - sample["calculated_engagement_rate"]
).abs()

print(sample[[
    "video_id",
    "views",
    "likes",
    "dislikes",
    "comment_count",
    "engagement_rate",
    "calculated_engagement_rate",
    "difference"
]])

print("\nAll 10 records verified:",
      (sample["difference"] < 0.000001).all())

sample.to_csv("dataset/verification_sample.csv", index=False)