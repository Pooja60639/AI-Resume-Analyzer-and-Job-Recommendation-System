"""UI-layer tests: HTML builders must be well-formed, escape input, and only reflect backend values."""
import sys
import unittest
from html.parser import HTMLParser
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import ui_components as ui
from resume_parser import extract_resume
from skill_extractor import extract_skills, grouped_skills
from job_matcher import rank_roles
from roadmap_generator import learning_roadmap

VOID = {'circle', 'rect', 'path', 'polygon', 'polyline', 'line', 'ellipse', 'br', 'img', 'input'}


class Balance(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack, self.errors = [], []

    def handle_starttag(self, tag, attrs):
        if tag not in VOID:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        pass

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if not self.stack or self.stack[-1] != tag:
            self.errors.append(f'unexpected </{tag}> stack={self.stack[-3:]}')
        else:
            self.stack.pop()


def check(testcase, fragment):
    p = Balance()
    p.feed(fragment)
    testcase.assertEqual(p.errors, [])
    testcase.assertEqual(p.stack, [])
    testcase.assertNotIn('<script', fragment.lower())
    testcase.assertNotIn('\n    ', fragment)  # indented lines would turn into a markdown code block


class UiTests(unittest.TestCase):
    samples = Path(__file__).resolve().parents[1] / 'sample_resumes'

    def analyses(self):
        for f in sorted(self.samples.glob('*.docx')):
            text = extract_resume(f.name, f.read_bytes())
            yield f.name, text, extract_skills(text), rank_roles(text)

    def test_all_fragments_for_all_samples_and_roles(self):
        n = 0
        for name, text, skills, results in self.analyses():
            for sel in results:
                frags = [ui.dashboard_overview(sel['role'], sel, len(skills), results[0]), ui.skill_gap_card(sel),
                         ui.job_card(1, sel, True), ui.job_card(2, sel, False),
                         ui.roadmap_timeline(learning_roadmap(sel['missing'])), ui.file_card(name, 1234567, 'Analysis complete')]
                for fr in frags:
                    check(self, fr)
                n += 1
            groups = grouped_skills(skills)
            check(self, ui.category_cards(groups, len(skills)))
            for role in results:  # displayed values come straight from the backend
                card = ui.job_card(1, role, False)
                self.assertIn(f"{role['score']}%", card)
                self.assertIn(role['role'], card)
        self.assertGreater(n, 0)

    def test_static_fragments(self):
        for page in ui.PAGES:
            check(self, ui.page_header(page))
        for fr in (ui.sidebar_brand(), ui.sidebar_status(None, 'Data Analyst', None), ui.sidebar_status('a.pdf', 'Data Analyst', 55.5),
                   ui.step_label(1, 'a', 'b'), ui.upload_hint(), ui.section('t', 's', 'map'), ui.notice('x'),
                   ui.alert('boom'), ui.empty_state('a', 'b', show_steps=True), ui.loader('cv.pdf'),
                   ui.additional_skills(['Docker']), ui.chips([], 'success', 'check', 'None detected')):
            check(self, fr)

    def test_escaping(self):
        evil = '<img src=x onerror=alert(1)>.pdf'
        out = ui.file_card(evil, 10, 'ok') + ui.loader(evil) + ui.sidebar_status(evil, '<b>', 1)
        self.assertNotIn('<img', out)
        self.assertIn('&lt;img', out)

    def test_helpers(self):
        self.assertEqual(ui.format_bytes(512), '512 B')
        self.assertEqual(ui.format_bytes(2048), '2.0 KB')
        self.assertEqual(ui.format_bytes(3 * 1024 * 1024), '3.00 MB')
        self.assertEqual(ui.score_band(70)[0], 'success')
        self.assertEqual(ui.score_band(40)[0], 'warn')
        self.assertEqual(ui.score_band(39.9)[0], 'danger')

    def test_ring_edge_values(self):
        for s in (0, 100.0, 57.1):
            check(self, ui.ring(s, 'success'))


if __name__ == '__main__':
    unittest.main()
