import joblib
import numpy as np
import os

BASE_DIR = os.path.dirname(__file__)
model_path = os.path.join(BASE_DIR,"Xgboost_breast_cancer_model.pkl")

model = joblib.load(model_path)

def predict(data):

    data = np.array(data).reshape(1,-1)

    prediction = model.predict(data)[0]

    probability = model.predict_proba(data)[0][1]

    return prediction, probability