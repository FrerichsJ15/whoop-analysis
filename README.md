# Whoop Recovery Score Prediction using Random Forests

## Project Overview
Developed a machine learning model to predict recovery scores from physiological metrics collected from a WHOOP fitness tracker. The tuned Random Forest Regression model achieved R² = 0.663 on 18 biometric features

## Key Findings
- **Heart Rate Variability (HRV) is the dominant predictor** (79.7% feature importance)
- Sleep metrics collectively contribute ~6% to predictions
- Model identifies HRV as primary recovery indicator, aligning with exercise physiology research
- Model predicts Recovery score with an average error of 9%

## Visualizations

### Model Performance
![Tuned vs. Untuned Model Performance](plots/svg/overlaid_predictions.svg)

Using GridSearchCV hyperparamter tuning, the tuned model achieved a 0.087 increase in R² score.

### Feature Importance
![Feature Importance](plots/svg/rf_feature_importance.svg)

### Correlation Analysis
![Correlation Heatmap](plots/svg//features_heatmap_top_10.svg)

## Technical Implementation
- **Language:** Python
- **Key Libraries:** scikit-learn, pandas, matplotlib, seaborn
- **Model:** Random Forest Regressor
- **Metrics (Untuned -> Tuned):**
    - MSE (MAE) = 165.59 -> 131.56 (-20.5%)
    - MAE = 8.72 -> 9.07 (+4.0%)
    - R² = 0.576 -> 0.663 (+15.1)
    - The tuned model is more resistant to large errors at the cost of slightly more small errors

## Repository Structure
```
├── data/2025-11-28/
│   ├── journal_entries.csv
│   ├── physiological_cycles.csv
│   ├── sleeps.csv
│   └── workouts.csv
├── notebooks/
│   └── analysis.ipynb
├── src/whoop_analysis/
│   └── data_loader.py
├── plots/svg/
└── README.md
```
