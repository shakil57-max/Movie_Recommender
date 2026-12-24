🎬 Movie Recommender System
Course: Professional Training – Intermediate Level (PT2)
Course Code: YN3012170034
Institution: Yunnan University, China

📌 Project Overview
This is a complete full-stack Web Application integrated with Machine Learning. The system recommends movies to users based on Collaborative Filtering (SVD) and allows users to search for movies by Title or Genre. It fetches real movie posters using the TMDB API.

🚀 Technologies Used
Frontend: HTML5, CSS3, JavaScript (Custom Dark Theme UI)

Backend: Python (Flask), Flask-CORS

Machine Learning: Scikit-Surprise (SVD Algorithm), Pandas, NumPy

Database: SQLite (used locally and within Docker for movie metadata)

Deployment: Docker, Docker Compose (Nginx for frontend)

External API: TMDB API (for movie posters)

🧠 Machine Learning Component
The core ML model is a Matrix Factorization (SVD) model trained on the MovieLens ml-latest-small dataset.

Dataset: 100,836 ratings from 610 users on 9,742 movies.

Train/Test Split: 80% Training / 20% Testing

Evaluation Metrics:

RMSE: 0.8775

MAE: 0.6742

Functionality: Predicts user ratings for unseen movies and recommends the top 5 highest-rated movies.

🐳 Docker Architecture
The application is fully containerized using Docker Compose with 3 mandatory services:

movie_frontend: Nginx serving the static HTML/CSS/JS frontend on port 3000.

movie_backend: Python Flask API running on port 5000, handling ML inference and TMDB API calls.

movie_db: PostgreSQL database running on port 5432 (used for container communication and metadata readiness).

🛠️ Installation & Execution (How to Run)
Prerequisites
Docker and Docker Compose installed.

Python 3.10+ (if running locally without Docker).

🚀 Run with Docker (Recommended)
Clone the repository:
git clone https://github.com/YOUR_USERNAME/movie-recommender-pt2.git
cd movie-recommender-pt2

Build and start the containers:
docker compose up --build

Access the application:

Frontend UI: http://localhost:3000

Backend API: http://localhost:5000

💻 Run Locally (Without Docker)
Create virtual environment and activate:
python -m venv venv
source venv/bin/activate # On Windows: venv\Scripts\activate

Install dependencies:
pip install -r backend/requirements.txt

Generate the database and model:
cd backend
python db_setup.py
cd ../ml
python train.py

Run the backend:
cd ../backend
python app.py

Serve the frontend (in a new terminal):
cd frontend
python3 -m http.server 3000

🧪 Integration Tests
To verify that all components (Frontend, Backend, DB, ML) are communicating correctly, run:
python test_integration.py
(All tests should return ✅ Passed)

🎯 Features
Search by Title: e.g., "Inception" → Recommends similar Sci-Fi/Action movies.

Search by Genre: e.g., "Horror" → Recommends top 5 Horror movies based on SVD prediction.

Real-time Posters: Dynamically fetches movie posters via TMDB API.

Responsive UI: Beautiful dark-themed Netflix-style interface.

📂 Project Structure
movie-recommender/
├── backend/
│ ├── app.py
│ ├── db_setup.py
│ ├── Dockerfile
│ ├── movies.db
│ └── requirements.txt
├── frontend/
│ ├── Dockerfile
│ └── index.html
├── ml/
│ ├── model.pkl
│ ├── movies.pkl
│ └── train.py
├── docker-compose.yml
├── test_integration.py
└── README.md
