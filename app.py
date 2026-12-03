import hashlib
import json
from datetime import datetime, timezone

import pandas as pd
import streamlit as st

from resume_parser import extract_resume
from skill_extractor import extract_skills, grouped_skills
from job_matcher import rank_roles, load_roles
from roadmap_generator import learning_roadmap

import ui_theme
import ui_components as ui
from ui_charts import roles_bar

st.set_page_config(page_title='AI Resume Analyzer', page_icon='📄', layout='wide', initial_sidebar_state='expanded')
ui_theme.inject(st)

DISCLAIMER = ('Scores are heuristic estimates, not recruiter decisions. Missing keywords do not prove missing ability. '
              'Protected personal attributes are not used for scoring.')


def md(html):
    st.markdown(html, unsafe_allow_html=True)


# ------------------------------------------------------------------ sidebar navigation
st.sidebar.markdown(ui.sidebar_brand(), unsafe_allow_html=True)
page = st.sidebar.radio('Navigation', ui.PAGES, key='nav_page', label_visibility='collapsed')

md(ui.page_header(page))

# ------------------------------------------------------------------ setup: target role + upload
role_names = [r['role'] for r in load_roles()]
col_role, col_upload = st.columns([1, 1.7], gap='large')
with col_role:
    md(ui.step_label(1, 'Target role', 'Choose the job to benchmark against'))
    target = st.selectbox('Choose your target job role', role_names, key='target_role')
with col_upload:
    md(ui.step_label(2, 'Upload resume', 'Drag & drop or browse for a file'))
    file = st.file_uploader('Upload your resume (PDF or DOCX, maximum 5 MB)', type=['pdf', 'docx'],
                            key='resume_file', label_visibility='collapsed')
    md(ui.upload_hint())

status_slot = st.empty()
loader_slot = st.empty()

# ------------------------------------------------------------------ analysis (existing backend, unchanged)
analysis = None
if file is not None:
    data = file.getvalue()
    sig = (file.name, len(data), hashlib.sha256(data).hexdigest())
    cached = st.session_state.get('analysis')
    if cached is not None and cached['sig'] == sig:
        analysis = cached
    else:
        loader_slot.markdown(ui.loader(file.name), unsafe_allow_html=True)
        try:
            text = extract_resume(file.name, data)
            skills = extract_skills(text)
            results = rank_roles(text)
            analysis = {'sig': sig, 'text': text, 'skills': skills, 'results': results, 'error': None}
        except Exception as exc:
            analysis = {'sig': sig, 'error': str(exc)}
        st.session_state['analysis'] = analysis
        loader_slot.empty()
    with status_slot.container():
        md(ui.file_card(file.name, len(data), 'Analysis complete' if analysis['error'] is None else 'Analysis failed',
                        ok=analysis['error'] is None))
else:
    st.session_state.pop('analysis', None)

ready = analysis is not None and analysis['error'] is None
selected = None
if ready:
    text, skills, results = analysis['text'], analysis['skills'], analysis['results']
    selected = next(r for r in results if r['role'] == target)

# sidebar status card (appears under the navigation menu)
st.sidebar.markdown(ui.sidebar_status(file.name if file is not None else None, target,
                                      selected['score'] if selected else None), unsafe_allow_html=True)


# ------------------------------------------------------------------ pages
def page_dashboard():
    md(ui.section('Overview', 'Target-role match and key numbers', 'dashboard'))
    md(ui.dashboard_overview(target, selected, len(skills), results[0]))
    md(ui.section('All role match scores', 'How your resume compares with every available role', 'trend'))
    st.plotly_chart(roles_bar(results, target), use_container_width=True, theme=None, config={'displayModeBar': False})
    md(ui.section('Target role skill gap', 'What you already have and what to add', 'target'))
    md(ui.skill_gap_card(selected))


def page_skills():
    md(ui.section('Skills for target role', f'Compared against {target}', 'target'))
    md(ui.skill_gap_card(selected))
    md(ui.section('Extracted skills', f'{len(skills)} technical skills detected, grouped by category', 'layers'))
    groups = grouped_skills(skills)
    if groups:
        md(ui.category_cards(groups, len(skills)))
    else:
        md(ui.alert('No dictionary skills detected. Check resume text and terminology.', 'warn'))


def page_jobs():
    md(ui.section('Top 3 recommended roles', 'Best-fit roles for your resume', 'briefcase'))
    md(ui.job_grid([ui.job_card(i, r, r['role'] == target) for i, r in enumerate(results[:3], 1)]))
    md(ui.section('All role match scores', 'Your selected target role is highlighted', 'trend'))
    st.plotly_chart(roles_bar(results, target), use_container_width=True, theme=None, config={'displayModeBar': False})
    with st.expander('View top roles as a table'):
        st.dataframe(pd.DataFrame([{'Job role': r['role'], 'Match score (%)': r['score']} for r in results[:3]]),
                     hide_index=True, use_container_width=True)


def page_roadmap():
    roadmap = learning_roadmap(selected['missing'])
    md(ui.section('Suggested learning roadmap', f'Priority skills to learn for {target}', 'map'))
    if roadmap:
        md(ui.roadmap_timeline(roadmap))
        if len(selected['missing']) > 4:
            md(ui.additional_skills(selected['missing'][4:]))
    else:
        md(ui.empty_state('You have every listed skill',
                          'All listed target skills were detected. Build projects and verify proficiency.', 'check'))
    report = {'generated_at_utc': datetime.now(timezone.utc).isoformat(), 'target_role': target,
              'match_score_percent': selected['score'],
              'method': '70% keyword skill coverage + 30% TF-IDF cosine similarity',
              'detected_skills': skills, 'matched_skills': selected['matched'], 'missing_skills': selected['missing'],
              'top_three_roles': [{'role': r['role'], 'score': r['score']} for r in results[:3]],
              'roadmap': roadmap, 'disclaimer': 'Educational estimate, not a hiring decision.'}
    md(ui.section('Report', 'Download your analysis or review the extracted text', 'download'))
    st.download_button('Download analysis report (JSON)', json.dumps(report, indent=2),
                       file_name='resume_analysis.json', mime='application/json')
    st.write('')
    with st.expander('View extracted resume text'):
        st.text_area('Extracted text', text, height=220)


PAGE_FUNCS = {'Dashboard': page_dashboard, 'Skills Analysis': page_skills,
              'Job Matches': page_jobs, 'Roadmap & Report': page_roadmap}

if file is None:
    md(ui.empty_state('Upload a resume to get started',
                      'Upload a resume to view skill extraction, role rankings, skill gaps and a learning roadmap.',
                      'upload', show_steps=True))
elif not ready:
    md(ui.alert(f"Could not analyze the resume: {analysis['error']}", 'err'))
else:
    try:
        PAGE_FUNCS[page]()
    except Exception as exc:
        md(ui.alert(f'Could not analyze the resume: {exc}', 'err'))

md(ui.notice(DISCLAIMER))
