from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer('all-MiniLM-L6-v2')

def compute_relevance(resume_text, jd_text, resume_skills, jd_skills):
    embeddings = model.encode([resume_text, jd_text])
    similarity = util.cos_sim(embeddings[0], embeddings[1]).item()
    score = round(similarity * 100, 2)

    if score >= 80:
        verdict = "High"
    elif score >= 60:
        verdict = "Medium"
    else:
        verdict = "Low"

    return score, verdict