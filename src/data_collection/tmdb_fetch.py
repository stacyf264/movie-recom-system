import os
import requests
import pandas as pd
from dotenv import load_dotenv

# Load variables from .env
load_dotenv()

# Read API key
API_KEY = os.getenv("TMDB_API_KEY")

# Store all movies
movies = []

# Fetch first 5 pages of popular movies
for page in range(1, 6):

    url = "https://api.themoviedb.org/3/movie/popular"

    params = {
        "api_key": API_KEY,
        "language": "en-US",
        "page": page
    }

    response = requests.get(url, params=params)

    data = response.json()

    for movie in data["results"]:
        movies.append({
            "id": movie["id"],
            "title": movie["title"],
            "overview": movie["overview"],
            "release_date": movie["release_date"],
            "vote_average": movie["vote_average"]
        })

# Convert to DataFrame
df = pd.DataFrame(movies)

# Save CSV
df.to_csv("Data/movies.csv", index=False)

print(f"Saved {len(df)} movies!")