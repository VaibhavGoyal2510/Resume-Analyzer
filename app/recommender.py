import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.neighbors import NearestNeighbors

# Load dataset
df = pd.read_csv("app/models/job_roles.csv")

# Prepare skills text for model
skills_text = df["essential_skills"].tolist()
vectorizer = TfidfVectorizer(token_pattern=r"(?u)\b\w+\b")
X = vectorizer.fit_transform(skills_text)

# ML Model: Nearest Neighbors to find closest job role
model = NearestNeighbors(n_neighbors=1, metric="cosine")
model.fit(X)

def recommend_ml(skills_found):
    if not skills_found:
        return []

    text = " ".join(skills_found)
    text_vec = vectorizer.transform([text])

    _, idx = model.kneighbors(text_vec)
    role_row = df.iloc[idx[0][0]]

    recommended = role_row["essential_skills"].split(", ")
    return list(set(recommended) - set(skills_found))



recommendation_map = {
    "python": ["numpy", "pandas", "fastapi"],
    "machine learning": ["tensorflow", "pytorch", "data analysis"],
    "docker": ["kubernetes"],
    "flask": ["fastapi"]
}

def recommend_skills(skills):
    recommended = set()
    for skill in skills:
        if skill in recommendation_map:
            recommended.update(recommendation_map[skill])
    
    return list(recommended - set(skills))
