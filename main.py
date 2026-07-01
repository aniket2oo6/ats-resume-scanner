from ats_logic import extract_pdf_text, calculate_ats_score

resume_text = extract_pdf_text('test resume.pdf')

fake_jd = """
We are looking for a Python Developer with strong communication skills.
The ideal candidate has experience in data analysis, machine learning,
and software development. Familiarity with SQL, Git, and cloud platforms
such as AWS is a plus. Strong problem-solving skills and teamwork are essential.
"""

result = calculate_ats_score(resume_text, fake_jd)

print(f"ATS Score: {result['score']}%")
print(f"Found: {result['found_keywords']}")
print(f"Missing: {result['missing_keywords']}")
print(f"Total JD keywords: {result['total_keywords']}")

