import os
import pickle
import pandas as pd
import sqlite3
import requests
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

COMMON_GENRES = ["Action", "Adventure", "Animation", "Comedy", "Crime", "Documentary",
                 "Drama", "Family", "Fantasy", "History", "Horror", "Music", "Mystery",
                 "Romance", "Science Fiction", "Sci-Fi", "TV Movie", "Thriller", "War", "Western"]

TMDB_API_KEY = os.environ.get("TMDB_API_KEY", ""

TMDB_API_KEY = "e9de252897a989bf2e546cd0112ba44f"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ML_DIR = os.path.join(BASE_DIR, "..", "ml")
MODEL_PATH = os.path.join(ML_DIR, "model.pkl")
RATINGS_PATH = os.path.join(ML_DIR, "data", "ml-latest-small", "ratings.csv")
DB_PATH = os.path.join(BASE_DIR, "movies.db")

print("Loading model and database...")
with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

conn = sqlite3.connect(DB_PATH)
movies_df = pd.read_sql_query("SELECT * FROM movies", conn)
conn.close()

ratings_df = pd.read_csv(RATINGS_PATH)
print(f"Loaded {len(movies_df)} movies from database.")

def get_poster_url(title):
    try:
        clean_title = title.split('(')[0].strip()
        if clean_title.startswith("The "):
            clean_title = clean_title[4:]
        search_url = f"https://api.themoviedb.org/3/search/movie?api_key={TMDB_API_KEY}&query={clean_title}"
        response = requests.get(search_url).json()
        if response.get('results') and len(response['results']) > 0:
            poster_path = response['results'][0].get('poster_path')
            if poster_path:
                return f"https://image.tmdb.org/t/p/w500{poster_path}"
    except Exception as e:
        print("TMDB Error:", e)
    return "https://via.placeholder.com/500x750?text=No+Poster"

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})

# Read all movies
@app.route("/movies", methods=["GET"])
def get_movies():
    movies = movies_df[["movieId", "title", "genres"]].to_dict(orient="records")
    return jsonify(movies)

# Create a new movie
@app.route("/movies", methods=["POST"])
def add_movie():
    data = request.json
    if not data or "title" not in data or "genres" not in data:
        return jsonify({"error": "Missing title or genres"}), 400

    new_id = int(movies_df["movieId"].max()) + 1
    new_movie = {"movieId": new_id, "title": data["title"], "genres": data["genres"]}

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO movies (movieId, title, genres) VALUES (?, ?, ?)", 
                   (new_id, data["title"], data["genres"]))
    conn.commit()
    conn.close()

    return jsonify({"message": "Movie added successfully", "movie": new_movie}), 201

# Delete a movie
@app.route("/movies/<int:movie_id>", methods=["DELETE"])
def delete_movie(movie_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM movies WHERE movieId = ?", (movie_id,))
    movie = cursor.fetchone()
    if not movie:
        conn.close()
        return jsonify({"error": "Movie not found"}), 404

    cursor.execute("DELETE FROM movies WHERE movieId = ?", (movie_id,))
    conn.commit()
    conn.close()

    return jsonify({"message": f"Movie with ID {movie_id} deleted successfully"}), 200

# Search logic
@app.route("/similar_movies", methods=["GET"])
def similar_movies():
    query = request.args.get("query", "").strip()
    if not query:
        return jsonify({"error": "No search query provided"}), 400
    if len(query) > 100:
        return jsonify({"error": "Search query is too long"}), 400
    
    
    is_genre_search = any(g.lower() in query.lower() for g in COMMON_GENRES)
    result = []
    
    if is_genre_search:
        matched_genre = next((g for g in COMMON_GENRES if g.lower() in query.lower()), None)
        genre_movies = movies_df[movies_df['genres'].str.contains(matched_genre, case=False, na=False)]
        candidates = genre_movies['movieId'].tolist()
        predictions = [(mid, model.predict(uid=1, iid=mid).est) for mid in candidates]
        predictions.sort(key=lambda x: x[1], reverse=True)
        
        for mid, est in predictions[:5]:
            row = movies_df[movies_df["movieId"] == mid].iloc[0]
            result.append({
                "movieId": int(mid), "title": row["title"], "genres": row["genres"],
                "poster_url": get_poster_url(row["title"])
            })
        return jsonify({"query_movie": f"Genre: {matched_genre}", "recommendations": result})
        
    else:
        matches = movies_df[movies_df['title'].str.contains(query, case=False, na=False)]
        if matches.empty:
            return jsonify({"error": "Movie not found"}), 404
        
        target_movie = matches.iloc[0]
        target_id = target_movie['movieId']
        target_genres = target_movie['genres'].split('|')
        
        candidates = movies_df[movies_df["movieId"] != target_id]["movieId"].tolist()
        predictions = [(mid, model.predict(uid=1, iid=mid).est) for mid in candidates]
        predictions.sort(key=lambda x: x[1], reverse=True)
        
        genre_matches = []
        for mid, est in predictions:
            row = movies_df[movies_df["movieId"] == mid].iloc[0]
            if any(g in row['genres'].split('|') for g in target_genres):
                genre_matches.append((mid, est, row))
                if len(genre_matches) == 5: break
                    
        if len(genre_matches) < 5:
            for mid, est in predictions:
                if mid not in [x[0] for x in genre_matches]:
                    row = movies_df[movies_df["movieId"] == mid].iloc[0]
                    genre_matches.append((mid, est, row))
                    if len(genre_matches) == 5: break

        for mid, est, row in genre_matches:
            result.append({
                "movieId": int(mid), "title": row["title"], "genres": row["genres"],
                "poster_url": get_poster_url(row["title"])
            })
        return jsonify({"query_movie": target_movie['title'], "recommendations": result})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
