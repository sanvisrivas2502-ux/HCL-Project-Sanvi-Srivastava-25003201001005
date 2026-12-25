
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = pd.read_csv("dataset/INvideos.csv")

print(data.head())
print(data.columns)
print(data.shape)
print(data.info())

print("\nMissing values in each column:")
print(data.isnull().sum())
print("\nDuplicate rows:")
print(data.duplicated().sum())

print("\nRepeated video IDs:")
print(data["video_id"].duplicated().sum())
print("\nZero-view videos:")
print((data["views"] == 0).sum())
print("\nRemoved or unavailable videos:")
print(data["video_error_or_removed"].sum())

print("\nNegative values:")
print((data[["views", "likes", "dislikes", "comment_count"]] < 0).sum())
