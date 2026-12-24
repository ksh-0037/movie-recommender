import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer

# 1. Load data
movies = pd.read_csv("data/movies.csv")
movies["genres"] = movies["genres"].replace("(no genres listed)", "")
ratings = pd.read_csv("data/ratings.csv")

# 2. Weighted rating for each movie
stats = ratings.groupby("movieId")["rating"].agg(["mean", "count"])
average = ratings["rating"].mean()
m = 50
stats["weighted"] = (stats["count"] * stats["mean"] + m * average) / (stats["count"] + m)
movies["weighted"] = movies["movieId"].map(stats["weighted"]).fillna(average)

# 3. Genres to vectors
vectorizer = CountVectorizer(
    tokenizer=lambda text: text.split("|") if text else [],
    token_pattern=None)
matrix = vectorizer.fit_transform(movies["genres"]).toarray()
lengths = np.linalg.norm(matrix, axis=1)
lengths[lengths == 0] = 1
unit = matrix / lengths[:, None]

# 4. Recommend
def recommend(name, n=5):
    matches = movies[movies["title"].str.contains(name, case=False, regex=False)]
    if matches.empty:
        print("Movie not found")
        return

    index = matches.index[0]
    print("Because you liked:", movies.loc[index, "title"])

    scores = unit @ unit[index]
    order = np.lexsort((-movies["weighted"].to_numpy(), -scores.round(6)))
    order = [i for i in order if i != index][:n]

    for i in order:
        print(movies.loc[i, "title"], round(float(scores[i]), 2),
              "rating:", round(float(movies.loc[i, "weighted"]), 2))

recommend(input("Enter a movie name: "))