def predict_fire_risk(data):
    score = 0

    if data.temperature > 45:
        score += 40
    if data.humidity < 20:
        score += 30
    if data.gas > 300:
        score += 20
    if data.wind_speed > 15:
        score += 10

    if score >= 70:
        level = "CRITICAL"
    elif score >= 40:
        level = "HIGH"
    else:
        level = "LOW"

    return {
        "score": score,
        "level": level
    }
