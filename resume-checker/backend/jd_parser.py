from resume_parser import extract_text_from_pdf, extract_skills

def extract_jd_data(file):
    text = extract_text_from_pdf(file)
    skills = extract_skills(text)
    return text, skills