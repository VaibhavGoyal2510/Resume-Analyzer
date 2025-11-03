from fastapi import FastAPI, UploadFile, File
import pdfplumber
from app.skill_extractor import extract_skills
from app.recommender import recommend_skills, recommend_ml

app = FastAPI(title="Resume Analyzer API")

@app.get("/")
def home():
    return {"message": "Resume Analyzer API is running ✅"}

@app.post("/analyze_resume")
async def analyze_resume(file: UploadFile = File(...)):
    # Extract text from PDF
    with pdfplumber.open(file.file) as pdf:
        text = ""
        for page in pdf.pages:
            text += page.extract_text() or ""
    
    skills_found = extract_skills(text)
    recommended = recommend_skills(skills_found)
    
    rule_reco = recommend_skills(skills_found)
    ml_reco = recommend_ml(skills_found)


    return {
        "extracted_skills": skills_found,
        "recommended_skills": recommended,
        "rule_based_recommendations": rule_reco,
        "ml_based_recommendations": ml_reco
    }


# from app.recommender import recommend_ml

# ...
# skills_found = extract_skills(text)

# rule_reco = recommend_skills(skills_found)
# ml_reco = recommend_ml(skills_found)

# return {
#     "extracted_skills": skills_found,
#     "rule_based_recommendations": rule_reco,
#     "ml_based_recommendations": ml_reco
# }
