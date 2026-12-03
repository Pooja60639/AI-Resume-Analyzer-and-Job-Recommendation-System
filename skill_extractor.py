import csv
import re
from pathlib import Path
from text_cleaner import clean_text

DATA = Path(__file__).parent / 'data' / 'skill_dictionary.csv'

def load_skills():
    with DATA.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))

def extract_skills(text):
    normalized = clean_text(text)
    found = []
    for item in load_skills():
        terms = [item['skill']] + [a.strip() for a in item['aliases'].split('|') if a.strip()]
        for term in terms:
            term = clean_text(term)
            if re.search(r'(?<![\w+#.])' + re.escape(term) + r'(?![\w+#.])', normalized):
                found.append(item['skill'])
                break
    return sorted(set(found), key=str.casefold)

def grouped_skills(found):
    groups = {}
    for item in load_skills():
        if item['skill'] in found:
            groups.setdefault(item['category'], []).append(item['skill'])
    return groups
