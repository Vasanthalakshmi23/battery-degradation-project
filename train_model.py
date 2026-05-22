import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
import joblib

# Load dataset
df = pd.read_csv("battery_degradation_large_dataset.csv")

# Features and Target
X = df.drop("Battery_Capacity_Percent", axis=1)
y = df["Battery_Capacity_Percent"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = RandomForestRegressor()
model.fit(X_train, y_train)

# Predict
predictions = model.predict(X_test)

# Evaluate model
mae = mean_absolute_error(y_test, predictions)
print("Model MAE Error:", mae)

# Save model
joblib.dump(model, "battery_model.pkl")

print("Model saved as battery_model.pkl")

