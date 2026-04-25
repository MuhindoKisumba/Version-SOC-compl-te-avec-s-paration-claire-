############################################################
# AI SOC ENGINE (Python)
############################################################

import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

class SOCAnalyzer:

    def __init__(self, df):
        self.df = df

    def behavior_ai(self):
        features = self.df[["amount","login_attempts","time_diff"]].fillna(0)

        scaler = StandardScaler()
        X = scaler.fit_transform(features)

        model = KMeans(n_clusters=3, random_state=42)
        self.df["cluster"] = model.fit_predict(X)

    def risk_scoring(self):
        self.df["risk_score"] = (
            self.df["fraud_score"] * 0.3 +
            self.df["geo_risk_score"] * 0.2 +
            self.df["vpn_risk_score"] * 0.2 +
            (self.df["cluster"] / 3) * 0.3
        )

        self.df["alert"] = (self.df["risk_score"] > 0.7).astype(int)

    def run(self):
        self.behavior_ai()
        self.risk_scoring()
        return self.df
