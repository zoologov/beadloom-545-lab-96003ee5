def count(rows):
    """Count distinct order IDs, ignoring missing IDs and preserving zero."""
    return len({order_id for order_id in rows if order_id is not None})
