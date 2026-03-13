# Microbiome–Clinical Association Analysis Using Regression Models

## Objective
To evaluate relationships between microbial abundance and clinical parameters — age, Mean Corpuscular Volume (MCV), and Neutrophil-to-Lymphocyte Ratio (NLR) — using statistical modeling.

## Data
The dataset consists of:

- Clinical metadata: AGE, SEX, anemia status, MCV, NLR
- Microbial abundance data derived from 16S rRNA sequencing (OTU table)

## Data Availability
The dataset contains clinical information and cannot be publicly shared due to privacy and usage restrictions.  
The analysis workflow and code are provided for reproducibility on similar datasets.

## Methods

### Linear Regression
- Ordinary Least Squares (OLS) regression using Statsmodels
- Evaluation of model fit using R-squared metrics

### Multicollinearity Assessment
- Variance Inflation Factor (VIF) analysis

### Regularized Regression
- Lasso regression (L1 penalty) for feature selection
- Standardization of predictors prior to modeling

### Additional Analysis
- Random Forest modeling for nonlinear relationships

## Results

- Linear regression showed weak association (R² = 0.035)
- No multicollinearity detected (VIF < 2)
- Lasso regression shrank all coefficients to zero
- Random Forest model achieved R² = 0.73, suggesting nonlinear relationships

## Conclusion
Clinical parameters AGE, MCV, and NLR were not significant linear predictors of microbial abundance in this dataset. Nonlinear models may better capture complex microbiome–host interactions.

## Tools
Python — pandas, statsmodels, scikit-learn, NumPy

## Skills Demonstrated
- Biostatistical modeling of biological data
- Feature selection and regularization methods
- Microbiome data analysis
- Model interpretation and comparison
- Handling restricted clinical datasets
