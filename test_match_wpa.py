from data_loader import load_data
from feature_engineering import create_features
from wpa_engine import compute_ball_by_ball_wpa

# Load data
matches, deliveries = load_data()

# Feature engineering
data = create_features(matches, deliveries)

# Use only 2nd innings of one match
match_id = data['match_id'].unique()[0]

match_data = data[
    (data['match_id'] == match_id) &
    (data['inning'] == 2)
].reset_index(drop=True)

wpa_df = compute_ball_by_ball_wpa(match_data)

print(wpa_df.head())

print("\nTop Positive WPA Balls:")
print(wpa_df.sort_values("wpa", ascending=False).head())

print("\nTop Negative WPA Balls:")
print(wpa_df.sort_values("wpa").head())