skills_db = [
    "python", "machine learning", "deep learning", "numpy", "pandas",
    "flask", "fastapi", "mongodb", "postgresql", "docker", "kubernetes","node.js",
    "git", "aws", "linux", "data analysis", "nlp", "tensorflow", "pytorch"
]

def extract_skills(text):
    found = []
    text = text.lower()

    for skill in skills_db:
        if skill in text:
            found.append(skill)

    return list(set(found))
