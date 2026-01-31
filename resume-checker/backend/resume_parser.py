import PyPDF2
import re
import spacy
nlp = spacy.load('en_core_web_sm')

def extract_text_from_pdf(file):
    reader = PyPDF2.PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

def extract_skills(text):
    doc = nlp(text)
    skills = []
    for token in doc:
        if token.pos_ in ['NOUN', 'PROPN'] and len(token.text) > 2:
            skills.append(token.text.lower())
    return list(set(skills))

def extract_resume_data(file):
    text = extract_text_from_pdf(file)
    skills = extract_skills(text)
    return text, skills