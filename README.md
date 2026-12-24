# Movie Recommender

A web app that suggests movies similar to one you like.

## How it works
- Turns each movie's genres into a vector
- Finds similar movies using cosine similarity
- Breaks ties using a weighted rating

## Tech used
Python, Flask, pandas, NumPy, scikit-learn, HTML, CSS, JavaScript

## Run it
1. Install libraries: `pip install -r requirements.txt`
2. Download [ml-latest-small](https://grouplens.org/datasets/movielens/latest/) and put `movies.csv` and `ratings.csv` in a `data` folder
3. Run `python app.py` and open http://127.0.0.1:5000

## Limitations
Recommendations use only genres and ratings. It picks the first title that matches your search.
