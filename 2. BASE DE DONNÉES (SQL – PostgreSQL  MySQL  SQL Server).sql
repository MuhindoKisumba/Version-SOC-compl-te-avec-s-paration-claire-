-- TABLE DES ÉVÉNEMENTS SOC
CREATE TABLE soc_events (
    id SERIAL PRIMARY KEY,
    user_id INT,
    amount FLOAT,
    login_attempts INT,
    time_diff INT,
    fraud_score FLOAT,
    geo_risk_score FLOAT,
    vpn_risk_score FLOAT,
    cluster INT,
    risk_score FLOAT,
    alert INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- INSERT EXEMPLE
INSERT INTO soc_events (user_id, amount, login_attempts, time_diff,
fraud_score, geo_risk_score, vpn_risk_score, cluster, risk_score, alert)
VALUES (1, 500, 3, 200, 0.2, 0.1, 0.3, 1, 0.45, 0);
