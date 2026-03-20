import pickle
import numpy as np

# Load trained model
model = pickle.load(open("models/win_model.pkl", "rb"))

def predict_win_probability(
    current_score,
    balls_remaining,
    wickets,
    runs_required,
    current_rr,
    required_rr,
    phase
):
    arr = np.array([[
        current_score,
        balls_remaining,
        wickets,
        runs_required,
        current_rr,
        required_rr,
        phase
    ]])

    prob = model.predict_proba(arr)[0][1]
    return prob


# Example usage
if __name__ == "__main__":
    result = predict_win_probability(
        150, 24, 5, 31, 8.5, 7.75, 2
    )
    print("Win Probability:", result)