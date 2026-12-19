"""
Movie Recommender - SVD Model Training Script
Course: YN3012170034 (PT2)
Dataset: MovieLens ml-latest-small
"""

import os
import pickle
import pandas as pd
from surprise import Dataset, Reader, SVD
from surprise.model_selection import train_test_split
from surprise import accuracy

# 1. Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data", "ml-latest-small")
RATINGS_PATH = os.path.join(DATA_DIR, "ratings.csv")
MOVIES_PATH = os.path.join(DATA_DIR, "movies.csv")
MODEL_PATH = os.path.join(BASE_DIR, "model.pkl")

# 2. Load data
print("Loading ratings...")
ratings_df = pd.read_csv(RATINGS_PATH)
print(f"  Total ratings: {len(ratings_df)}")
print(f"  Unique users: {ratings_df['userId'].nunique()}")
print(f"  Unique movies: {ratings_df['movieId'].nunique()}")

# 3. Preprocessing
ratings_df = ratings_df.dropna(subset=["userId", "movieId", "rating"])
reader = Reader(rating_scale=(0.5, 5.0))
data = Dataset.load_from_df(
    ratings_df[["userId", "movieId", "rating"]], reader
)

# 4. Train/Test split
print("Splitting train/test (80/20)...")
trainset, testset = train_test_split(data, test_size=0.2, random_state=42)
print(f"  Train size: {trainset.n_ratings}")
print(f"  Test size:  {len(testset)}")

# 5. Train SVD
print("Training SVD model...")
model = SVD(
    n_factors=50,
    n_epochs=20,
    lr_all=0.005,
    reg_all=0.02,
    random_state=42,
)
model.fit(trainset)
print("  Training done.")

# 6. Evaluate
print("Evaluating on test set...")
predictions = model.test(testset)
rmse = accuracy.rmse(predictions, verbose=False)
mae = accuracy.mae(predictions, verbose=False)
print(f"  RMSE: {rmse:.4f}")
print(f"  MAE:  {mae:.4f}")

# 7. Save model
with open(MODEL_PATH, "wb") as f:
    pickle.dump(model, f)
print(f"Model saved to: {MODEL_PATH}")

# 8. Save movies metadata for later use in backend
movies_df = pd.read_csv(MOVIES_PATH)
movies_out = os.path.join(BASE_DIR, "movies.pkl")
with open(movies_out, "wb") as f:
    pickle.dump(movies_df, f)
print(f"Movies metadata saved to: {movies_out}")
