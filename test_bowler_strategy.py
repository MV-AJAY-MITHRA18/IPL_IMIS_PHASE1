from data_loader import load_data
from feature_engineering import create_features
from wpa_engine import compute_ball_by_ball_wpa
from bowler_impact import calculate_bowler_impact
from bowler_strategy import recommend_bowler

matches, deliveries = load_data()
data = create_features(matches, deliveries)

match_id = data['match_id'].unique()[0]

match_data = data[
    (data['match_id'] == match_id) &
    (data['inning'] == 2)
].reset_index(drop=True)

wpa_df = compute_ball_by_ball_wpa(match_data)
bowler_stats = calculate_bowler_impact(wpa_df)

current_state = {
    "current_score": 150,
    "balls_remaining": 24,
    "wickets": 5,
    "runs_required": 31,
    "current_rr": 8.5,
    "required_rr": 7.75,
    "phase": 2
}

recommendations = recommend_bowler(current_state, bowler_stats)

print("\nRecommended Bowler Order:")
for r in recommendations[:5]:
    print(r)