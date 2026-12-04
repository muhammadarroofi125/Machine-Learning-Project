"""Pembuatan pipeline baru untuk setiap pelipatan dan untuk aplikasi."""
import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from telco_preprocessing import TotalChargesCleaner
from telco_validation import TelcoDataValidator, ALLOWED_CATEGORIES
from telco_features import TelcoFeatureEngineer

NUM = ["tenure", "MonthlyCharges", "TotalCharges"]
CAT = list(ALLOWED_CATEGORIES)
# Pertahankan urutan daftar fitur pada metadata Step 3.4.
RAW = ["gender","SeniorCitizen","Partner","Dependents","tenure","PhoneService",
       "MultipleLines","InternetService","OnlineSecurity","OnlineBackup","DeviceProtection",
       "TechSupport","StreamingTV","StreamingMovies","Contract","PaperlessBilling",
       "PaymentMethod","MonthlyCharges","TotalCharges"]
CAT = [column for column in RAW if column in ALLOWED_CATEGORIES]

def groups(scenario):
    if scenario not in ("A", "B"):
        raise ValueError("Skenario harus A atau B.")
    return (NUM + (["TotalServices","AverageMonthlySpending"] if scenario=="B" else []),
            CAT + (["TenureGroup","HasAutoPayment","HasInternet"] if scenario=="B" else []))

def encoder():
    return OneHotEncoder(drop=None, handle_unknown="ignore", sparse_output=False, dtype=np.float64)

def make_pipeline(scenario, algorithm, classifier=True, memory=None):
    num, cat = groups(scenario)
    estimators = {"DT": DecisionTreeClassifier(random_state=42),
                  "RF": RandomForestClassifier(random_state=42, n_jobs=1),
                  "SVM": SVC()}
    if algorithm not in estimators:
        raise ValueError("Algoritma tidak dikenal.")
    transform = ColumnTransformer([("num", StandardScaler() if algorithm=="SVM" else "passthrough",num),
                                   ("cat",encoder(),cat)])
    steps = [("cleaning",TotalChargesCleaner()),("validation",TelcoDataValidator()),
             ("features",TelcoFeatureEngineer(enabled=scenario=="B")),("preprocessing",transform)]
    if classifier:
        steps.append(("classifier",estimators[algorithm]))
    return Pipeline(steps,memory=memory)

def positive_score(pipe, frame):
    if hasattr(pipe,"decision_function"):
        return pipe.decision_function(frame)
    return pipe.predict_proba(frame)[:,list(pipe.classes_).index(1)]
