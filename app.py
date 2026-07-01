from flask import Flask, request, render_template
import os
from ats_logic import extract_pdf_text, calculate_ats_score

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/result', methods = ['POST'])
def result():
    resume_file = request.files.get('resume')
    job_description = request.form.get('job_description', '').strip()

    if not resume_file or resume_file.filename == '':
        return render_template('index.html', error = 'Please upload a resume PDF.')

    if not resume_file.filename.endswith('.pdf'):
        return render_template('index.html', error = 'Only PDF files are supported.')

    if not job_description:
        return render_template('index.html', error = 'Please paste a job description.')


    filepath = os.path.join(app.config['UPLOAD_FOLDER'], resume_file.filename)
    resume_file.save(filepath)

    resume_text = extract_pdf_text(filepath)
    result = calculate_ats_score(resume_text, job_description)

    return render_template('result.html', result = result)

if __name__ == '__main__':
    app.run(debug = True)

