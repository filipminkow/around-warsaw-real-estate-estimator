import pandas as pd
import numpy as np
import joblib
from sklearn.model_selection import cross_val_score
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestRegressor

# Reading our dataframe and saving it in df
df = pd.read_csv('mieszkania_okolice_warszawy.csv')

# Features table
X = df.drop(columns=['cena_pln'])

# Target 
y = df['cena_pln']

# Separating features based on data they contain
kolumny_liczbowe = ['metraz', 'pokoje', 'wiek_budynku', 'odleglosc_pkp_km']
kolumny_tekstowe = ['miasto']

# Impute missing values with median and one-hot encode cities
numerical_transformer = SimpleImputer(strategy='median')
categorical_transformer = Pipeline(steps=[('imputer', SimpleImputer(strategy='most_frequent')), ('onehot', OneHotEncoder(handle_unknown='ignore'))])
preprocessor = ColumnTransformer(transformers=[('num', numerical_transformer, kolumny_liczbowe), ('cat', categorical_transformer, kolumny_tekstowe)])


model = RandomForestRegressor(n_estimators=100, random_state=0)

# Creating Pipeline
my_pipeline = Pipeline(steps=[('preprocessor', preprocessor), ('model', model)])

my_pipeline.fit(X, y)

# Saving pipeline
joblib.dump(my_pipeline, 'pipeline_mieszkania.pkl')

# Evaluate model using 5 fold cross-validation; negate score since sklearn uses negative MAE 
scores = -1 * cross_val_score(my_pipeline, X, y, cv=5, scoring='neg_mean_absolute_error')
print(f"Average MAE score for the pipeline is: {scores.mean():,.0f} zł")
