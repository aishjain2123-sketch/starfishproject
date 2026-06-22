import os
import json
import numpy as np
import pytest

def test_files_exist():
    # Setup paths robustly
    task_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if os.name == 'posix' and os.path.exists('/app/output'):
        output_dir = '/app/output'
    else:
        output_dir = os.path.join(task_root, 'output')
        
    assert os.path.exists(os.path.join(output_dir, 'metrics.json')), "metrics.json not found"
    assert os.path.exists(os.path.join(output_dir, 'report.md')), "report.md not found"

def test_metrics():
    task_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if os.name == 'posix' and os.path.exists('/app/output'):
        output_dir = '/app/output'
    else:
        output_dir = os.path.join(task_root, 'output')
        
    with open(os.path.join(output_dir, 'metrics.json'), 'r') as f:
        data = json.load(f)
        
    # Check schema
    assert "baseline" in data
    assert "llm_jepa" in data
    
    base = data["baseline"]
    jepa = data["llm_jepa"]
    
    assert "val_ind_acc" in base
    assert "val_ood_acc" in base
    assert "svd_entropy" in base
    assert "val_ind_acc" in jepa
    assert "val_ood_acc" in jepa
    assert "svd_entropy" in jepa
    
    # Check SVD alignment constraint
    # LLM-JEPA must have strictly lower SVD entropy (narrower subspace alignment) than baseline
    assert jepa["svd_entropy"] < base["svd_entropy"], (
        f"JEPA SVD entropy ({jepa['svd_entropy']:.4f}) should be strictly lower than "
        f"baseline SVD entropy ({base['svd_entropy']:.4f})"
    )
    
    # Check values are within tolerances
    assert abs(base["svd_entropy"] - 4.60228) <= 0.05, f"Baseline SVD entropy {base['svd_entropy']} differs from expected"
    assert abs(jepa["svd_entropy"] - 4.44076) <= 0.05, f"JEPA SVD entropy {jepa['svd_entropy']} differs from expected"
    
    # Check validation accuracies are within tolerances
    assert abs(base["val_ind_acc"] - 0.075) <= 0.02, f"Baseline val_ind_acc {base['val_ind_acc']} differs from expected"
    assert abs(jepa["val_ind_acc"] - 0.0375) <= 0.02, f"JEPA val_ind_acc {jepa['val_ind_acc']} differs from expected"
