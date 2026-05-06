def calculate_score(result):
    score = 100
    missing = []

    for field in ["color", "size", "gst"]:
        if not result.get(field):
            score -= 20
            missing.append(field)

    return score, missing