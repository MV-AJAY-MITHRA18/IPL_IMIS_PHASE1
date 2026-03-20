from src.inference import predict_win_probability


def recommend_bowler(current_state, bowler_df):

    recommendations = []

    base_probability = predict_win_probability(
        current_state["current_score"],
        current_state["balls_remaining"],
        current_state["wickets"],
        current_state["runs_required"],
        current_state["current_rr"],
        current_state["required_rr"],
        current_state["phase"],
    )

    for _, row in bowler_df.iterrows():

        # Simulate bowler impact
        adjusted_runs_required = (
            current_state["runs_required"]
            * (1 - row["economy_factor"])
        )

        adjusted_wickets = (
            current_state["wickets"]
            + row["wicket_multiplier"]
        )

        new_probability = predict_win_probability(
            current_state["current_score"],
            current_state["balls_remaining"],
            adjusted_wickets,
            adjusted_runs_required,
            current_state["current_rr"],
            current_state["required_rr"],
            current_state["phase"],
        )

        recommendations.append({
            "bowler": row["bowler"],
            "expected_win_probability": float(new_probability)
        })

    recommendations.sort(
        key=lambda x: x["expected_win_probability"],
        reverse=True
    )

    return recommendations