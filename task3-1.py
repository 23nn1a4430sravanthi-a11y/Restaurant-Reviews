'''Task: Restaurant Reviews
Analyze the text reviews to identify the most
common positive and negative keywords.
Calculate the average length of reviews and
explore if there is a relationship between
review length and rating.
'''
import pandas as pd
import matplotlib.pyplot as plt

# ===== Step 1: Load Dataset =====
df = pd.read_csv("restaurants.csv")

# ===== Step 2: Distribution of Aggregate Ratings =====
rating_counts = df['Aggregate rating'].value_counts().sort_index()

print("===== Distribution of Aggregate Ratings =====")
print(rating_counts)

# Plot Histogram
plt.figure()
plt.hist(df['Aggregate rating'], bins=20)
plt.xlabel("Aggregate Rating")
plt.ylabel("Number of Restaurants")
plt.title("Distribution of Aggregate Ratings")
plt.show()

# ===== Step 3: Most Common Rating Range =====
bins = [0,1,2,3,4,5]
labels = ['0-1','1-2','2-3','3-4','4-5']

df['Rating Range'] = pd.cut(df['Aggregate rating'], bins=bins, labels=labels, include_lowest=True)
range_counts = df['Rating Range'].value_counts().sort_index()

print("\n===== Rating Range Distribution =====")
print(range_counts)

most_common_range = range_counts.idxmax()
print("\nMost Common Rating Range:", most_common_range)

# ===== Step 4: Average Votes =====
avg_votes = df['Votes'].mean()
print("\n===== Average Votes per Restaurant =====")
print(round(avg_votes,2))

# ===== Step 5: Relationship Between Votes and Ratings =====
plt.figure()
plt.scatter(df['Votes'], df['Aggregate rating'], s=5)
plt.xlabel("Votes")
plt.ylabel("Aggregate Rating")
plt.title("Votes vs Aggregate Rating")
plt.show()

print("\nObservation: Restaurants with more votes generally tend to have more stable ratings.")

# ===== Step 6: Save Results =====
range_counts.to_csv("rating_range_distribution.csv")
pd.DataFrame({"Average Votes":[avg_votes]}).to_csv("average_votes.csv", index=False)

print("\nResults saved successfully!")

