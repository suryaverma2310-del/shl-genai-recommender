import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
file_path = r"D:\Gen_AI Dataset.xlsx"
df = pd.read_excel(file_path)

# Use text columns
df["text"] = df["Query"].astype(str)

# Vectorize
vectorizer = TfidfVectorizer(stop_words="english")
X = vectorizer.fit_transform(df["text"])

def recommend(query, top_k=5):
    q_vec = vectorizer.transform([query])
    scores = cosine_similarity(q_vec, X)[0]
    top_idx = scores.argsort()[-top_k:][::-1]

    return df.iloc[top_idx][["Query", "Assessment_url"]]

if __name__ == "__main__":
    user_query = "Looking for Java developer assessments"
    results = recommend(user_query)
    print(results)
