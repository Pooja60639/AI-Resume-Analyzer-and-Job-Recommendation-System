import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from text_cleaner import clean_text
from skill_extractor import extract_skills
from job_matcher import rank_roles
from resume_parser import extract_resume
from roadmap_generator import learning_roadmap

class ResumeTests(unittest.TestCase):
    def test_symbols(self):
        self.assertIn('c++', clean_text('C++ & C#'))
        self.assertIn('c#', clean_text('C++ & C#'))
    def test_skill_boundaries(self):
        self.assertIn('Python', extract_skills('Built a Python project'))
        self.assertNotIn('R', extract_skills('Research report'))
    def test_ranking(self):
        self.assertEqual(rank_roles('Python SQL Excel Pandas Power BI Statistics Tableau')[0]['role'], 'Data Analyst')
    def test_more_skills_help(self):
        base = next(r for r in rank_roles('Python SQL') if r['role'] == 'Data Analyst')['score']
        improved = next(r for r in rank_roles('Python SQL Excel Pandas Power BI') if r['role'] == 'Data Analyst')['score']
        self.assertGreater(improved, base)
    def test_docx(self):
        p = Path(__file__).resolve().parents[1] / 'sample_resumes' / 'NLP_Engineer.docx'
        self.assertIn('Transformers', extract_resume(p.name, p.read_bytes()))
    def test_bad_file(self):
        with self.assertRaises(ValueError):
            extract_resume('resume.exe', b'hello')
    def test_roadmap(self):
        self.assertEqual(len(learning_roadmap(['Docker','FastAPI'])), 2)
if __name__ == '__main__':
    unittest.main()
