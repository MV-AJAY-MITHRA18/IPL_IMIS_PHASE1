import pickle
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, roc_auc_score
from xgboost import XGBClassifier
from data_loader import load_data
from feature_engineering import create_features

# Load data
matches, deliveries = load_data()

# Create features
data = create_features(matches, deliveries)

# Only second innings (chase)
data = data[data['inning'] == 2]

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

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

model = XGBClassifier(
    n_estimators=300,
    max_depth=6,
    learning_rate=0.05,
    subsample=0.8,
    colsample_bytree=0.8
)

model.fit(X_train, y_train)

preds = model.predict(X_test)
probs = model.predict_proba(X_test)[:,1]

print("Accuracy:", accuracy_score(y_test, preds))
print("ROC-AUC:", roc_auc_score(y_test, probs))

pickle.dump(model, open("models/win_model.pkl", "wb"))