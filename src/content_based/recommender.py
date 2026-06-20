import pandas as pd
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load data
df = pd.read_csv("Data/movies.csv")

# Create embeddings
model = SentenceTransformer("all-MiniLM-L6-v2")
embeddings = model.encode(df["overview"].fillna("").tolist())

# Calculate similarity
similarity_matrix = cosine_similarity(embeddings)

def recommend(movie_name):

    # Find movie index
    idx = df[df["title"] == movie_name].index[0]

    # Get similarity scores
    scores = list(enumerate(similarity_matrix[idx]))

    # Sort highest first
    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    print(f"\nMovies similar to {movie_name}:\n")

    for movie in scores[1:6]:
        print(df.iloc[movie[0]]["title"])

# Test
recommend("Karuppu")