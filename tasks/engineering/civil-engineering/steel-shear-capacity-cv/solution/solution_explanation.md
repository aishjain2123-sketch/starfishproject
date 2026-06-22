# Solution Explanation

## Structural Engineering Context

Cold-formed steel (CFS) members are widely utilized in modern civil and structural engineering because of their high strength-to-weight ratio, ease of fabrication, and cost-effectiveness. However, due to their thin-walled nature, these members are susceptible to instability, with shear buckling capacity ($V_{cr}$) being a key failure mode in shear-dominant regions such as web elements. Traditionally, structural design codes use simplified analytical formulations or experimental testing to determine $V_{cr}$. In recent years, machine learning (ML) models have been proposed to predict shear buckling capacity from geometric dimensions and material properties. 

This task focuses on the structural engineering context of model generalization and evaluation. Specifically, we benchmark regression models to predict $V_{cr}$ and analyze how standard validation methods can fail to detect overfitting due to data leakage, a critical deployment challenge identified in structural engineering literature.

## Preprocessing and Feature Selection

The dataset contains geometric measurements (depth $D$, flange width $B$, lip length $L_{sl}$, thickness $t$, etc.) and material properties (yield strength $Fy$) of CFS channels. During inspection, we notice that thickness $t$ and bend radius $r$ are perfectly correlated in this dataset ($r = 2 \cdot t$). Retaining both variables introduces perfect multicollinearity, which destabilizes OLS estimators and makes coefficient interpretation impossible. Therefore, the column `r` is dropped. Column names are also cleaned of units and parenthesis to prevent syntax issues during model training.

## Modeling Methodologies

We evaluate and compare four candidate regression models:
1. **RF (Random Forest)**: An ensemble of decision trees using bagging. This model can capture complex non-linear interactions without explicit feature engineering. Default hyperparameters are used.
2. **RF-Tuned**: A Random Forest regressor with `max_features` set to the number of predictor features minus 1 ($p - 1 = 14$). This forces the individual trees to consider almost all features at each split, reducing randomization and increasing fit on the training data.
3. **LM-Full**: An Ordinary Least Squares (OLS) linear regression model trained on all 14 available predictors.
4. **LM-Select**: An OLS linear model predicting $log(V_{cr})$ using thickness $t$, lip length $L_{sl}$, and their interaction $t \times L_{sl}$. Thickness $t$ and lip length $L_{sl}$ are the two features most highly correlated with shear capacity. Since buckling capacity scales non-linearly with thickness, taking the logarithm of the target variable and including interaction terms captures the underlying physics of thin-walled buckling much better than a raw linear fit.

## Cross-Validation Strategies and Generalization

To understand model generalization, we implement two validation schemes:
- **Traditional Cross-Validation**: The data is randomly partitioned into 9 folds. This represents a standard random interpolation test. Because the dataset has repetitive geometric groupings (multiple specimens sharing the exact same $t$ and $L_{sl}$ combinations), random partitioning leads to severe data leakage: specimens with identical configuration parameters end up in both the training and validation sets. Consequently, models appear highly accurate (low RMSE).
- **Adapted Cross-Validation**: We partition the data into 9 folds grouped by unique combinations of $t$ and $L_{sl}$ (3 values of $t \in \{1, 2, 3\}$ and 3 values of $L_{sl} \in \{60, 75, 90\}$ form exactly 9 combinations). In each fold, a model is trained on 8 groups and validated on the 9th. This simulates an out-of-distribution (OOD) scenario where the model is evaluated on a completely unseen structural configuration.

The results reveal a stark contrast: Random Forest models show extremely low error in traditional CV (e.g., RF-Tuned RMSE ~5591 N) but perform poorly under adapted CV (RMSE ~37320 N). This happens because tree-based models cannot extrapolate outside the range of their training data. Under adapted CV, the validation fold represents a physical parameter set (e.g., $t=3$, $L_{sl}=90$) that lies on the boundary or outside the training grid, causing decision trees to make flat, bounded predictions. In contrast, the OLS interaction model (`LM-Select`) generalizes much better under adapted CV (RMSE ~24106 N) because the log-linear formulation extrapolates physical trends more robustly.

## Canonical Final Response

The exact performance metrics (RMSE and MAE in Newtons) obtained from the cross-validation workflows are summarized in the following table:

| Model | trad_rmse | trad_mae | new_rmse | new_mae |
|---|---|---|---|---|
| **RF** | 6297 | 1299 | 27186 | 7862 |
| **RF-Tuned** | 5093 | 596 | 37299 | 14216 |
| **LM-Full** | 20834 | 11214 | 26674 | 15231 |
| **LM-Select** | 20370 | 3817 | 24106 | 4713 |

## References

Zaker Esteghamati, M., Bean, B., Burton, H. V., & Naser, M. Z. (2025). *Beyond development: Challenges in deploying machine learning models for structural engineering applications.* Journal of Structural Engineering, 151(6), 04025059. https://doi.org/10.1061/JSENDH.STENG-13301
