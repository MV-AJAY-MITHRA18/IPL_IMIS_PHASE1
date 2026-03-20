import pandas as pd
from src.inference import predict_win_probability


def generate_match_timeline(match_id):

    deliveries = pd.read_csv("data/deliveries.csv")

    match_df = deliveries[deliveries["match_id"] == match_id].copy()

    if match_df.empty:
        raise ValueError("Match ID not found in dataset")

    # Separate innings
    inning1 = match_df[match_df["inning"] == 1]
    inning2 = match_df[match_df["inning"] == 2]

    # First innings total
    first_innings_total = inning1["total_runs"].sum()
    target = first_innings_total + 1

    timeline = []

    current_score = 0
    wickets = 0

    for _, row in inning2.iterrows():

        current_score += row["total_runs"]

        # FIX: use dismissal_kind instead
        if pd.notna(row.get("dismissal_kind")):
            wickets += 1

        over = row["over"]
        ball = row["ball"]

        balls_bowled = (over - 1) * 6 + ball
        balls_remaining = max(0, 120 - balls_bowled)

        runs_required = max(0, target - current_score)

        current_rr = current_score / max(1, balls_bowled / 6)

        required_rr = (
            runs_required / max(1, balls_remaining / 6)
            if balls_remaining > 0
            else 0
        )

        phase = 1 if over <= 6 else 2

        prob = predict_win_probability(
            current_score,
            balls_remaining,
            wickets,
            runs_required,
            current_rr,
            required_rr,
            phase
        )

        timeline.append({
            "over": int(over),
            "ball": int(ball),
            "score": int(current_score),
            "wickets": int(wickets),
            "runs_required": int(runs_required),
            "win_probability": float(prob)
        })

        if runs_required <= 0:
            break

    return timeline