import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

df = pd.read_csv("data/model_data.csv").sort_values("order_purchase_timestamp")

features = ["same_state", "days_promised", "month", "item_count", "price",
            "freight", "seller_past_orders", "seller_past_late_rate",
            "customer_state"]
X = pd.get_dummies(df[features], columns=["customer_state"])
y = df["is_late"]

# Older 80% to train, newest 20% to test
cut = int(len(df) * 0.8)
X_train, X_test = X.iloc[:cut], X.iloc[cut:]
y_train, y_test = y.iloc[:cut], y.iloc[cut:]

models = {
    "Logistic": make_pipeline(StandardScaler(),
                LogisticRegression(max_iter=1000, class_weight="balanced")),
    "Random forest": RandomForestClassifier(n_estimators=200, min_samples_leaf=50,
                     class_weight="balanced", random_state=42),
}

print("Baseline (late share in test):", round(y_test.mean(), 3))
top = int(len(y_test) * 0.10)

for name, model in models.items():
    model.fit(X_train, y_train)
    risk = model.predict_proba(X_test)[:, 1]
    caught = y_test.iloc[risk.argsort()[::-1][:top]].sum()
    print(name)
    print("  average precision:", round(average_precision_score(y_test, risk), 3))
    print("  precision in top 10%:", round(caught / top, 3))
    print("  late orders caught:", round(caught / y_test.sum(), 3))
    coef = pd.Series(models["Logistic"][-1].coef_[0], index=X.columns)
print(coef.sort_values(key=abs, ascending=False).head(8).round(2))
risk = models["Logistic"].predict_proba(X_test)[:, 1]
order = risk.argsort()[::-1]
for share in [0.05, 0.10, 0.20, 0.30]:
    n = int(len(y_test) * share)
    caught = y_test.iloc[order[:n]].sum()
    print(f"Check {share:.0%}: {n} orders, "
          f"precision {caught / n:.1%}, caught {caught / y_test.sum():.1%}")