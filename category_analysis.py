import pandas as pd
import json

data = pd.read_csv("dataset/engagement_data.csv")

with open("dataset/IN_category_id.json", "r", encoding="utf-8") as file:
    categories = json.load(file)

category_map = {}

for item in categories["items"]:
    category_map[int(item["id"])] = item["snippet"]["title"]

data["category_name"] = data["category_id"].map(category_map)

print("\nAverage engagement by category:")
print(data.groupby("category_name")["engagement_rate"].mean().sort_values(ascending=False))

print("\nTotal views by category:")
print(data.groupby("category_name")["views"].sum().sort_values(ascending=False))

data.to_csv("dataset/final_data.csv", index=False)

print("\nCategory analysis completed!")