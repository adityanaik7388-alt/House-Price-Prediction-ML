
import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

# 1. Load dataset
df = pd.read_csv(
    r"C:\Users\Admin\Desktop\ML project\house_price - house_price.csv"
)

# 2. Separate features and target
X = df.drop("price_lakhs", axis=1)
y = df["price_lakhs"]

# 3. Encode categorical columns
X = pd.get_dummies(
    X,
    columns=["location", "parking"],
    drop_first=False
)

feature_columns = X.columns.tolist()

# 4. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

# 5. Train model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# 6. Model evaluation
y_pred = model.predict(X_test)

print("MAE:", mean_absolute_error(y_test, y_pred))
print("R2 Score:", r2_score(y_test, y_pred))

# 7. Train on complete dataset
model.fit(X, y)

# 8. Save trained model
saved_data = {
    "model": model,
    "feature_columns": feature_columns
}

with open(
    r"C:\Users\Admin\Desktop\ML project\house_price_model.pkl",
    "wb"
) as file:
    pickle.dump(saved_data, file)

print("\nModel trained successfully!")
print("house_price_model.pkl created successfully!")
