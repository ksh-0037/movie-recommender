import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer

# 1. Load data
movies = pd.read_csv("ml-latest-small/movies.csv")
movies["genres"] = movies["genres"].replace("(no genres listed)", "")
ratings = pd.read_csv("ml-latest-small/ratings.csv")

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

movies["count"] = movies["movieId"].map(stats["count"]).fillna(0)

# "Godfather, The (1972)" -> "the godfather"
clean_titles = (
    movies["title"].str.lower().str.strip()
    .str.replace(r"(\s*\([^()]*\))+$", "", regex=True)
    .str.replace(r"^(.*), (the|a|an)$", r"\2 \1", regex=True)
)


def find_movie(name):
    query = name.lower().strip()
    full_titles = movies["title"].str.lower()
    for mask in (
        (clean_titles == query) | (full_titles == query),
        clean_titles.str.startswith(query),
        full_titles.str.contains(query, regex=False),
    ):
        if mask.any():
            return movies[mask]["count"].idxmax()  # most-rated match
    return None

# 4. Recommend
def recommend(name, n=5):
    index = find_movie(name)
    if index is None:
        return None

    scores = unit @ unit[index]
    order = np.lexsort((-movies["weighted"].to_numpy(), -scores.round(6)))
    order = [i for i in order if i != index][:n]

    return {
        "liked": movies.loc[index, "title"],
        "results": [
            {"title": movies.loc[i, "title"],
             "rating": round(float(movies.loc[i, "weighted"]), 2)}
            for i in order
        ],
    }