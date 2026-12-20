# Resume Skill Matcher

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)
![Tests](https://img.shields.io/badge/tests-unittest-blue)

A dependency-free Python tool that compares the skills in a resume with the
skills requested in a job description. It normalises common aliases such as
**ML**, **GenAI**, **sklearn** and **RESTful APIs**, then reports a match
score, matched skills and skills to learn or highlight.

## Why I built it

As a fresher applying for AI and software roles, I wanted a quick, transparent
way to check whether my resume actually mentions the skills a job description
asks for. Unlike a black-box score, this tool shows exactly which terms were
matched and which were missing.

## Features

- Extracts technical skills from plain-text resumes and job descriptions
- Normalises aliases to canonical skill names
- Calculates a percentage match score
- Lists matched, missing and additional skills
- Supports human-readable and JSON output
- Includes sample input files and unit tests
- Uses only the Python standard library

## Quick start

```bash
git clone https://github.com/tejaagannerla/resume-skill-matcher.git
cd resume-skill-matcher
python matcher.py samples/resume.txt samples/job-description.txt
```

Example output:

```text
Match score: 66.7%
Matched skills: Flask, Git, Machine Learning, NLP, Python, SQL
Missing skills: Generative AI, Large Language Models, REST APIs
Additional resume skills: Android Studio, C#, CSS, Data Structures, Deep Learning, GitHub, HTML, Java, JavaScript, MongoDB, MySQL, NumPy, Pandas, TensorFlow, Unity, scikit-learn
```

For JSON output:

```bash
python matcher.py samples/resume.txt samples/job-description.txt --json
```

## How it works

1. `extract_skills()` searches normalised text for each skill and its aliases.
2. `compare()` intersects the resume and job-description skill sets.
3. The score is `matched job skills / total detected job skills × 100`.
4. The CLI prints the result as text or JSON.

## Run the tests

```bash
python -m unittest discover -s tests -v
```

## Project structure

```text
resume-skill-matcher/
├── matcher.py
├── samples/
│   ├── resume.txt
│   └── job-description.txt
└── tests/
    └── test_matcher.py
```

## Future improvements

- PDF and DOCX resume parsing
- Weighted scoring for required versus preferred skills
- TF-IDF similarity for project descriptions
- A small web interface

## Author

**Gannerla Nikhil Teja** · [GitHub](https://github.com/tejaagannerla) ·
[LinkedIn](https://www.linkedin.com/in/gannerla-nikhil-teja-202509308)
