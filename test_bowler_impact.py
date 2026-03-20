from data_loader import load_data
from feature_engineering import create_features
from wpa_engine import compute_ball_by_ball_wpa
from bowler_impact import calculate_bowler_impact

matches, deliveries = load_data()
data = create_features(matches, deliveries)

match_id = data['match_id'].unique()[0]

match_data = data[
    (data['match_id'] == match_id) &
    (data['inning'] == 2)
].reset_index(drop=True)

wpa_df = compute_ball_by_ball_wpa(match_data)

bowler_stats = calculate_bowler_impact(wpa_df)

print("\nTop Impact Bowlers:")
print(bowler_stats.head())