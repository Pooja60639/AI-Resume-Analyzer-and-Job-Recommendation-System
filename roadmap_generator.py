def learning_roadmap(missing):
    """Prioritize up to four missing skills; remaining skills are listed separately."""
    weeks = []
    for i, skill in enumerate(missing[:4], 1):
        weeks.append({'week': i, 'skill': skill, 'task': f'Learn {skill} fundamentals, complete one small hands-on exercise, and document what you built.'})
    return weeks
