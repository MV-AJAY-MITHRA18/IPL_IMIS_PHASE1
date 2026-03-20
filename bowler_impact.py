import pandas as pd


def calculate_bowler_impact(wpa_df):

    # Negative WPA benefits bowler
    wpa_df["bowler_impact"] = -wpa_df["wpa"]

    bowler_stats = wpa_df.groupby("bowler").agg(
        total_impact=("bowler_impact", "sum"),
        avg_impact=("bowler_impact", "mean"),
        balls_bowled=("bowler_impact", "count")
    ).reset_index()

    # Normalize impact into multipliers
    max_impact = bowler_stats["avg_impact"].abs().max()

    bowler_stats["wicket_multiplier"] = 1 + (
        bowler_stats["avg_impact"] / (max_impact + 1e-6)
    ) * 0.2

    bowler_stats["run_suppression"] = 1 - (
        bowler_stats["avg_impact"] / (max_impact + 1e-6)
    ) * 0.15

    bowler_stats = bowler_stats.sort_values(
        "total_impact", ascending=False
    )

    return bowler_stats