
def search_by_title(items, keyword):
    return [dvd for dvd in items if keyword.lower() in dvd.title.lower()]


def search_by_category(items, category):
    """Return DVDs whose category exactly matches category."""
    return [dvd for dvd in items if dvd.category == category]
