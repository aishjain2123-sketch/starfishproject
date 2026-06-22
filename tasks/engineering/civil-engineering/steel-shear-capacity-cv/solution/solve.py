import os
import re
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import KFold

def clean_column_name(col):
    # Remove units, brackets, and parentheses: e.g. "Fy (MPa)" -> "Fy", "Vcr (N)" -> "Vcr"
    parts = re.split(r'[\s\(\[\.]', col)
    cleaned = parts[0] if parts[0] != "" else col
    return cleaned

def main():
    data_path = "/app/data/benchmarking_example.csv"
    output_dir = "/app/output"
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    df = pd.read_csv(data_path)
    
    # Preprocess column names
    df.columns = [clean_column_name(col) for col in df.columns]
    
    # Drop column 'r'
    if 'r' in df.columns:
        df = df.drop(columns=['r'])
        
    # Split features and target
    X = df.drop(columns=['Vcr'])
    y = df['Vcr']
    
    # Define models
    # Note: R's default mtry for regression is floor(p/3) = floor(14/3) = 4.
    # RF-Tuned uses max_features = 14 (all features).
    rf_default = RandomForestRegressor(n_estimators=500, max_features=4, random_state=90211)
    rf_tuned = RandomForestRegressor(n_estimators=500, max_features=14, random_state=90211)
    lm_full = LinearRegression()
    lm_select = LinearRegression()
    
    n_samples = len(df)
    
    # Traditional 9-fold cross-validation setup
    kf = KFold(n_splits=9, shuffle=True, random_state=90211)
    
    trad_preds = {
        'RF': np.zeros(n_samples),
        'RF-Tuned': np.zeros(n_samples),
        'LM-Full': np.zeros(n_samples),
        'LM-Select': np.zeros(n_samples)
    }
    
    for train_idx, test_idx in kf.split(df):
        X_train, X_test = X.iloc[train_idx], X.iloc[test_idx]
        y_train, y_test = y.iloc[train_idx], y.iloc[test_idx]
        
        # 1. RF
        rf_default.fit(X_train, y_train)
        trad_preds['RF'][test_idx] = rf_default.predict(X_test)
        
        # 2. RF-Tuned
        rf_tuned.fit(X_train, y_train)
        trad_preds['RF-Tuned'][test_idx] = rf_tuned.predict(X_test)
        
        # 3. LM-Full
        lm_full.fit(X_train, y_train)
        trad_preds['LM-Full'][test_idx] = lm_full.predict(X_test)
        
        # 4. LM-Select (t, Lsl, t*Lsl predicting log(Vcr))
        X_train_sel = pd.DataFrame({
            't': X_train['t'],
            'Lsl': X_train['Lsl'],
            't_Lsl': X_train['t'] * X_train['Lsl']
        })
        X_test_sel = pd.DataFrame({
            't': X_test['t'],
            'Lsl': X_test['Lsl'],
            't_Lsl': X_test['t'] * X_test['Lsl']
        })
        lm_select.fit(X_train_sel, np.log(y_train))
        trad_preds['LM-Select'][test_idx] = np.exp(lm_select.predict(X_test_sel))
        
    # Adapted 9-fold cross-validation setup (grouped by unique combinations of t and Lsl)
    # The unique combinations of t (1, 2, 3) and Lsl (60, 75, 90) form exactly 9 groups.
    # Group order discovered:
    # We group by unique combinations in order of discovery
    combinations = []
    for _, row in df.iterrows():
        comb = (row['t'], row['Lsl'])
        if comb not in combinations:
            combinations.append(comb)
            
    group_indices = []
    for comb in combinations:
        indices = df[(df['t'] == comb[0]) & (df['Lsl'] == comb[1])].index.tolist()
        group_indices.append(indices)
        
    new_preds = {
        'RF': np.zeros(n_samples),
        'RF-Tuned': np.zeros(n_samples),
        'LM-Full': np.zeros(n_samples),
        'LM-Select': np.zeros(n_samples)
    }
    
    for i in range(9):
        test_idx = group_indices[i]
        # Train index is all other indices
        train_idx = []
        for j in range(9):
            if j != i:
                train_idx.extend(group_indices[j])
                
        X_train, X_test = X.iloc[train_idx], X.iloc[test_idx]
        y_train, y_test = y.iloc[train_idx], y.iloc[test_idx]
        
        # 1. RF
        rf_default.fit(X_train, y_train)
        new_preds['RF'][test_idx] = rf_default.predict(X_test)
        
        # 2. RF-Tuned
        rf_tuned.fit(X_train, y_train)
        new_preds['RF-Tuned'][test_idx] = rf_tuned.predict(X_test)
        
        # 3. LM-Full
        lm_full.fit(X_train, y_train)
        new_preds['LM-Full'][test_idx] = lm_full.predict(X_test)
        
        # 4. LM-Select
        X_train_sel = pd.DataFrame({
            't': X_train['t'],
            'Lsl': X_train['Lsl'],
            't_Lsl': X_train['t'] * X_train['Lsl']
        })
        X_test_sel = pd.DataFrame({
            't': X_test['t'],
            'Lsl': X_test['Lsl'],
            't_Lsl': X_test['t'] * X_test['Lsl']
        })
        lm_select.fit(X_train_sel, np.log(y_train))
        new_preds['LM-Select'][test_idx] = np.exp(lm_select.predict(X_test_sel))
        
    # Calculate performance metrics
    models = ['RF', 'RF-Tuned', 'LM-Full', 'LM-Select']
    results = []
    
    for m in models:
        # Traditional
        trad_rmse = np.sqrt(np.mean((trad_preds[m] - y) ** 2))
        trad_mae = np.median(np.abs(trad_preds[m] - y))
        
        # Adapted
        new_rmse = np.sqrt(np.mean((new_preds[m] - y) ** 2))
        new_mae = np.median(np.abs(new_preds[m] - y))
        
        results.append({
            'model': m,
            'trad_rmse': int(round(trad_rmse)),
            'trad_mae': int(round(trad_mae)),
            'new_rmse': int(round(new_rmse)),
            'new_mae': int(round(new_mae))
        })
        
    results_df = pd.DataFrame(results)
    results_df.to_csv(os.path.join(output_dir, "results.csv"), index=False)
    
    # Generate report.md
    report_content = f"""# Cross-Validation Benchmarking Report: Steel Shear Capacity

This report summarizes the performance of regression models evaluated using standard and adapted cross-validation strategies.

## Performance Metrics

| Model | Traditional RMSE (N) | Traditional MAE (N) | Adapted RMSE (N) | Adapted MAE (N) |
|---|---|---|---|---|
"""
    for res in results:
        report_content += f"| {res['model']} | {res['trad_rmse']} | {res['trad_mae']} | {res['new_rmse']} | {res['new_mae']} |\n"
        
    report_content += """
## Methodology

1. **Preprocessing**: Removed periods/units/parentheses from column names and dropped feature `r` due to multicollinearity with `t`.
2. **Traditional CV**: Standard 9-fold cross-validation.
3. **Adapted CV**: 9-fold cross-validation where validation sets correspond to the 9 unique combinations of thickness `t` and lip length `Lsl`.
"""
    
    with open(os.path.join(output_dir, "report.md"), "w") as f:
        f.write(report_content)
        
if __name__ == "__main__":
    main()
