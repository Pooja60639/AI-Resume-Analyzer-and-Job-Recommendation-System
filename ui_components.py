"""Pure HTML builders for the redesigned UI.

These functions only *format* values produced by the existing backend
(rank_roles, extract_skills, grouped_skills, learning_roadmap). They never
compute, alter or invent analysis results.
"""
import math
from html import escape

from ui_theme import icon

PAGES = ['Dashboard', 'Skills Analysis', 'Job Matches', 'Roadmap & Report']

_PAGE_META = {
    'Dashboard': ('Dashboard', 'Your resume at a glance: role match, detected skills and best-fit roles.'),
    'Skills Analysis': ('Skills Analysis', 'Detected skills by category and how they compare with your target role.'),
    'Job Matches': ('Job Matches', 'Roles ranked by how well your resume matches their required skills.'),
    'Roadmap & Report': ('Roadmap & Report', 'A four-week plan for your missing skills, plus your downloadable report.'),
}

_CATEGORY_ICONS = {
    'Programming': 'code', 'Data': 'database', 'AI and ML': 'cpu',
    'Web and APIs': 'globe', 'Cloud and Tools': 'cloud',
}


def _join(*parts):
    return ''.join(p for p in parts if p)


def esc(value):
    return escape(str(value), quote=True)


def format_bytes(n):
    if n < 1024:
        return f'{n} B'
    if n < 1024 * 1024:
        return f'{n / 1024:.1f} KB'
    return f'{n / (1024 * 1024):.2f} MB'


def score_band(score):
    """Presentation-only colour band for an already-computed score."""
    if score >= 70:
        return 'success', 'Strong match'
    if score >= 40:
        return 'warn', 'Moderate match'
    return 'danger', 'Needs development'


# ---------------------------------------------------------------- layout
def sidebar_brand():
    return _join(
        '<div class="ra"><div class="ra-brand"><div class="ra-brand-logo">', icon('file', 22), '</div>',
        '<div><div class="ra-brand-name">AI Resume Analyzer</div>',
        '<div class="ra-brand-sub">Job Recommendation System</div></div></div>',
        '<div class="ra-nav-label">Navigation</div></div>')


def sidebar_status(filename, role, score):
    if filename is None:
        body = '<div class="k">Current analysis</div><div class="v">No resume uploaded</div><div class="s">Upload a PDF or DOCX to begin.</div>'
    else:
        body = _join('<div class="k">Current analysis</div>', f'<div class="v">{esc(filename)}</div>',
                     f'<div class="s">{esc(role)}' + (f' &middot; {esc(score)}% match' if score is not None else '') + '</div>')
    return _join('<div class="ra"><div class="ra-side-card">', body, '</div>',
                 '<div class="ra-side-foot">', icon('lock', 14),
                 '<span>Files are processed in memory and never stored.</span></div></div>')


def page_header(page):
    title, sub = _PAGE_META[page]
    return _join('<div class="ra"><div class="ra-pagehead"><div>', f'<h1>{esc(title)}</h1>', f'<p>{esc(sub)}</p></div>',
                 '<span class="ra-badge">', icon('shield', 14), 'No API key &middot; Processed in memory</span></div></div>')


def step_label(n, title, desc):
    return _join('<div class="ra"><div class="ra-step">', f'<div class="n">{n}</div>',
                 f'<div><div class="t">{esc(title)}</div><div class="d">{esc(desc)}</div></div></div></div>')


def upload_hint():
    return _join('<div class="ra"><div class="ra-hint">', icon('file', 14), '<span>Accepted: <b>PDF</b> or <b>DOCX</b></span>',
                 '<span>&middot;</span><span>Maximum <b>5 MB</b></span><span>&middot;</span><span>Selectable text only</span></div></div>')


def section(title, subtitle='', icon_name='layers'):
    sub = f'<p>{esc(subtitle)}</p>' if subtitle else ''
    return _join('<div class="ra"><div class="ra-section"><div class="ic">', icon(icon_name, 18), '</div>',
                 f'<div><h2>{esc(title)}</h2>{sub}</div></div></div>')


def notice(text):
    return _join('<div class="ra"><div class="ra-notice">', icon('info', 18), f'<span>{esc(text)}</span></div></div>')


def alert(message, kind='err'):
    ic = 'alert'
    return _join(f'<div class="ra"><div class="ra-alert {kind}">', icon(ic, 20), f'<div>{esc(message)}</div></div></div>')


def empty_state(title, text, icon_name='upload', show_steps=False):
    steps = ''
    if show_steps:
        steps = _join('<div class="ra-how">',
                      '<div class="it"><div class="n">STEP 1</div><div class="t">Pick a target role</div><div class="d">Choose the job you want to be measured against.</div></div>',
                      '<div class="it"><div class="n">STEP 2</div><div class="t">Upload your resume</div><div class="d">Drop a PDF or DOCX. Parsing and matching run in memory.</div></div>',
                      '<div class="it"><div class="n">STEP 3</div><div class="t">Review and improve</div><div class="d">See skill gaps, ranked roles and a four-week learning plan.</div></div>',
                      '</div>')
    return _join('<div class="ra"><div class="ra-card ra-empty"><div class="ic">', icon(icon_name, 30), '</div>',
                 f'<h3>{esc(title)}</h3><p>{esc(text)}</p>', steps, '</div></div>')


def loader(filename):
    return _join('<div class="ra"><div class="ra-card ra-loader"><div class="ra-spinner"></div><div>',
                 '<div class="t">Analyzing your resume&hellip;</div>',
                 f'<div class="d">{esc(filename)}</div>',
                 '<div class="steps"><span>Reading document</span><span>Detecting skills</span><span>Matching roles</span><span>Building roadmap</span></div>',
                 '</div><div class="track"><i></i></div></div></div>')


def file_card(filename, size_bytes, status, ok=True):
    ext = filename.rsplit('.', 1)[-1].upper() if '.' in filename else 'FILE'
    tone = 'success' if ok else 'danger'
    ic = 'check' if ok else 'x'
    return _join('<div class="ra"><div class="ra-card ra-file"><div class="ficon">', icon('file', 22), '</div>',
                 f'<div class="meta"><div class="name">{esc(filename)}</div>',
                 f'<div class="sub">{esc(ext)} document &middot; {esc(format_bytes(size_bytes))}</div></div>',
                 f'<span class="ra-pill ra-t-{tone}">', icon(ic, 14), f'{esc(status)}</span></div></div>')


# ---------------------------------------------------------------- atoms
def chip(text, tone='neutral', icon_name=None):
    ic = icon(icon_name, 14) if icon_name else ''
    return f'<span class="ra-chip ra-t-{tone}">{ic}{esc(text)}</span>'


def chips(items, tone='neutral', icon_name=None, empty='None'):
    if not items:
        return f'<span class="ra-empty-note">{esc(empty)}</span>'
    return '<div class="ra-chips">' + ''.join(chip(i, tone, icon_name) for i in items) + '</div>'


def progress(label, value, tone='primary', suffix='%'):
    pct = max(0, min(100, float(value)))
    return _join('<div class="ra-prog"><div class="row">', f'<span>{esc(label)}</span><span>{esc(value)}{suffix}</span></div>',
                 f'<div class="ra-bar"><i class="s-{tone}" style="width:{pct:.1f}%"></i></div></div>')


def ring(score, tone, size=168, stroke=14, font=34):
    pct = max(0.0, min(100.0, float(score)))
    r = (size - stroke) / 2
    c = 2 * math.pi * r
    filled = pct / 100 * c
    mid = size / 2
    return _join(f'<div class="ra-ringwrap" style="width:{size}px;height:{size}px">',
                 f'<svg width="{size}" height="{size}" viewBox="0 0 {size} {size}" role="img" aria-label="Match score {esc(score)} percent">',
                 f'<circle class="ra-ring-bg" cx="{mid}" cy="{mid}" r="{r}" stroke-width="{stroke}"/>',
                 f'<circle class="ra-ring-fg s-{tone}" cx="{mid}" cy="{mid}" r="{r}" stroke-width="{stroke}" '
                 f'stroke-dasharray="{filled:.2f} {c:.2f}" transform="rotate(-90 {mid} {mid})" style="--c:{c:.2f}"/></svg>',
                 f'<div class="ra-ringlabel"><b style="font-size:{font}px">{esc(score)}%</b><span>Match</span></div></div>')


def stat_card(label, value, hint, icon_name, tone='primary'):
    return _join(f'<div class="ra-stat"><div class="ic ra-t-{tone}">', icon(icon_name, 22), '</div><div>',
                 f'<div class="l">{esc(label)}</div><div class="v">{esc(value)}</div><div class="h">{esc(hint)}</div></div></div>')


# ---------------------------------------------------------------- dashboard
def dashboard_overview(target, selected, n_skills, top_role):
    """selected / top_role are dicts straight from rank_roles()."""
    score = selected['score']
    tone, band = score_band(score)
    found, total = len(selected['matched']), len(selected['matched']) + len(selected['missing'])
    hero = _join(
        '<div class="ra-card"><div class="ra-hero">', ring(score, tone),
        '<div class="ra-hero-body"><div class="eyebrow">Target role match</div>',
        f'<div class="role">{esc(target)}</div>',
        f'<span class="ra-pill ra-t-{tone}">{esc(band)}</span>',
        progress('Required skill coverage', selected['coverage'], 'primary'),
        progress('Keyword similarity (TF-IDF)', selected['similarity'], 'primary'),
        '<p>Estimated score = 70% required-skill coverage + 30% TF-IDF similarity. It is a heuristic, not a hiring decision.</p>',
        '</div></div></div>')
    stats = _join(
        '<div class="ra-statgrid">',
        stat_card('Technical skills detected', n_skills, 'Found in your resume', 'code', 'primary'),
        stat_card('Target skills found', f'{found}/{total}', f'Required for {target}', 'target', 'success' if found == total else 'warn'),
        stat_card('Best-matching role', f"{top_role['score']}%", top_role['role'], 'award', 'primary'),
        '</div>')
    return f'<div class="ra"><div class="ra-dash">{hero}{stats}</div></div>'


def skill_gap_card(selected):
    matched, missing = selected['matched'], selected['missing']
    return _join(
        '<div class="ra"><div class="ra-two">',
        '<div class="ra-card"><div class="ra-panel-title"><div class="t"><span class="dot ra-t-success">', icon('check', 16),
        f'</span>Skills found for target role</div><span class="ra-pill ra-t-success">{len(matched)}</span></div>',
        chips(matched, 'success', 'check', 'None detected'), '</div>',
        '<div class="ra-card"><div class="ra-panel-title"><div class="t"><span class="dot ra-t-danger">', icon('x', 16),
        f'</span>Missing skills for target role</div><span class="ra-pill ra-t-danger">{len(missing)}</span></div>',
        chips(missing, 'danger', 'x', 'No missing keywords detected'), '</div>',
        '</div></div>')


# ---------------------------------------------------------------- skills page
def category_cards(groups, total_skills):
    cards = []
    for category, names in groups.items():
        ic = _CATEGORY_ICONS.get(category, 'layers')
        cards.append(_join(
            '<div class="ra-card ra-cat"><div class="head"><div class="t"><span class="ic">', icon(ic, 17), '</span>',
            f'{esc(category)}</div><span class="ra-pill ra-t-primary">{len(names)}</span></div>',
            chips(names, 'neutral'),
            progress('Share of detected skills', round(100 * len(names) / total_skills) if total_skills else 0, 'primary'),
            '</div>'))
    return f'<div class="ra"><div class="ra-catgrid">{"".join(cards)}</div></div>'


# ---------------------------------------------------------------- job matches
def job_card(rank, r, is_target=False):
    tone, band = score_band(r['score'])
    total = len(r['matched']) + len(r['missing'])
    badges = f'<span class="ra-pill ra-t-{tone}">{esc(band)}</span>'
    if is_target:
        badges += '<span class="ra-pill ra-t-primary">' + icon('target', 13) + 'Your target</span>'
    return _join(
        f'<div class="ra-card ra-job{" target" if is_target else ""}"><div class="top"><div>',
        f'<span class="rank">#{rank}</span><h3>{esc(r["role"])}</h3><div class="badges">{badges}</div></div>',
        ring(r['score'], tone, size=96, stroke=9, font=19), '</div>',
        f'<p class="desc">{esc(r.get("description", ""))}</p>',
        progress('Skill coverage', r['coverage'], 'primary'),
        progress('Keyword similarity', r['similarity'], 'primary'),
        f'<div><div class="sub">Matched skills ({len(r["matched"])}/{total})</div>', chips(r['matched'], 'success', 'check', 'None detected'), '</div>',
        f'<div><div class="sub">Missing skills ({len(r["missing"])})</div>', chips(r['missing'], 'danger', None, 'No missing keywords detected'), '</div>',
        '</div>')


def job_grid(cards):
    return f'<div class="ra"><div class="ra-jobgrid">{"".join(cards)}</div></div>'


# ---------------------------------------------------------------- roadmap
def roadmap_timeline(roadmap):
    items = []
    for w in roadmap:
        items.append(_join(
            f'<div class="ra-week"><div class="dot"><small>Week</small>{esc(w["week"])}</div>',
            f'<div class="ra-card body"><div class="t">{esc(w["skill"])}</div><div class="d">{esc(w["task"])}</div></div></div>'))
    return f'<div class="ra"><div class="ra-timeline">{"".join(items)}</div></div>'


def additional_skills(missing_rest):
    return _join('<div class="ra"><div class="ra-card" style="margin-top:16px"><div class="ra-panel-title"><div class="t">',
                 'Additional skills to explore</div></div>', chips(missing_rest, 'warn'), '</div></div>')
