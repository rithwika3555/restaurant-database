from flask import Flask, request, jsonify
from flask_cors import CORS
from resume_parser import extract_resume_data
from jd_parser import extract_jd_data
from match_engine import compute_relevance
from feedback import generate_feedback

app = Flask(__name__)
CORS(app)

@app.route('/evaluate', methods=['POST'])
def evaluate():
    resume_file = request.files['resume']
    jd_file = request.files['jd']

    resume_text, resume_skills = extract_resume_data(resume_file)
    jd_text, jd_skills = extract_jd_data(jd_file)

    score, verdict = compute_relevance(resume_text, jd_text, resume_skills, jd_skills)
    feedback = generate_feedback(resume_skills, jd_skills)

    return jsonify({
        'relevance_score': score,
        'verdict': verdict,
        'feedback': feedback,
        'missing_skills': list(set(jd_skills) - set(resume_skills))
    })

if __name__ == '__main__':
    app.run(debug=True)