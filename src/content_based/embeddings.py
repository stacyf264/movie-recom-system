import pandas as pd
from sentence_transformers import SentenceTransformer

# Load movie data
df = pd.read_csv("Data/movies.csv")

# Load pretrained model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Convert movie overviews into embeddings
embeddings = model.encode(df["overview"].fillna("").tolist())

print("Number of movies:", len(df))
print("Embedding shape:", embeddings.shape)