def generate_feedback(resume_skills, jd_skills):
    missing = list(set(jd_skills) - set(resume_skills))
    if not missing:
        return "Your resume is well aligned with the job description."
    feedback = "Consider adding the following to your resume: " + ", ".join(missing)
    return feedback