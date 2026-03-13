import pandas as pd

# Loading the data from the provided Excel file
file_path = 'data/Anemia_Data.xlsx'  

# Reading the Meta_data and OTU_Table sheets
meta_data = pd.read_excel(file_path, sheet_name='Meta_data')
otu_data = pd.read_excel(file_path, sheet_name='OTU_Table')

# Displaying the first few rows to check the data
print(meta_data.head())
print(otu_data.head())
# Checking the column names to understand the structure
print("Meta_data columns:", meta_data.columns)
print("OTU_Table columns:", otu_data.columns)

# Transforming OTU table to long format
otu_long = otu_data.melt(
    id_vars=['OTU', 'Size', 'Kingdom', 'Phylum', 'Class', 'Order', 'Family', 'Genus', 'Species'],
    var_name='Sample_ID',
    value_name='Abundance'
)

# Displaying the first few rows of the transformed OTU data
print(otu_long.head())

# Removing 'Sample_' prefix from Sample_ID for consistency
otu_long['Sample_ID'] = otu_long['Sample_ID'].str.replace('Sample_', '')

# Also removing 'Sample_' prefix in meta_data to ensure consistency
meta_data['Sample_ID'] = meta_data['Sample_ID'].str.replace('Sample_', '')

# Merge the data
merged_data = pd.merge(meta_data, otu_long, on='Sample_ID')

# Printing the first few rows of the merged data to check the result
print(merged_data.head())

import statsmodels.api as sm

# Selecting relevant columns for regression
# Group by Sample_ID and aggregate by mean to avoid redundancy
regression_data = merged_data.groupby('Sample_ID').agg({
    'AGE': 'mean',
    'MCV': 'mean',
    'NLR': 'mean',
    'Abundance': 'mean'
}).reset_index()

# Defining the dependent and independent variables
X = regression_data[['AGE', 'MCV', 'NLR']]
y = regression_data['Abundance']

# Adding a constant to the independent variables matrix (for the intercept term)
X = sm.add_constant(X)

# Fitting the linear regression model
model = sm.OLS(y, X).fit()

# Printing the model summary
print(model.summary())

#VIF and lasso regression

from statsmodels.stats.outliers_influence import variance_inflation_factor
import numpy as np

# Calculating VIF for each predictor
X = regression_data[['AGE', 'MCV', 'NLR']]
X = sm.add_constant(X)
vif_data = pd.DataFrame()
vif_data["feature"] = X.columns
vif_data["VIF"] = [variance_inflation_factor(X.values, i) for i in range(X.shape[1])]

print(vif_data)

# Feature Selection using Lasso Regression
from sklearn.linear_model import LassoCV
from sklearn.preprocessing import StandardScaler

# Standardizing the predictors
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Performing LassoCV to find the best alpha
lasso = LassoCV(cv=5).fit(X_scaled, y)

# Print the coefficients and selected features
print("Lasso coefficients:", lasso.coef_)
print("Selected features:", X.columns[lasso.coef_ != 0])

#Random forest model
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score

# Fit random forest model
rf_model = RandomForestRegressor(n_estimators=100, random_state=42)
rf_model.fit(X[['AGE', 'MCV', 'NLR']], y)

# Evaluate model performance
y_pred = rf_model.predict(X[['AGE', 'MCV', 'NLR']])
print("Random Forest R-squared:", r2_score(y, y_pred))
print("Random Forest MSE:", mean_squared_error(y, y_pred))
