import pandas as pd
from sentence_transformers import SentenceTransformer, util

# Load dataset
file_path = r"D:\Gen_AI Dataset.xlsx"
df = pd.read_excel(file_path)

df["text"] = df["Query"].astype(str)

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Create embeddings
corpus_embeddings = model.encode(df["text"].tolist(), convert_to_tensor=True)

def recommend(query, top_k=5):
    query_embedding = model.encode(query, convert_to_tensor=True)
    scores = util.cos_sim(query_embedding, corpus_embeddings)[0]
    top_idx = scores.argsort(descending=True)[:top_k]
    return df.iloc[top_idx][["Query", "Assessment_url"]]

if __name__ == "__main__":
    user_query = "Looking for Java developer assessments"
    print(recommend(user_query))
