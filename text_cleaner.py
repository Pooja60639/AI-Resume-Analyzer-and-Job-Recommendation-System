import re

def clean_text(text):
    """Preserve technical tokens such as C++, C# and .NET."""
    return re.sub(r'\s+', ' ', re.sub(r'[^\w\s+#.\-/]', ' ', text.casefold())).strip()
