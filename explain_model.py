import shap
import pickle
import xgboost as xgb
from data_loader import load_data
from feature_engineering import create_features

# Load trained model
model = pickle.load(open("models/win_model.pkl","rb"))

# Convert to booster (important fix)
booster = model.get_booster()

# Load data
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

X = data[features].sample(3000)

# Use booster instead of model
explainer = shap.TreeExplainer(booster)
shap_values = explainer.shap_values(X)

shap.summary_plot(shap_values, X)