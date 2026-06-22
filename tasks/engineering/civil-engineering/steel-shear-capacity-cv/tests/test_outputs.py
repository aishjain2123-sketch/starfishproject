import os
import pandas as pd
import pytest

def test_results_csv_exists():
    assert os.path.exists("/app/output/results.csv"), "results.csv was not found in /app/output"

def test_results_csv_columns():
    df = pd.read_csv("/app/output/results.csv")
    expected_cols = {'model', 'trad_rmse', 'trad_mae', 'new_rmse', 'new_mae'}
    assert expected_cols.issubset(set(df.columns)), f"results.csv missing columns. Found: {df.columns}"

def test_results_csv_rows():
    df = pd.read_csv("/app/output/results.csv")
    assert len(df) == 4, f"results.csv should have exactly 4 rows, found {len(df)}"
    models = set(df['model'])
    expected_models = {'RF', 'RF-Tuned', 'LM-Full', 'LM-Select'}
    assert expected_models == models, f"results.csv models are incorrect. Found: {models}"

def test_report_exists():
    assert os.path.exists("/app/output/report.md"), "report.md was not found in /app/output"

def test_results_metric_tolerances():
    df = pd.read_csv("/app/output/results.csv")
    
    # Ground truth values from python benchmark
    expected = {
        'RF': {'trad_rmse': 6297, 'trad_mae': 1299, 'new_rmse': 27186, 'new_mae': 7862},
        'RF-Tuned': {'trad_rmse': 5093, 'trad_mae': 596, 'new_rmse': 37299, 'new_mae': 14216},
        'LM-Full': {'trad_rmse': 20834, 'trad_mae': 11214, 'new_rmse': 26674, 'new_mae': 15231},
        'LM-Select': {'trad_rmse': 20370, 'trad_mae': 3817, 'new_rmse': 24106, 'new_mae': 4713}
    }
    
    # Check within 10% tolerance to accommodate minor floating point differences
    for _, row in df.iterrows():
        model = row['model']
        assert model in expected, f"Unknown model: {model}"
        
        for metric in ['trad_rmse', 'trad_mae', 'new_rmse', 'new_mae']:
            val = float(row[metric])
            exp_val = float(expected[model][metric])
            
            lower_bound = exp_val * 0.9
            upper_bound = exp_val * 1.1
            
            assert lower_bound <= val <= upper_bound, (
                f"Metric {metric} for model {model} has value {val}, "
                f"which is outside the expected range [{lower_bound:.1f}, {upper_bound:.1f}]"
            )
