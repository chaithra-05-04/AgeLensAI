import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
import joblib

np.random.seed(42)

data_size = 500

age = np.random.randint(20, 80, data_size)
height = np.random.randint(150, 190, data_size)
weight = np.random.randint(45, 100, data_size)

sleep = np.random.randint(4, 9, data_size)
exercise = np.random.randint(0, 120, data_size)
smoking = np.random.randint(0, 2, data_size)
alcohol = np.random.randint(0, 2, data_size)
stress = np.random.randint(1, 10, data_size)
bp = np.random.randint(110, 160, data_size)

bmi = weight / ((height/100)**2)

biological_age = (
    age
    + (bmi - 22) * 0.5
    - sleep * 0.3
    - exercise * 0.02
    + smoking * 3
    + alcohol * 2
    + stress * 0.4
    + (bp - 120) * 0.1
)

data = pd.DataFrame({
    'Age': age,
    'Height': height,
    'Weight': weight,
    'Sleep': sleep,
    'Exercise': exercise,
    'Smoking': smoking,
    'Alcohol': alcohol,
    'Stress': stress,
    'BP': bp,
    'Biological_Age': biological_age
})

X = data.drop('Biological_Age', axis=1)
y = data['Biological_Age']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestRegressor()
model.fit(X_train, y_train)

joblib.dump(model, 'model.pkl')

print("Model trained successfully!")