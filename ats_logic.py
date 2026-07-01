import pdfplumber
import string
import nltk
from nltk.corpus import stopwords

TECH_WHITELIST = {
    'sql', 'aws', 'gcp', 'azure', 'api', 'cloud', 'css', 'html',
    'git', 'github', 'docker', 'kubernetes', 'linux', 'rest',
    'nosql', 'json', 'xml', 'ci', 'cd'
}

stop_words = set(stopwords.words('english'))

def extract_pdf_text(filepath):
    with pdfplumber.open('test resume.pdf') as pdf:
        full_text = ""
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                full_text += page_text +"\n"
    return full_text

def clean_text(text):
    text = text.lower()
    text = text.replace('-', ' ')
    text = text.replace('/', ' ')
    text = text.translate(str.maketrans('', '', string.punctuation))
    return text

def extract_keywords(text):
    text = clean_text(text)
    words = text.split()
    tagged = nltk.pos_tag(words)
    keywords = [word for word, tag in tagged if tag in ('NN', 'NNS') or word in TECH_WHITELIST]
    return keywords

def calculate_ats_score(resume_text, jd_text):
    resume_words = set(clean_text(resume_text).split())
    jd_keywords = extract_keywords(jd_text)
    found_keywords = [word for word in jd_keywords if word in resume_words]
    missing_keywords = [word for word in jd_keywords if word not in resume_words]
    if len(jd_keywords) == 0:
        score = 0
    else:
        score = (len(found_keywords) / len(jd_keywords)) * 100

    return {
        'score': round(score, 2),
        'found_keywords': found_keywords,
        'missing_keywords': missing_keywords,
        'total_keywords': len(jd_keywords)
    }
