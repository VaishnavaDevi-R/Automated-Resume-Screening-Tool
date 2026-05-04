import spacy
import re

nlp = spacy.load("en_core_web_sm")

SKILLS = [
    "python", "sql", "excel", "power bi",
    "machine learning", "data analysis",
    "numpy", "pandas"
]

def extract_skills(text):
    text = text.lower()
    found = []

    for skill in SKILLS:
        if skill in text:
            found.append(skill)

    return list(set(found))

def extract_experience(text):
    match = re.search(r'(\d+)\+?\s*(years|yrs)', text.lower())
    if match:
        return int(match.group(1))
    return 0