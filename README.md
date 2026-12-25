# 🎬 Movie Recommender

A full-stack web app that suggests movies similar to one you like.

**🔗 Live demo:** https://movie-recommender-2-rbrj.onrender.com/
*(Free hosting, so the first load can take about a minute.)*

## Features
- Search by movie name, such as `up` or `the godfather`
- Get 5 similar movies with their weighted ratings
- Handles titles stored as "Godfather, The"
- Picks the most-rated movie when several titles match
- JSON API built with Flask

## Tech Stack
| Layer | Tools |
|---|---|
| Data | Python, pandas, NumPy |
| Similarity | scikit-learn (CountVectorizer), cosine similarity |
| Backend | Flask, Gunicorn |
| Frontend | HTML, CSS, JavaScript |
| Deployment | Render |

## How It Works
1. **Genres to vectors:** each movie becomes a list of 0s and 1s showing which genres it has
2. **Cosine similarity:** movies whose vectors point in a similar direction score higher
3. **Weighted rating:** balances a movie's average rating with how many people rated it
4. **Ranking:** results are sorted by similarity first, and ties are broken by weighted rating

### Weighted rating formula
```
weighted = (v × R + m × C) / (v + m)
```
| Symbol | Meaning |
|---|---|
| v | number of ratings for the movie |
| R | average rating of the movie |
| C | average of all ratings |
| m | 50, which controls how strongly movies with few ratings are pulled toward C |

## API
**GET** `/api/recommend?movie=up`

Response (shortened):
```json
{
  "liked": "Up (2009)",
  "results": [
    { "title": "Secret of NIMH, The (1982)", "rating": 3.49 },
    { "title": "Tarzan (1999)", "rating": 3.49 }
  ]
}
```
| Status | Meaning |
|---|---|
| 200 | Recommendations returned |
| 400 | No movie name entered |
| 404 | Movie not found |

## Project Structure
```
movie-recommender/
├── app.py              # Flask routes
├── recommend.py        # Recommendation logic
├── explore.py          # First look at the data
├── templates/
│   └── index.html      # Web page
├── ml-latest-small/    # MovieLens dataset
└── requirements.txt    # Dependencies
```

## Run Locally
```bash
git clone https://github.com/ksh-0037/movie-recommender.git
cd movie-recommender
pip install -r requirements.txt
python app.py
```
Then open http://127.0.0.1:5000

## Dataset
[MovieLens ml-latest-small](https://grouplens.org/datasets/movielens/latest/): 9,742 movies and about 100,000 ratings. Its usage terms are in `ml-latest-small/README.txt`.

F. Maxwell Harper and Joseph A. Konstan. 2015. The MovieLens Datasets: History and Context. ACM Transactions on Interactive Intelligent Systems 5, 4.

## Limitations
- Uses only genres and ratings, not plot, cast or director
- Does not learn each user's personal taste
- Movies outside the dataset can't be found

## Future Improvements
- Suggest titles while the user is typing
- Add collaborative filtering using user ratings
- Show movie posters

## Author
**Kshitija Raskar**, [@ksh-0037](https://github.com/ksh-0037)
