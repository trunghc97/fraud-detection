import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib
import os

# --- 1. Load pseudo-labeled data
df = pd.read_csv("labeled.csv")

# --- 2. (Nếu muốn tái đảm bảo tính nhất quán, có thể tái tạo hour/minute/ip1–ip4,
#     nhưng do unsupervised đã lưu đủ, ta chỉ cần đọc thẳng)
features = df[['amount','hour','minute','ip1','ip2','ip3','ip4']]
labels   = df['anomaly']

# --- 3. Train supervised model
clf = RandomForestClassifier(n_estimators=100,
                             random_state=42,
                             n_jobs=-1)
clf.fit(features, labels)

# --- 4. Lưu model
os.makedirs("model", exist_ok=True)
joblib.dump(clf, "model/supervised_model.joblib")

print("✅ Supervised training completed.")
