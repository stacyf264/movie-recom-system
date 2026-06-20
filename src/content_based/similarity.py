import pandas as pd
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

df = pd.read_csv("Data/movies.csv")

model = SentenceTransformer("all-MiniLM-L6-v2")

embeddings = model.encode(
    df["overview"].fillna("").tolist()
)

similarity_matrix = cosine_similarity(embeddings)

print(similarity_matrix.shape)