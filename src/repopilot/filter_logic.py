def normalize_filters(filters):
    """Normalize a list of filter labels for query generation."""
    if not filters:
        return []
    return [item.strip().lower() for item in filters if item and item.strip()]


def build_query(filters):
    normalized = normalize_filters(filters)
    if not normalized:
        return "status:any"
    return " AND ".join(f"tag:{item}" for item in normalized)
