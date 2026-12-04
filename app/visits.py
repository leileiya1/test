def average_wait(visits):
    """Average minutes a patient waited today, shown on the front desk screen."""
    if not visits:
        return 0
    return sum(v["waited"] for v in visits) / len(visits)
