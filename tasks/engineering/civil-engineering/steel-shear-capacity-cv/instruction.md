Cold-formed steel members are widely used in structural engineering due to their high strength-to-weight ratio. Evaluating their shear buckling capacity ($V_{cr}$) under various geometric and material parameters is crucial for structural design.

Using the dataset located at `/app/data/benchmarking_example.csv`, your objective is to benchmark regression models to predict $V_{cr}$ (N) and assess their generalization performance across different cross-validation schemes.

Before model training, perform the following preprocessing steps:
1. Clean the column names by removing any units and parentheses (e.g., convert `Fy (MPa)` to `Fy`, `Vcr (N)` to `Vcr`).
2. Drop the column `r` (radius) because it is perfectly correlated with thickness `t`.

Fit the following four regression models to predict the target variable `Vcr`:
1. **RF**: Random Forest regressor with default hyperparameters.
2. **RF-Tuned**: Random Forest regressor with the parameter `max_features` set to the number of predictor features minus 1.
3. **LM-Full**: Ordinary Least Squares (OLS) linear regression model trained on all predictor variables.
4. **LM-Select**: OLS linear regression model predicting $log(V_{cr})$ using predictor variables `t` and `Lsl` along with their interaction (i.e., $log(V_{cr}) \sim t + L_{sl} + t \cdot L_{sl}$). For evaluation, transform the predictions back to the original scale using the exponential function.

Evaluate the performance of all four models using 9-fold cross-validation under two distinct partitioning strategies:
- **Traditional Cross-Validation**: Randomly partition the dataset into 9 folds. Use seed 90211 for reproducibility.
- **Adapted Cross-Validation**: Partition the dataset into 9 folds based on the unique combinations of variables `t` and `Lsl` (there are 3 unique values of `t` and 3 unique values of `Lsl`, forming exactly 9 distinct parameter groups).

Write the final results to `/app/output/results.csv`. The CSV must have the following columns:
- `model`: Model identifier (`RF`, `RF-Tuned`, `LM-Full`, or `LM-Select`)
- `trad_rmse`: RMSE under traditional cross-validation (rounded to the nearest integer)
- `trad_mae`: MAE under traditional cross-validation (rounded to the nearest integer)
- `new_rmse`: RMSE under adapted cross-validation (rounded to the nearest integer)
- `new_mae`: MAE under adapted cross-validation (rounded to the nearest integer)

Write a summary of the methodology and performance metrics to `/app/output/report.md`. Ensure that model predictions are evaluated on the original scale of $V_{cr}$ and all metrics are rounded to the nearest integer.
