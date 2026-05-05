# Content Performance & Engagement Analytics

## Overview
This project analyzes content performance across multiple dimensions — category, duration, posting time, and geography — to identify key drivers of **reach, engagement, virality, and retention**.

It goes beyond simple view counts to distinguish between **high-reach content** (widely viewed) and **high-quality content** (high engagement and retention).

---

## Objectives
- Identify high-performing content categories  
- Analyze impact of video duration on engagement and retention  
- Determine optimal posting times (hour/day)  
- Measure virality using shares  
- Evaluate retention using replay behavior  
- Analyze geographic distribution of views  
- Differentiate high-reach vs high-quality content  

---

## Dataset
A synthetic dataset of 500 content items was generated with realistic patterns.

### Features
- Category, duration, publish hour, publish day  
- Views, likes, comments, shares, replays  
- Country-wise view distribution (India, USA, UK, Canada, Australia)  

---

## Tech Stack
- Python (pandas, NumPy)  
- Matplotlib  
- Excel / Power BI  

---

## Methodology

### Feature Engineering
- Engagement Rate = likes / views  
- Share Rate = shares / views  
- Replay Rate = replays / views  
- Duration buckets (0–5, 5–10, 10–15, 15–20 min)  

### Analysis Performed
- Category performance  
- Duration vs engagement and retention  
- Publish hour and day trends  
- Virality analysis (shares)  
- Retention analysis (replays)  
- Country-wise contribution  

### Content Quality Metric
A composite score was built:
- 40% Engagement  
- 30% Share Rate  
- 30% Replay Rate  

Used to identify high-quality content beyond just views.

---

## Key Insights

### Category
- Music drives highest reach (~2× more views)  
- Lifestyle shows highest engagement  
- Gaming is most shareable (highest virality)  

### Duration
- Engagement remains consistent across durations  
- 5–10 min videos maximize retention (highest replay rate)  

### Timing
- Peak performance: 15:00–22:00  
- Weekdays → higher reach  
- Weekends → higher engagement  

### Geography
- India ~40% of total views  
- USA ~25%, UK ~15%  

### Strategy Insight
- High reach ≠ high quality  
- Engagement-driven content is more diverse  

---
