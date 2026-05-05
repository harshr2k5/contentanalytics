# 1. IMPORTS
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 2. LOAD DATA
df = pd.read_csv("content_analytics_synthetic_dataset_v2.csv")

# 3. FEATURE ENGINEERING
df["engagement_rate"] = df["likes"] / df["views"]
df["comment_rate"] = df["comments"] / df["views"]
df["share_rate"] = df["shares"] / df["views"]
df["replay_rate"] = df["replays"] / df["views"]

df["duration_bucket"] = pd.cut(
    df["duration_sec"],
    bins=[0, 300, 600, 900, 1200],
    labels=["0-5 min", "5-10 min", "10-15 min", "15-20 min"]
)

# 4. CATEGORY ANALYSIS
category_perf = df.groupby("category").agg({
    "views": "mean",
    "engagement_rate": "mean",
    "share_rate": "mean",
    "replay_rate": "mean"
}).sort_values(by="views", ascending=False)

print("\nCategory Performance:\n", category_perf)

category_perf["views"].plot(kind="bar", title="Average Views by Category")
plt.show()

# 5. DURATION ANALYSIS
duration_perf = df.groupby("duration_bucket").agg({
    "views": "mean",
    "engagement_rate": "mean",
    "replay_rate": "mean"
})

print("\nDuration Performance:\n", duration_perf)

duration_perf["engagement_rate"].plot(kind="bar", title="Engagement by Duration")
plt.show()

# 6. PUBLISH HOUR ANALYSIS
hour_perf = df.groupby("publish_hour").agg({
    "views": "mean",
    "engagement_rate": "mean"
})

print("\nHour Performance:\n", hour_perf)

hour_perf["views"].plot(title="Views by Hour")
plt.show()

# 7. PUBLISH DAY ANALYSIS
day_perf = df.groupby("publish_day").agg({
    "views": "mean",
    "engagement_rate": "mean"
}).sort_values(by="views", ascending=False)

print("\nDay Performance:\n", day_perf)

day_perf["views"].plot(kind="bar", title="Views by Day")
plt.show()

# 8. VIRALITY ANALYSIS
share_perf = df.groupby("category")["share_rate"].mean().sort_values(ascending=False)
print("\nShare Rate by Category:\n", share_perf)

share_perf.plot(kind="bar", title="Share Rate by Category")
plt.show()



country_views = {}
countries = ["India", "USA", "UK", "Canada", "Australia"]

for country in countries:
    country_views[country] = df[f"{country}_views"].sum()

country_views = pd.Series(country_views)

country_percent = (country_views / country_views.sum()) * 100

print(country_percent)

country_percent.plot(kind="bar", title="View % by Country")
plt.show()

# 9. RETENTION ANALYSIS
replay_perf = df.groupby("duration_bucket")["replay_rate"].mean()
print("\nReplay Rate by Duration:\n", replay_perf)

replay_perf.plot(kind="bar", title="Replay Rate by Duration")
plt.show()

# 10. TOP PERFORMERS
top_videos = df.sort_values(by="views", ascending=False).head(10)
print("\nTop Performing Videos:\n", top_videos)

# 11. CONTENT QUALITY SCORE
df["quality_score"] = (
    0.4 * df["engagement_rate"] +
    0.3 * df["share_rate"] +
    0.3 * df["replay_rate"]
)

top_quality = df.sort_values(by="quality_score", ascending=False).head(10)
print("\nTop Quality Content:\n", top_quality)

# 12. CORRELATION ANALYSIS
corr = df[[
    "views", "likes", "comments", "shares", "replays", "duration_sec"
]].corr()

print("\nCorrelation Matrix:\n", corr)

# 13. SAVE DATA
df.to_csv("processed_content_data.csv", index=False)