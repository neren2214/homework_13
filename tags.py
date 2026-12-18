def normalize_tag(text):
    tag = text.strip().lower()
    if not tag:
        raise ValueError("Tag must not be empty")
    return tag
