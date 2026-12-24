import requests
import time

def test_health_check():
    print("Testing Health Check API...")
    try:
        response = requests.get("http://localhost:5000/health")
        assert response.status_code == 200, "Health check failed"
        assert response.json()["status"] == "ok", "Health status not ok"
        print("✅ Health Check Passed!")
    except Exception as e:
        print(f"❌ Health Check Failed: {e}")

def test_database_movies():
    print("\nTesting Database Movies API...")
    try:
        response = requests.get("http://localhost:5000/movies")
        assert response.status_code == 200, "Failed to get movies"
        movies = response.json()
        assert len(movies) > 9000, f"Expected more than 9000 movies, got {len(movies)}"
        print(f"✅ Database Movies API Passed! (Found {len(movies)} movies)")
    except Exception as e:
        print(f"❌ Database Movies API Failed: {e}")

def test_ml_recommendation():
    print("\nTesting ML Recommendation API (Genre: Horror)...")
    try:
        response = requests.get("http://localhost:5000/similar_movies?query=Horror")
        assert response.status_code == 200, "Failed to get recommendations"
        data = response.json()
        assert "recommendations" in data, "No recommendations key in response"
        assert len(data["recommendations"]) == 5, "Expected 5 recommendations"
        print("✅ ML Recommendation API Passed! Top 5 Horror movies fetched.")
        
        print("\nTesting ML Recommendation API (Movie: Inception)...")
        response2 = requests.get("http://localhost:5000/similar_movies?query=Inception")
        assert response2.status_code == 200, "Failed to get movie recommendations"
        data2 = response2.json()
        assert len(data2["recommendations"]) == 5, "Expected 5 movie recommendations"
        print("✅ Movie Name Recommendation Passed! Top 5 movies fetched.")
        
    except Exception as e:
        print(f"❌ ML Recommendation API Failed: {e}")

if __name__ == "__main__":
    print("Starting Integration Tests...\n")
    time.sleep(1)
    test_health_check()
    test_database_movies()
    test_ml_recommendation()
    print("\nAll tests completed.")
