import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
import joblib
import os

# --- 1. Load
df = pd.read_csv("data.csv")

# --- 2. Feature engineering
df['timestamp'] = pd.to_datetime(df['timestamp'])
df['hour']      = df['timestamp'].dt.hour
df['minute']    = df['timestamp'].dt.minute

# Tách IP thành 4 cột ip1–ip4
ip_parts = df['source_ip'].str.split('.', expand=True).astype(int)
ip_parts.columns = ['ip1','ip2','ip3','ip4']

# Gắn lại vào df
df = pd.concat([df, ip_parts], axis=1)

# Chuẩn hóa & chạy Isolation Forest để gán pseudo-label
features = df[['amount','hour','minute','ip1','ip2','ip3','ip4']]
scaler   = StandardScaler().fit(features)
X_scaled = scaler.transform(features)

iso      = IsolationForest(n_estimators=100,
                           contamination=0.01,
                           random_state=42)
iso.fit(X_scaled)
labels   = iso.predict(X_scaled)
df['anomaly'] = np.where(labels == -1, 1, 0)  # 1 = anomaly

# --- 3. Lưu kết quả & model
os.makedirs("model", exist_ok=True)
df.to_csv("labeled.csv", index=False)
joblib.dump(scaler, "model/scaler.joblib")
joblib.dump(iso,      "model/unsupervised_model.joblib")

print("✅ Unsupervised labeling completed.")
