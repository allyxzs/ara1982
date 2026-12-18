"""Umami Flavor Explorer core: sources, synergy and savory depth.

Heuristic kitchen model, not lab measurement.
"""

# Relative umami weight per 100 g (or 100 ml for soy sauce).
WEIGHTS = {
    "tomato": 1.8, "mushroom": 2.6, "parmesan": 4.2, "soy": 5.5,
    "miso": 3.8, "seaweed": 3.0, "anchovy": 6.0,
}
FIELDS = {
    "tomato": "tomato_g", "mushroom": "mushroom_g", "parmesan": "parmesan_g",
    "soy": "soy_ml", "miso": "miso_g", "seaweed": "seaweed_g", "anchovy": "anchovy_g",
}
# Nucleotide sources amplify glutamate sources (classic synergy).
NUCLEOTIDE = {"mushroom", "anchovy"}

DEMO = {"tomato_g": 400, "mushroom_g": 250, "parmesan_g": 60, "soy_ml": 45,
        "miso_g": 30, "seaweed_g": 10, "anchovy_g": 15, "servings": 4}


def plan(data):
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    servings = data.get("servings", 1)
    if not isinstance(servings, (int, float)) or not 1 <= servings <= 50:
        raise ValueError("servings must be between 1 and 50")
    contributions = {}
    for source, field in FIELDS.items():
        amount = data.get(field, 0)
        if not isinstance(amount, (int, float)) or amount < 0 or amount > 2000:
            raise ValueError(f"{field} must be between 0 and 2000")
        if amount > 0:
            contributions[source] = WEIGHTS[source] * amount / 100.0
    if not contributions:
        raise ValueError("at least one umami source is required")
    base = sum(contributions.values())
    nucleotide = sum(v for k, v in contributions.items() if k in NUCLEOTIDE)
    glutamate = base - nucleotide
    synergy = 1.0
    if nucleotide > 0 and glutamate > 0:
        synergy = 1.0 + min(0.6, nucleotide / base)
    total = base * synergy
    per_serving = total / servings
    if per_serving < 3:
        level = "whisper"
    elif per_serving < 6:
        level = "gentle"
    elif per_serving < 10:
        level = "deep"
    else:
        level = "profound"
    top_source = max(contributions, key=lambda k: contributions[k])
    suggestions = []
    if nucleotide == 0:
        suggestions.append("add_nucleotide")
    if len(contributions) == 1:
        suggestions.append("layer_second_source")
    if per_serving >= 6:
        suggestions.append("add_acid")
    suggestions.append("rest_and_taste")
    warnings = []
    if len(contributions) == 1:
        warnings.append("one_note")
    if data.get("soy_ml", 0) > 60:
        warnings.append("soy_heavy")
    return {
        "depth_level": level,
        "total_score": round(total, 2),
        "score_per_serving": round(per_serving, 2),
        "synergy_multiplier": round(synergy, 2),
        "sources_used": len(contributions),
        "top_source": top_source,
        "suggestions": suggestions,
        "warnings": warnings,
    }
