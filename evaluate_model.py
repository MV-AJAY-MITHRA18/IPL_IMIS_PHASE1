import pickle
import matplotlib.pyplot as plt
from sklearn.metrics import roc_curve
from sklearn.model_selection import train_test_split
from data_loader import load_data
from feature_engineering import create_features

model = pickle.load(open("models/win_model.pkl","rb"))

matches, deliveries = load_data()
data = create_features(matches, deliveries)
data = data[data['inning']==2]

features = [
    'current_score',
    'balls_remaining',
    'wickets',
    'runs_required',
    'current_rr',
    'required_rr',
    'phase'
]

X = data[features]
y = data['batting_team_won']

_, X_test, _, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

probs = model.predict_proba(X_test)[:,1]

fpr, tpr, _ = roc_curve(y_test, probs)

plt.plot(fpr, tpr)
plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.title("ROC Curve")
plt.show()