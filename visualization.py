import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("dataset/final_data.csv")

category_views = data.groupby("category_name")["views"].sum().sort_values(ascending=False).head(10)

category_views.plot(kind="bar", figsize=(10, 5))
plt.title("Top 10 Categories by Total Views")
plt.xlabel("Category")
plt.ylabel("Total Views")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("powerbi/category_views.png")
plt.show()

hourly_engagement = data.groupby("publish_hour")["engagement_rate"].mean()

hourly_engagement.plot(kind="line", marker="o", figsize=(10, 5))
plt.title("Engagement Rate by Publishing Hour")
plt.xlabel("Publishing Hour")
plt.ylabel("Average Engagement Rate")
plt.tight_layout()
plt.savefig("powerbi/hourly_engagement.png")
plt.show()

print("Visualizations created successfully!")