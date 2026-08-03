from logic import extract_resume, extract_jd, evaluate
from reader import read_file

if __name__ == "__main__":

    resume_text = read_file("sheetal.pdf")

    jd_text = """As a Full Stack Developer, you will build and maintain both the front-end and back-end of our web applications.

Key responsibilities:

1. Develop responsive front-end interfaces using JavaScript and React
2. Build and maintain server-side logic and APIs using Node.js
3. Design and manage databases using MongoDB
4. Integrate front-end and back-end components into complete, working features
5. Write clean, reusable, and well-documented code
6. Debug, test, and optimize applications for performance and scalability
Skill(s) required
JavaScript
MongoDB
Node.js
React
Earn certifications in these skills
Learn Node.JS using Javascript
Learn Software Testing using Javascript
Learn Node.JS
Learn ReactJS
Who can apply

Only those candidates can apply who:

1. have minimum 1 years of experience

Other requirements
1. Proficiency in JavaScript, React, Node.js, and MongoDB

2. Understanding of full-stack architecture, REST APIs, and databases

3. Strong problem-solving skills and ability to work independently

Salary
Annual CTC: ₹ 3,00,000 - 6,00,000 /year

Perks
5 days a week
Number of openings
5
"""

    # Extract structured data
    resume = extract_resume(resume_text)
    jd = extract_jd(jd_text)

    # Evaluate resume
    result = evaluate(resume, jd)
    print(result)

    # Display Results
    print("\n========== Resume Evaluation ==========\n")

    print(f"Candidate Name : {result.name}")
    print(f"ATS Score      : {result.ats_score}%")

    print("\nMatched Skills:")
    for skill in result.matched_skills:
        print(f"✓ {skill}")

    print("\nMissing Skills:")
    for skill in result.missing_skills:
        print(f"✗ {skill}")

    print("\nSuggestions:")
    for suggestion in result.suggestions:
        print(f"- {suggestion}")