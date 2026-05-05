# 1. IMPORTS
import pandas as pd
import numpy as np

# 2. SETUP
np.random.seed(42)
n = 500

categories = ["Entertainment", "Education", "Music", "Gaming", "News", "Lifestyle"]
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

# 3. BASE DATA
df = pd.DataFrame({
    "video_id": range(1, n + 1),
    "category": np.random.choice(categories, n),
    "duration_sec": np.random.randint(60, 1200, n),
    "publish_hour": np.random.randint(0, 24, n),
    "publish_day": np.random.choice(days, n)
})

# 4. EFFECTS
base_views = np.random.randint(1000, 500000, n)

category_multiplier = df["category"].map({
    "Entertainment": 1.5,
    "Music": 3.0,
    "Gaming": 1.2,
    "Lifestyle": 1.1,
    "Education": 1.0,
    "News": 0.9
})

duration_effect = np.where(df["duration_sec"] < 600, 1.2, 0.9)
hour_effect = np.where((df["publish_hour"] >= 18) & (df["publish_hour"] <= 22), 1.3, 1.0)

# 5. VIEWS
df["views"] = (base_views * category_multiplier * duration_effect * hour_effect).astype(int)

# 6. COUNTRY DISTRIBUTION
countries = ["India", "USA", "UK", "Canada", "Australia"]

country_dist = np.random.dirichlet([4, 2.5, 1.5, 1, 1], size=n)
country_df = pd.DataFrame(country_dist, columns=countries)

df = pd.concat([df, country_df], axis=1)

# convert % → views (NOW views exists)
for country in countries:
    df[f"{country}_views"] = (df["views"] * df[country]).astype(int)

# 7. ENGAGEMENT METRICS
df["likes"] = (df["views"] * np.random.uniform(0.02, 0.08, n)).astype(int)
df["comments"] = (df["views"] * np.random.uniform(0.005, 0.02, n)).astype(int)

# 8. VIRALITY + RETENTION
df["shares"] = (df["views"] * np.random.uniform(0.002, 0.02, n)).astype(int)
df["replays"] = (df["views"] * np.random.uniform(0.01, 0.05, n)).astype(int)

# 9. SAVE
df.to_csv("content_analytics_synthetic_dataset_v2.csv", index=False)

# 10. PREVIEW
df.head()