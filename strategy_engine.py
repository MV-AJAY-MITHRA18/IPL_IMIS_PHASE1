import numpy as np
import pickle

# Load trained model
model = pickle.load(open("models/win_model.pkl", "rb"))


def simulate_chase(
    current_score,
    balls_remaining,
    wickets,
    target,
    current_rr,
    required_rr,
    phase
):

    score = current_score
    wkts = wickets

    # 🔥 Dynamic scoring logic
    avg_runs_per_ball = max(current_rr, required_rr) / 6
    wicket_prob = 0.03 + (0.005 * wkts)

    # Death overs adjustment
    if phase == 2:
        wicket_prob += 0.01
        avg_runs_per_ball *= 1.1

    for _ in range(int(balls_remaining)):

        if wkts >= 10:
            break

        if np.random.rand() < wicket_prob:
            wkts += 1
        else:
            score += np.random.poisson(avg_runs_per_ball)

        if score >= target:
            return 1

    return 0


def monte_carlo_win_probability(
    features_dict,
    target,
    simulations=500
):

    wins = 0

    for _ in range(simulations):
        wins += simulate_chase(
            features_dict["current_score"],
            features_dict["balls_remaining"],
            features_dict["wickets"],
            target,
            features_dict["current_rr"],
            features_dict["required_rr"],
            features_dict["phase"]
        )

    return wins / simulations


def blended_probability(
    features_dict,
    target,
    simulations=500
):

    model_prob = model.predict_proba(
        np.array([[
            features_dict["current_score"],
            features_dict["balls_remaining"],
            features_dict["wickets"],
            features_dict["runs_required"],
            features_dict["current_rr"],
            features_dict["required_rr"],
            features_dict["phase"]
        ]])
    )[0][1]

    mc_prob = monte_carlo_win_probability(
        features_dict,
        target,
        simulations
    )

    final_prob = 0.7 * model_prob + 0.3 * mc_prob

    return {
        "model_probability": float(model_prob),
        "monte_carlo_probability": float(mc_prob),
        "blended_probability": float(final_prob)
    }