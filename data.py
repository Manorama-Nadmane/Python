import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# Number of rows
num_rows = 10000

# Seed for reproducibility
np.random.seed(42)

# Helper lists
accounts = [f"account_{i}" for i in range(1, 51)]  # 50 account names
hashtags_list = [
    "#instagood", "#photooftheday", "#fashion", "#beautiful", "#happy",
    "#tbt", "#like4like", "#followme", "#picoftheday", "#love",
    "#selfie", "#summer", "#art", "#repost", "#friends", "#travel", "#nature"
]
mentions_list = [f"@user{i}" for i in range(1, 101)]  # 100 random users
locations = ["New York", "Los Angeles", "London", "Paris", "Tokyo", "Sydney", "Dubai", "Toronto", "Berlin", "Mumbai"]
post_types = ["Photo", "Video", "Reel", "Carousel"]
time_of_day = ["Morning", "Afternoon", "Evening", "Night"]

# Generate data
data = {
    "Post ID": [f"POST_{i:05d}" for i in range(1, num_rows+1)],
    "Post Date": [datetime(2023, 1, 1) + timedelta(days=random.randint(0, 400)) for _ in range(num_rows)],
    "Account Name": np.random.choice(accounts, num_rows),
    "Followers at Post Time": np.random.randint(500, 50000, num_rows),
    "Likes": np.random.randint(0, 10000, num_rows),
    "Comments": np.random.randint(0, 2000, num_rows),
    "Shares": np.random.randint(0, 1000, num_rows),
    "Saves": np.random.randint(0, 800, num_rows),
    "Reach": np.random.randint(500, 60000, num_rows),
    "Impressions": np.random.randint(600, 80000, num_rows),
    "Profile Visits": np.random.randint(0, 3000, num_rows),
    "Website Clicks": np.random.randint(0, 1500, num_rows),
    "Follows from Post": np.random.randint(0, 500, num_rows),
    "Unfollows after Post": np.random.randint(0, 200, num_rows),
    "Engagement Rate (%)": np.round(np.random.uniform(0.5, 15, num_rows), 2),
    "Click-Through Rate (CTR%)": np.round(np.random.uniform(0.1, 10, num_rows), 2),
    "Hashtags Used": [", ".join(random.sample(hashtags_list, k=random.randint(2,5))) for _ in range(num_rows)],
    "Mentions": [", ".join(random.sample(mentions_list, k=random.randint(1,3))) for _ in range(num_rows)],
    "Caption Length (words)": np.random.randint(5, 100, num_rows),
    "Sentiment Score": np.round(np.random.uniform(-1, 1, num_rows), 2),
    "Post Type (Photo, Video, Reel, Carousel)": np.random.choice(post_types, num_rows),
    "Ad/Organic (Yes/No)": np.random.choice(["Yes", "No"], num_rows, p=[0.2, 0.8]),
    "Boosted Budget ($)": np.random.randint(0, 2000, num_rows),
    "Location Tagged": np.random.choice(locations, num_rows),
    "Post Time of Day (Morning/Afternoon/Evening/Night)": np.random.choice(time_of_day, num_rows),
}

# Create DataFrame
df = pd.DataFrame(data)

# Save to Excel
df.to_excel("instagram_engagement_dataset_10000.xlsx", index=False)

print("Excel file 'instagram_engagement_dataset_10000.xlsx' created successfully!")

