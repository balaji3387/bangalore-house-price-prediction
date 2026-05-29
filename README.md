# 🏠 Bangalore House Price Prediction App

🔗 **Live Interactive Web Application:** [Click Here to Calculate Values](https://bangalore-house-price-prediction-jtcfncrftc8se5tiot45ge.streamlit.app/)

An end-to-end Machine Learning web application that predicts real estate values in Bangalore based on area size, location, BHK, and number of bathrooms.

## 🛠️ Tech Stack & Concepts Used
* **Data Science Pipeline:** Data Cleaning, Outlier Removal (Mean & Standard Deviation bounds per locality), Feature Engineering (One-Hot Encoding).
* **Machine Learning Model:** Supervised Regression modeling evaluated via K-Fold Cross-Validation & Hyperparameter Tuning.
* **Deployment & UI:** Streamlit Framework hosted live over the cloud.

---

## 📊 Model Selection & Performance Metrics

To find the most accurate pricing engine, multiple regression algorithms were evaluated using **GridSearchCV** combined with a 5-fold **ShuffleSplit** cross-validation scheme. 

### 1. Final Model Performance
The final selected **Linear Regression** model achieved an outstanding fit on unseen test data:
* **$R^2$ Score (Coefficient of Determination):** `0.8629` (~86.3% of the variance in Bangalore house prices is explained by this model).

### 2. Algorithm Comparison (GridSearchCV Results)
During the model selection phase, three distinct algorithms were thoroughly evaluated based on their cross-validated validation scores:

| Model Algorithm | Best Cross-Validated Score ($R^2$) | Optimal Hyperparameters Found |
| :--- | :--- | :--- |
| **Linear Regression** | **0.8480** | `{'fit_intercept': False}` |
| **Lasso Regression** | **0.7268** | `{'alpha': 2, 'selection': 'random'}` |
| **Decision Tree Regressor** | **0.7177** | `{'criterion': 'friedman_mse', 'splitter': 'best'}` |

* **Key Takeaway:** The structural relationships between house prices, square footage, and neighborhood dimensions are highly linear. This is why standard Linear Regression significantly outperformed non-linear algorithms like Decision Trees and regularized models like Lasso on this dataset.
