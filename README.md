# Customer Churn Prediction Using Machine Learning

## Overview
This project demonstrates an end-to-end machine learning workflow to predict customer churn using a Random Forest classifier.

## Dataset
The dataset contains customer information including:
- Age
- Monthly charges
- Tenure
- Contract type
- Support tickets
- Customer engagement (last login days)

## Methodology
- Data ingestion from Excel
- Handling missing values
- One-hot encoding of categorical variables
- Train/test split
- Random Forest classification
- Model evaluation using accuracy, confusion matrix, and F1-score

## Results
The model achieved perfect accuracy on the test set. Due to the small dataset size, this result indicates potential overfitting. In a production scenario, the model would be validated using larger datasets and cross-validation techniques.

## Business Impact
This model helps identify customers at risk of churn, allowing organizations to take proactive retention actions such as targeted offers, customer outreach, or contract upgrades.

## Tools & Libraries
- Python
- Pandas
- Scikit-learn
