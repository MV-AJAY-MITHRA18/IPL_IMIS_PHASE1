from strategy_engine import blended_probability

features = {
    "current_score": 150,
    "balls_remaining": 24,
    "wickets": 5,
    "runs_required": 31,
    "current_rr": 8.5,
    "required_rr": 7.75,
    "phase": 2
}

target = 181

result = blended_probability(features, target)

print("Strategy Output:")
print(result)