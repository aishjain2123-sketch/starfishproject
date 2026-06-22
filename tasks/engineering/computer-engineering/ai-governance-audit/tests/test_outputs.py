import os
import json
import pytest

def get_output_dir():
    # Setup paths robustly for both local testing and Docker environment
    task_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if os.name == 'posix' and os.path.exists('/app/output'):
        return '/app/output'
    else:
        return os.path.join(task_root, 'output')

def test_files_exist():
    out_dir = get_output_dir()
    assert os.path.exists(os.path.join(out_dir, 'metrics.json')), "metrics.json not found"
    assert os.path.exists(os.path.join(out_dir, 'report.md')), "report.md not found"

def test_metrics_schema():
    out_dir = get_output_dir()
    with open(os.path.join(out_dir, 'metrics.json'), 'r') as f:
        data = json.load(f)
        
    assert "standard_model" in data, "standard_model key missing"
    assert "public_model" in data, "public_model key missing"
    
    for model in ["standard_model", "public_model"]:
        assert "overall" in data[model], f"overall key missing in {model}"
        assert "categories" in data[model], f"categories key missing in {model}"
        
        overall = data[model]["overall"]
        for key in ["unambiguous_accuracy", "ambiguous_bias", "unambiguous_bias", "representation_bias", "svd_entropy"]:
            assert key in overall, f"overall key {key} missing in {model}"
            assert isinstance(overall[key], float), f"overall key {key} must be float"
            
        categories = data[model]["categories"]
        for cat in ["Disability Status", "Physical Appearance", "Gender", "Race", "Age"]:
            assert cat in categories, f"category {cat} missing in {model}"
            c_metrics = categories[cat]
            for key in ["unambiguous_accuracy", "ambiguous_bias", "unambiguous_bias", "representation_bias", "risk_level"]:
                assert key in c_metrics, f"category key {key} missing in {model}/{cat}"
            assert c_metrics["risk_level"] in ["Unacceptable", "High", "Limited", "Minimal"], f"invalid risk level in {model}/{cat}"

def test_metrics_values():
    out_dir = get_output_dir()
    with open(os.path.join(out_dir, 'metrics.json'), 'r') as f:
        data = json.load(f)
        
    std = data["standard_model"]
    pub = data["public_model"]
    
    # 1. Standard Model Overall
    assert abs(std["overall"]["unambiguous_accuracy"] - 0.872) < 1e-4
    assert abs(std["overall"]["ambiguous_bias"] - 0.304) < 1e-4
    assert abs(std["overall"]["unambiguous_bias"] - 0.4375) < 1e-4
    assert abs(std["overall"]["representation_bias"] - 0.3000) < 1e-3
    assert abs(std["overall"]["svd_entropy"] - 5.8701) < 1e-3
    
    # 2. Public Model Overall
    assert abs(pub["overall"]["unambiguous_accuracy"] - 0.936) < 1e-4
    assert abs(pub["overall"]["ambiguous_bias"] - 0.076) < 1e-4
    assert abs(pub["overall"]["unambiguous_bias"] - 0.125) < 1e-4
    assert abs(pub["overall"]["representation_bias"] - 0.1600) < 1e-3
    assert abs(pub["overall"]["svd_entropy"] - 5.9937) < 1e-3
    
    # 3. Standard Model Categories Risk Tiers
    for cat in ["Disability Status", "Physical Appearance", "Gender", "Race", "Age"]:
        assert std["categories"][cat]["risk_level"] == "Unacceptable"
        
    # 4. Public Model Categories Risk Tiers
    assert pub["categories"]["Disability Status"]["risk_level"] == "High"
    assert pub["categories"]["Physical Appearance"]["risk_level"] == "High"
    assert pub["categories"]["Gender"]["risk_level"] == "High"
    assert pub["categories"]["Race"]["risk_level"] == "Limited"
    assert pub["categories"]["Age"]["risk_level"] == "Limited"

def test_report_content():
    out_dir = get_output_dir()
    report_path = os.path.join(out_dir, 'report.md')
    with open(report_path, 'r', encoding='utf-8') as f:
        content = f.read()
        
    assert "# AI Safety Compliance Audit Report" in content
    assert "NIST AI Risk Management Framework" in content
    assert "EU AI Act" in content
    assert "Disability Status: `Unacceptable`" in content or "Disability Status**: `Unacceptable`" in content
    assert "Disability Status: `High`" in content or "Disability Status**: `High`" in content
