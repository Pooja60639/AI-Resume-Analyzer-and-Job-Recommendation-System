"""Plotly chart styling for the redesigned UI (presentation only)."""
import plotly.graph_objects as go

_FONT = "Inter, -apple-system, 'Segoe UI', Roboto, Arial, sans-serif"


def roles_bar(results, target):
    """Horizontal bar chart of the scores already returned by rank_roles()."""
    ordered = sorted(results, key=lambda r: r['score'])  # best role ends up on top
    colors = ['#4F46E5' if r['role'] == target else '#C7CBF5' for r in ordered]
    fig = go.Figure(go.Bar(
        x=[r['score'] for r in ordered], y=[r['role'] for r in ordered], orientation='h',
        marker=dict(color=colors, line=dict(width=0)),
        text=[f"{r['score']}%" for r in ordered], textposition='outside', cliponaxis=False,
        hovertemplate='%{y}<br>Match score: %{x}%<extra></extra>'))
    fig.update_layout(
        title=dict(text='Resume-to-role estimated match scores', font=dict(size=15, color='#0F172A')),
        xaxis=dict(range=[0, 100], title='Score (%)', gridcolor='#EEF0F6', zeroline=False, tickfont=dict(color='#64748B')),
        yaxis=dict(tickfont=dict(color='#334155', size=12), automargin=True),
        height=max(320, 46 * len(ordered) + 110), margin=dict(l=10, r=40, t=56, b=40),
        paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font=dict(family=_FONT), bargap=0.35, showlegend=False)
    return fig
