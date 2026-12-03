"""Visual theme for the AI Resume Analyzer: CSS and inline SVG icons.

UI only. Nothing in this module touches parsing, matching or scoring.
"""

# Lucide-style icon bodies (inline SVG, no external requests).
_ICONS = {
    'dashboard': '<rect width="7" height="9" x="3" y="3" rx="1"/><rect width="7" height="5" x="14" y="3" rx="1"/><rect width="7" height="9" x="14" y="12" rx="1"/><rect width="7" height="5" x="3" y="16" rx="1"/>',
    'skills': '<path d="m3 17 2 2 4-4"/><path d="m3 7 2 2 4-4"/><path d="M13 6h8"/><path d="M13 12h8"/><path d="M13 18h8"/>',
    'briefcase': '<path d="M16 20V4a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/><rect width="20" height="14" x="2" y="6" rx="2"/>',
    'map': '<polygon points="3 6 9 3 15 6 21 3 21 18 15 21 9 18 3 21"/><line x1="9" x2="9" y1="3" y2="18"/><line x1="15" x2="15" y1="6" y2="21"/>',
    'upload': '<path d="M4 14.899A7 7 0 1 1 15.71 8h1.79a4.5 4.5 0 0 1 2.5 8.242"/><path d="M12 12v9"/><path d="m16 16-4-4-4 4"/>',
    'file': '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M10 9H8"/><path d="M16 13H8"/><path d="M16 17H8"/>',
    'check': '<circle cx="12" cy="12" r="10"/><path d="m9 12 2 2 4-4"/>',
    'alert': '<path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3"/><path d="M12 9v4"/><path d="M12 17h.01"/>',
    'x': '<circle cx="12" cy="12" r="10"/><path d="m15 9-6 6"/><path d="m9 9 6 6"/>',
    'trend': '<polyline points="22 7 13.5 15.5 8.5 10.5 2 17"/><polyline points="16 7 22 7 22 13"/>',
    'target': '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
    'code': '<path d="m16 18 6-6-6-6"/><path d="m8 6-6 6 6 6"/>',
    'database': '<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5V19A9 3 0 0 0 21 19V5"/><path d="M3 12A9 3 0 0 0 21 12"/>',
    'cpu': '<rect width="16" height="16" x="4" y="4" rx="2"/><rect width="6" height="6" x="9" y="9"/><path d="M15 2v2"/><path d="M15 20v2"/><path d="M2 15h2"/><path d="M2 9h2"/><path d="M20 15h2"/><path d="M20 9h2"/><path d="M9 2v2"/><path d="M9 20v2"/>',
    'globe': '<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/>',
    'cloud': '<path d="M17.5 19H9a7 7 0 1 1 6.71-9h1.79a4.5 4.5 0 1 1 0 9Z"/>',
    'download': '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" x2="12" y1="15" y2="3"/>',
    'shield': '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/>',
    'layers': '<polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 17 12 22 22 17"/><polyline points="2 12 12 17 22 12"/>',
    'clock': '<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>',
    'lock': '<rect width="18" height="11" x="3" y="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
    'info': '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/>',
    'award': '<circle cx="12" cy="8" r="6"/><path d="M15.477 12.89 17 22l-5-3-5 3 1.523-9.11"/>',
}


def icon(name, size=20, stroke=2):
    body = _ICONS.get(name, _ICONS['layers'])
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="{stroke}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{body}</svg>')


def _mask(name):
    """CSS data-URI so sidebar nav items can show an icon via CSS mask."""
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="black" stroke-width="2" '
           f'stroke-linecap="round" stroke-linejoin="round">{_ICONS[name]}</svg>')
    svg = svg.replace('<', '%3C').replace('>', '%3E').replace('"', "'").replace('#', '%23')
    return f'url("data:image/svg+xml,{svg}")'


_NAV_ICONS = ['dashboard', 'skills', 'briefcase', 'map']
_NAV_CSS = '\n'.join(
    f'[data-testid="stSidebar"] div[role="radiogroup"] > label:nth-of-type({i})::before'
    f'{{-webkit-mask-image:{_mask(n)};mask-image:{_mask(n)};}}'
    for i, n in enumerate(_NAV_ICONS, 1)
)

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
:root{
  --ra-bg:#F5F6FA; --ra-card:#FFFFFF; --ra-border:#E6E8F0; --ra-text:#0F172A; --ra-muted:#64748B;
  --ra-primary:#4F46E5; --ra-primary-2:#7C3AED; --ra-primary-soft:#EEF2FF;
  --ra-success:#059669; --ra-success-soft:#ECFDF5; --ra-warn:#D97706; --ra-warn-soft:#FFFBEB;
  --ra-danger:#E11D48; --ra-danger-soft:#FFF1F2; --ra-slate-soft:#F1F5F9;
  --ra-radius:16px; --ra-shadow:0 1px 2px rgba(15,23,42,.04),0 6px 20px rgba(15,23,42,.06);
  --ra-font:'Inter',-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif;
}
html body .stApp{background:var(--ra-bg);font-family:var(--ra-font);color:var(--ra-text);}
html body .stApp button,html body .stApp input,html body .stApp textarea{font-family:var(--ra-font);}
.ra,.ra *{font-family:var(--ra-font);box-sizing:border-box;}
header[data-testid="stHeader"]{background:transparent;}
[data-testid="stAppDeployButton"],.stDeployButton,#MainMenu,footer{visibility:hidden;display:none;}
.block-container{padding-top:2rem;padding-bottom:3rem;max-width:1280px;}

/* ---------- Sidebar ---------- */
[data-testid="stSidebar"]{background:#0B1220;border-right:1px solid rgba(255,255,255,.06);}
[data-testid="stSidebar"] *{color:#CBD5E1;}
[data-testid="stSidebar"] .block-container,[data-testid="stSidebar"] [data-testid="stSidebarUserContent"]{padding-top:1.25rem;}
.ra-brand{display:flex;align-items:center;gap:12px;padding:4px 4px 18px;border-bottom:1px solid rgba(255,255,255,.08);margin-bottom:16px;}
.ra-brand-logo{width:42px;height:42px;border-radius:12px;display:flex;align-items:center;justify-content:center;
  background:linear-gradient(135deg,var(--ra-primary),var(--ra-primary-2));box-shadow:0 6px 18px rgba(79,70,229,.45);}
.ra-brand-logo svg{stroke:#fff;}
.ra-brand-name{color:#fff!important;font-weight:700;font-size:15px;line-height:1.2;}
.ra-brand-sub{color:#94A3B8!important;font-size:12px;margin-top:2px;}
.ra-nav-label{font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:#64748B!important;font-weight:600;margin:6px 6px 8px;}
[data-testid="stSidebar"] div[role="radiogroup"]{gap:4px;}
[data-testid="stSidebar"] div[role="radiogroup"] > label{
  display:flex;align-items:center;gap:12px;width:100%;padding:11px 12px;border-radius:12px;cursor:pointer;
  transition:background .18s ease,color .18s ease;border:1px solid transparent;}
[data-testid="stSidebar"] div[role="radiogroup"] > label::before{
  content:"";flex:0 0 18px;width:18px;height:18px;background-color:currentColor;
  -webkit-mask-repeat:no-repeat;mask-repeat:no-repeat;-webkit-mask-position:center;mask-position:center;
  -webkit-mask-size:contain;mask-size:contain;}
[data-testid="stSidebar"] div[role="radiogroup"] > label:hover{background:rgba(255,255,255,.06);}
[data-testid="stSidebar"] div[role="radiogroup"] > label > div:first-child:not(:has([data-testid="stMarkdownContainer"])){display:none;}
[data-testid="stSidebar"] div[role="radiogroup"] > label p{font-size:14px;font-weight:500;margin:0;}
[data-testid="stSidebar"] div[role="radiogroup"] > label:has(input:checked){
  background:linear-gradient(135deg,rgba(79,70,229,.95),rgba(124,58,237,.9));box-shadow:0 6px 16px rgba(79,70,229,.35);}
[data-testid="stSidebar"] div[role="radiogroup"] > label:has(input:checked),
[data-testid="stSidebar"] div[role="radiogroup"] > label:has(input:checked) *{color:#fff;}
""" + _NAV_CSS + """
.ra-side-card{margin-top:20px;padding:14px;border-radius:14px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.08);}
.ra-side-card .k{font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:#64748B!important;font-weight:600;}
.ra-side-card .v{font-size:13px;color:#F1F5F9!important;font-weight:600;margin-top:4px;word-break:break-word;}
.ra-side-card .s{font-size:12px;color:#94A3B8!important;margin-top:2px;}
.ra-side-foot{margin-top:16px;display:flex;gap:8px;align-items:flex-start;font-size:12px;line-height:1.5;color:#94A3B8!important;padding:0 4px;}
.ra-side-foot svg{flex:0 0 14px;margin-top:2px;color:#34D399!important;}

/* ---------- Page header ---------- */
.ra-pagehead{display:flex;justify-content:space-between;align-items:flex-start;gap:16px;flex-wrap:wrap;margin-bottom:22px;}
.ra-pagehead h1{font-size:28px;line-height:1.2;font-weight:800;letter-spacing:-.02em;color:var(--ra-text);margin:0;padding:0;}
.ra-pagehead p{margin:6px 0 0;color:var(--ra-muted);font-size:15px;}
.ra-badge{display:inline-flex;align-items:center;gap:6px;padding:7px 12px;border-radius:999px;font-size:12px;font-weight:600;
  background:#fff;border:1px solid var(--ra-border);color:var(--ra-muted);box-shadow:var(--ra-shadow);}
.ra-badge svg{color:var(--ra-success);}

/* ---------- Generic ---------- */
.ra-card{background:var(--ra-card);border:1px solid var(--ra-border);border-radius:var(--ra-radius);box-shadow:var(--ra-shadow);padding:22px;animation:ra-rise .45s ease both;}
.ra-section{margin:30px 0 14px;display:flex;align-items:center;gap:10px;}
.ra-section .ic{width:34px;height:34px;border-radius:10px;display:flex;align-items:center;justify-content:center;background:var(--ra-primary-soft);color:var(--ra-primary);}
.ra-section h2{font-size:18px;font-weight:700;margin:0;padding:0;color:var(--ra-text);letter-spacing:-.01em;}
.ra-section p{margin:2px 0 0;font-size:13px;color:var(--ra-muted);}
.ra-step{display:flex;align-items:center;gap:10px;margin-bottom:10px;}
.ra-step .n{width:26px;height:26px;border-radius:50%;background:var(--ra-primary);color:#fff;font-weight:700;font-size:13px;display:flex;align-items:center;justify-content:center;}
.ra-step .t{font-weight:700;font-size:15px;color:var(--ra-text);}
.ra-step .d{font-size:12.5px;color:var(--ra-muted);}
.ra-hint{font-size:12.5px;color:var(--ra-muted);margin-top:8px;display:flex;gap:6px;align-items:center;flex-wrap:wrap;}
@keyframes ra-rise{from{opacity:0;transform:translateY(8px);}to{opacity:1;transform:none;}}
@keyframes ra-grow{from{width:0;}}
@keyframes ra-ring{from{stroke-dasharray:0 var(--c);}}
@keyframes ra-spin{to{transform:rotate(360deg);}}
@keyframes ra-pulse{0%,100%{opacity:.35;}50%{opacity:1;}}
@keyframes ra-shimmer{0%{transform:translateX(-100%);}100%{transform:translateX(250%);}}
@media (prefers-reduced-motion:reduce){.ra *,.ra{animation:none!important;transition:none!important;}}

/* ---------- Inputs ---------- */
[data-testid="stSelectbox"] [data-baseweb="select"] > div{background:#fff;border:1px solid var(--ra-border);border-radius:12px;min-height:48px;box-shadow:var(--ra-shadow);}
[data-testid="stSelectbox"] [data-baseweb="select"] > div:hover{border-color:var(--ra-primary);}
[data-testid="stSelectbox"] label{display:none;}
[data-testid="stFileUploader"] section,[data-testid="stFileUploaderDropzone"]{
  background:linear-gradient(180deg,#FFFFFF,#F8F9FF);border:2px dashed #C7CBF5;border-radius:16px;padding:26px 20px;transition:all .2s ease;}
[data-testid="stFileUploader"] section:hover,[data-testid="stFileUploaderDropzone"]:hover{border-color:var(--ra-primary);background:var(--ra-primary-soft);}
[data-testid="stFileUploaderDropzoneInstructions"] small,[data-testid="stFileUploader"] section small{display:none;}
[data-testid="stFileUploader"] button{border-radius:10px;border:1px solid var(--ra-primary);color:var(--ra-primary);background:#fff;font-weight:600;}
[data-testid="stFileUploader"] button:hover{background:var(--ra-primary);color:#fff;}
[data-testid="stFileUploaderFile"]{display:none;}
[data-testid="stDownloadButton"] button{width:100%;background:linear-gradient(135deg,var(--ra-primary),var(--ra-primary-2));color:#fff;border:0;border-radius:12px;
  padding:.7rem 1.2rem;font-weight:600;box-shadow:0 8px 20px rgba(79,70,229,.3);transition:transform .15s ease,box-shadow .15s ease;}
[data-testid="stDownloadButton"] button:hover{transform:translateY(-1px);box-shadow:0 12px 26px rgba(79,70,229,.4);color:#fff;}
[data-testid="stDownloadButton"] button *{color:#fff;}
[data-testid="stExpander"]{background:#fff;border:1px solid var(--ra-border);border-radius:14px;box-shadow:var(--ra-shadow);overflow:hidden;}
[data-testid="stExpander"] summary{font-weight:600;}
[data-testid="stPlotlyChart"]{background:#fff;border:1px solid var(--ra-border);border-radius:var(--ra-radius);box-shadow:var(--ra-shadow);padding:12px;}
[data-testid="stDataFrame"]{border:1px solid var(--ra-border);border-radius:12px;overflow:hidden;}

/* ---------- File status ---------- */
.ra-file{display:flex;align-items:center;gap:14px;flex-wrap:wrap;padding:16px 18px;}
.ra-file .ficon{width:46px;height:46px;border-radius:12px;display:flex;align-items:center;justify-content:center;background:var(--ra-primary-soft);color:var(--ra-primary);}
.ra-file .meta{flex:1 1 200px;min-width:0;}
.ra-file .name{font-weight:700;font-size:15px;word-break:break-all;}
.ra-file .sub{font-size:12.5px;color:var(--ra-muted);margin-top:2px;}

/* ---------- Pills & chips ---------- */
.ra-pill{display:inline-flex;align-items:center;gap:6px;padding:5px 11px;border-radius:999px;font-size:12px;font-weight:600;white-space:nowrap;}
.ra-t-success{background:var(--ra-success-soft);color:var(--ra-success);}
.ra-t-warn{background:var(--ra-warn-soft);color:var(--ra-warn);}
.ra-t-danger{background:var(--ra-danger-soft);color:var(--ra-danger);}
.ra-t-primary{background:var(--ra-primary-soft);color:var(--ra-primary);}
.ra-t-neutral{background:var(--ra-slate-soft);color:#334155;}
.ra-chips{display:flex;flex-wrap:wrap;gap:8px;}
.ra-chip{display:inline-flex;align-items:center;gap:6px;padding:6px 12px;border-radius:10px;font-size:13px;font-weight:500;border:1px solid transparent;}
.ra-chip svg{flex:0 0 14px;}
.ra-chip.ra-t-success{border-color:#A7F3D0;}
.ra-chip.ra-t-danger{border-color:#FECDD3;}
.ra-chip.ra-t-neutral{border-color:var(--ra-border);background:#fff;}
.ra-empty-note{color:var(--ra-muted);font-size:14px;}

/* ---------- Stats ---------- */
.ra-dash{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:18px;}
.ra-statgrid{display:grid;grid-template-columns:1fr;gap:14px;}
.ra-stat{display:flex;gap:14px;align-items:center;padding:18px;background:#fff;border:1px solid var(--ra-border);border-radius:var(--ra-radius);box-shadow:var(--ra-shadow);animation:ra-rise .45s ease both;transition:transform .18s ease,box-shadow .18s ease;}
.ra-stat:hover{transform:translateY(-2px);box-shadow:0 10px 28px rgba(15,23,42,.1);}
.ra-stat .ic{width:46px;height:46px;border-radius:12px;display:flex;align-items:center;justify-content:center;flex:0 0 46px;}
.ra-stat .l{font-size:12px;font-weight:600;color:var(--ra-muted);text-transform:uppercase;letter-spacing:.05em;}
.ra-stat .v{font-size:26px;font-weight:800;letter-spacing:-.02em;line-height:1.15;margin-top:2px;}
.ra-stat .h{font-size:12.5px;color:var(--ra-muted);margin-top:2px;}

/* ---------- Hero ring ---------- */
.ra-hero{display:flex;gap:26px;align-items:center;flex-wrap:wrap;}
.ra-ringwrap{position:relative;flex:0 0 auto;}
.ra-ring-bg{fill:none;stroke:#EEF0F6;}
.ra-ring-fg{fill:none;stroke-linecap:round;animation:ra-ring 1.1s cubic-bezier(.22,.8,.3,1) both;}
.ra-ring-fg.s-success{stroke:var(--ra-success);} .ra-ring-fg.s-warn{stroke:var(--ra-warn);} .ra-ring-fg.s-danger{stroke:var(--ra-danger);} .ra-ring-fg.s-primary{stroke:var(--ra-primary);}
.ra-ringlabel{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;}
.ra-ringlabel b{font-weight:800;letter-spacing:-.02em;line-height:1;}
.ra-ringlabel span{font-size:11px;color:var(--ra-muted);font-weight:600;text-transform:uppercase;letter-spacing:.06em;margin-top:4px;}
.ra-hero-body{flex:1 1 240px;min-width:0;}
.ra-hero-body .eyebrow{font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.07em;color:var(--ra-muted);}
.ra-hero-body .role{font-size:22px;font-weight:800;letter-spacing:-.02em;margin:4px 0 8px;}
.ra-hero-body p{margin:10px 0 0;color:var(--ra-muted);font-size:14px;line-height:1.55;}

/* ---------- Progress ---------- */
.ra-prog{margin-top:14px;}
.ra-prog .row{display:flex;justify-content:space-between;font-size:13px;font-weight:600;margin-bottom:6px;}
.ra-prog .row span:last-child{color:var(--ra-muted);}
.ra-bar{height:9px;background:#EEF0F6;border-radius:999px;overflow:hidden;}
.ra-bar i{display:block;height:100%;border-radius:999px;animation:ra-grow .9s cubic-bezier(.22,.8,.3,1) both;}
.ra-bar i.s-success{background:linear-gradient(90deg,#10B981,#059669);} .ra-bar i.s-warn{background:linear-gradient(90deg,#FBBF24,#D97706);}
.ra-bar i.s-danger{background:linear-gradient(90deg,#FB7185,#E11D48);} .ra-bar i.s-primary{background:linear-gradient(90deg,#818CF8,#4F46E5);}

/* ---------- Skill panels ---------- */
.ra-two{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px;}
.ra-panel-title{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:14px;}
.ra-panel-title .t{display:flex;align-items:center;gap:10px;font-weight:700;font-size:15px;}
.ra-panel-title .dot{width:30px;height:30px;border-radius:9px;display:flex;align-items:center;justify-content:center;}
.ra-catgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:16px;}
.ra-cat{padding:18px;}
.ra-cat .head{display:flex;align-items:center;justify-content:space-between;margin-bottom:12px;gap:8px;}
.ra-cat .head .t{display:flex;align-items:center;gap:10px;font-weight:700;font-size:14.5px;}
.ra-cat .head .ic{width:32px;height:32px;border-radius:9px;display:flex;align-items:center;justify-content:center;background:var(--ra-primary-soft);color:var(--ra-primary);}

/* ---------- Job cards ---------- */
.ra-jobgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:18px;}
.ra-job{display:flex;flex-direction:column;gap:12px;padding:22px;transition:transform .18s ease,box-shadow .18s ease;position:relative;}
.ra-job:hover{transform:translateY(-3px);box-shadow:0 14px 32px rgba(15,23,42,.12);}
.ra-job.target{border-color:#C7CBF5;box-shadow:0 0 0 3px rgba(79,70,229,.1),var(--ra-shadow);}
.ra-job .top{display:flex;justify-content:space-between;align-items:flex-start;gap:12px;}
.ra-job .rank{display:inline-flex;align-items:center;justify-content:center;width:30px;height:30px;border-radius:9px;background:var(--ra-primary);color:#fff;font-weight:800;font-size:13px;}
.ra-job h3{font-size:18px;font-weight:800;letter-spacing:-.01em;margin:10px 0 0;padding:0;color:var(--ra-text);}
.ra-job .desc{font-size:13.5px;color:var(--ra-muted);line-height:1.55;margin:0;min-height:42px;}
.ra-job .sub{font-size:11.5px;font-weight:700;text-transform:uppercase;letter-spacing:.06em;color:var(--ra-muted);margin-bottom:6px;}
.ra-job .badges{display:flex;gap:6px;flex-wrap:wrap;margin-top:8px;}

/* ---------- Roadmap ---------- */
.ra-timeline{position:relative;display:flex;flex-direction:column;gap:14px;}
.ra-timeline::before{content:"";position:absolute;left:21px;top:10px;bottom:10px;width:2px;background:linear-gradient(var(--ra-primary),#C7CBF5);border-radius:2px;}
.ra-week{position:relative;display:flex;gap:16px;align-items:flex-start;}
.ra-week .dot{position:relative;z-index:1;flex:0 0 44px;width:44px;height:44px;border-radius:50%;background:#fff;border:2px solid var(--ra-primary);color:var(--ra-primary);display:flex;flex-direction:column;align-items:center;justify-content:center;font-weight:800;line-height:1;font-size:15px;box-shadow:0 0 0 5px var(--ra-bg);}
.ra-week .dot small{font-size:8px;font-weight:700;text-transform:uppercase;letter-spacing:.05em;color:var(--ra-muted);margin-bottom:2px;}
.ra-week .body{flex:1;min-width:0;padding:16px 18px;}
.ra-week .body .t{font-weight:700;font-size:15px;}
.ra-week .body .d{font-size:13.5px;color:var(--ra-muted);margin-top:4px;line-height:1.55;}

/* ---------- Empty / notice / loader ---------- */
.ra-empty{text-align:center;padding:44px 24px;}
.ra-empty .ic{width:64px;height:64px;border-radius:18px;margin:0 auto 16px;display:flex;align-items:center;justify-content:center;background:var(--ra-primary-soft);color:var(--ra-primary);}
.ra-empty h3{margin:0 0 6px;font-size:20px;font-weight:800;padding:0;color:var(--ra-text);}
.ra-empty p{margin:0 auto;max-width:560px;color:var(--ra-muted);font-size:14.5px;line-height:1.6;}
.ra-how{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px;margin-top:26px;text-align:left;}
.ra-how .it{padding:16px;border:1px solid var(--ra-border);border-radius:14px;background:#FAFBFF;}
.ra-how .it .n{font-size:12px;font-weight:800;color:var(--ra-primary);letter-spacing:.06em;}
.ra-how .it .t{font-weight:700;margin:4px 0;}
.ra-how .it .d{font-size:13px;color:var(--ra-muted);line-height:1.5;}
.ra-notice{display:flex;gap:12px;align-items:flex-start;padding:14px 16px;border-radius:14px;background:#F8FAFC;border:1px solid var(--ra-border);color:#475569;font-size:13px;line-height:1.55;margin-top:30px;}
.ra-notice svg{flex:0 0 18px;color:var(--ra-primary);margin-top:1px;}
.ra-alert{display:flex;gap:12px;align-items:flex-start;padding:16px 18px;border-radius:14px;font-size:14px;line-height:1.55;}
.ra-alert svg{flex:0 0 20px;margin-top:1px;}
.ra-alert.err{background:var(--ra-danger-soft);border:1px solid #FECDD3;color:#9F1239;}
.ra-alert.warn{background:var(--ra-warn-soft);border:1px solid #FDE68A;color:#92400E;}
.ra-loader{display:flex;align-items:center;gap:20px;padding:26px;margin:16px 0;flex-wrap:wrap;}
.ra-spinner{width:54px;height:54px;border-radius:50%;border:5px solid #E0E7FF;border-top-color:var(--ra-primary);border-right-color:var(--ra-primary-2);animation:ra-spin .9s linear infinite;flex:0 0 54px;}
.ra-loader .t{font-weight:800;font-size:17px;}
.ra-loader .d{color:var(--ra-muted);font-size:13.5px;margin-top:2px;}
.ra-loader .steps{display:flex;gap:14px;flex-wrap:wrap;margin-top:10px;font-size:12.5px;font-weight:600;color:var(--ra-primary);}
.ra-loader .steps span{animation:ra-pulse 1.6s ease-in-out infinite;}
.ra-loader .steps span:nth-child(2){animation-delay:.3s;} .ra-loader .steps span:nth-child(3){animation-delay:.6s;} .ra-loader .steps span:nth-child(4){animation-delay:.9s;}
.ra-loader .track{position:relative;height:6px;border-radius:999px;background:#EEF0F6;overflow:hidden;flex:1 1 100%;}
.ra-loader .track i{position:absolute;top:0;left:0;height:100%;width:40%;border-radius:999px;background:linear-gradient(90deg,var(--ra-primary),var(--ra-primary-2));animation:ra-shimmer 1.4s ease-in-out infinite;}

/* ---------- Responsive ---------- */
@media (max-width:1100px){.ra-dash{grid-template-columns:1fr;}}
@media (max-width:900px){.ra-two{grid-template-columns:1fr;}.block-container{padding-left:1.25rem;padding-right:1.25rem;}}
@media (max-width:640px){
  .block-container{padding-top:1.25rem;padding-left:.9rem;padding-right:.9rem;}
  .ra-pagehead h1{font-size:23px;}
  .ra-card{padding:16px;} .ra-hero{justify-content:center;text-align:center;}
  .ra-stat .v{font-size:22px;} .ra-catgrid,.ra-jobgrid{grid-template-columns:1fr;}
  .ra-file{padding:14px;} .ra-week .dot{flex-basis:38px;width:38px;height:38px;} .ra-timeline::before{left:18px;}
}
"""


def inject(st):
    st.markdown(f'<style>{CSS}</style>', unsafe_allow_html=True)
