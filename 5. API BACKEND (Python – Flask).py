from flask import Flask, jsonify
import pandas as pd

app = Flask(__name__)

@app.route("/alerts")
def alerts():

    df = pd.read_csv("soc_data.csv")
    alerts = df[df["alert"] == 1]

    return jsonify(alerts.to_dict(orient="records"))

app.run(host="0.0.0.0", port=5000)
