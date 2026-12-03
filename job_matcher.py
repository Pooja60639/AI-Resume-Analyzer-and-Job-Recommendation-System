import csv
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from skill_extractor import extract_skills

PATH = Path(__file__).parent / 'data' / 'job_roles.csv'

def load_roles():
    with PATH.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))

def rank_roles(resume_text):
    roles = load_roles()
    detected = set(extract_skills(resume_text))
    # TF-IDF is computed over job-related skills only to avoid names and demographics.
    documents = [' '.join(sorted(detected))] + [r['required_skills'].replace('|', ' ') for r in roles]
    vectorizer = TfidfVectorizer(ngram_range=(1, 2), token_pattern=r'(?u)\b[\w+#.]+\b')
    vectors = vectorizer.fit_transform(documents)
    similarities = cosine_similarity(vectors[0:1], vectors[1:]).ravel()
    results = []
    for role, sim in zip(roles, similarities):
        required = [s.strip() for s in role['required_skills'].split('|')]
        matched = [s for s in required if s in detected]
        missing = [s for s in required if s not in detected]
        coverage = len(matched) / len(required) if required else 0
        # Transparent heuristic: 70% skill coverage + 30% TF-IDF similarity.
        score = round(100 * (0.7 * coverage + 0.3 * float(sim)), 1)
        results.append({**role, 'score': score, 'coverage': round(coverage * 100, 1), 'similarity': round(float(sim) * 100, 1), 'matched': matched, 'missing': missing})
    return sorted(results, key=lambda r: (-r['score'], r['role']))
