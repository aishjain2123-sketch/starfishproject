import os
import json
import pandas as pd
import numpy as np
import pytest

def test_files_exist():
    # Setup paths robustly
    task_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if os.name == 'posix' and os.path.exists('/app/output'):
        output_dir = '/app/output'
    else:
        output_dir = os.path.join(task_root, 'output')
        
    assert os.path.exists(os.path.join(output_dir, 'model_comparison.json')), "model_comparison.json not found"
    assert os.path.exists(os.path.join(output_dir, 'planned_trajectory.csv')), "planned_trajectory.csv not found"
    assert os.path.exists(os.path.join(output_dir, 'report.md')), "report.md not found"

def test_model_comparison():
    task_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if os.name == 'posix' and os.path.exists('/app/output'):
        output_dir = '/app/output'
    else:
        output_dir = os.path.join(task_root, 'output')
        
    with open(os.path.join(output_dir, 'model_comparison.json'), 'r') as f:
        data = json.load(f)
        
    # Check schema
    assert "parameters" in data
    assert "train_rmse" in data
    assert "val_ind_rmse" in data
    assert "val_ood_rmse" in data
    
    # Check parameters within tolerance
    params = data["parameters"]
    expected_params = {
        "cx": 0.120860,
        "cz": 0.079064,
        "ctheta": 0.040000,
        "dx": 0.449476,
        "dz": 0.551424
    }
    for k, v in expected_params.items():
        assert abs(params[k] - v) <= 1e-3, f"Parameter {k} = {params[k]} differs from expected {v}"
        
    # Check RMSE values
    rmse = data["val_ood_rmse"]
    assert abs(rmse["pinn"] - 0.010503) <= 1e-3, f"PINN OOD RMSE {rmse['pinn']} differs from expected"
    assert abs(rmse["mlp"] - 0.311784) <= 1e-3, f"MLP OOD RMSE {rmse['mlp']} differs from expected"

def test_planned_trajectory():
    task_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if os.name == 'posix' and os.path.exists('/app/output'):
        output_dir = '/app/output'
        data_dir = '/app/data'
    else:
        output_dir = os.path.join(task_root, 'output')
        data_dir = os.path.join(task_root, 'environment', 'data')
        
    df = pd.read_csv(os.path.join(output_dir, 'planned_trajectory.csv'))
    
    # Check shape
    assert len(df) == 61, f"Planned trajectory should have 61 steps, got {len(df)}"
    required_cols = ['step', 'x', 'z', 'theta', 'vx', 'vz', 'omega', 'u1', 'u2', 'wx', 'wz']
    for c in required_cols:
        assert c in df.columns, f"Column {c} missing in planned_trajectory.csv"
        
    # Check waypoint reach accuracy
    # step 20: [1.0, 1.0]
    # step 40: [2.0, 0.0]
    # step 60: [0.0, 2.0]
    pos20 = df.loc[df['step'] == 20, ['x', 'z']].values[0]
    pos40 = df.loc[df['step'] == 40, ['x', 'z']].values[0]
    pos60 = df.loc[df['step'] == 60, ['x', 'z']].values[0]
    
    dist20 = np.linalg.norm(pos20 - np.array([1.0, 1.0]))
    dist40 = np.linalg.norm(pos40 - np.array([2.0, 0.0]))
    dist60 = np.linalg.norm(pos60 - np.array([0.0, 2.0]))
    
    assert dist20 <= 0.1, f"Waypoint at step 20 not reached. Distance: {dist20:.4f}"
    assert dist40 <= 0.1, f"Waypoint at step 40 not reached. Distance: {dist40:.4f}"
    assert dist60 <= 0.1, f"Waypoint at step 60 not reached. Distance: {dist60:.4f}"
    
    # Physics consistency check
    with open(os.path.join(data_dir, 'planning_task.json'), 'r') as f:
        config = json.load(f)
        
    m = config['m']
    Iyy = config['Iyy']
    g = config['g']
    l = config['l']
    dt = config['dt']
    
    with open(os.path.join(output_dir, 'model_comparison.json'), 'r') as f:
        model_comp = json.load(f)
    params = model_comp["parameters"]
    cx, cz, ctheta, dx, dz = params['cx'], params['cz'], params['ctheta'], params['dx'], params['dz']
    
    # Re-simulate using reported controls
    state = df.loc[df['step'] == 0, ['x', 'z', 'theta', 'vx', 'vz', 'omega']].values[0]
    
    for k in range(60):
        row = df.loc[df['step'] == k]
        u1 = row['u1'].values[0]
        u2 = row['u2'].values[0]
        wx = row['wx'].values[0]
        wz = row['wz'].values[0]
        
        x, z, theta, vx, vz, omega = state
        
        ax = (-(u1 + u2) * np.sin(theta) - cx * vx + dx * (wx - vx)) / m
        az = ((u1 + u2) * np.cos(theta) - m * g - cz * vz + dz * (wz - vz)) / m
        alpha = (l * (u2 - u1) - ctheta * omega) / Iyy
        
        next_state = np.zeros(6)
        next_state[0] = x + vx * dt
        next_state[1] = z + vz * dt
        next_state[2] = theta + omega * dt
        next_state[3] = vx + ax * dt
        next_state[4] = vz + az * dt
        next_state[5] = omega + alpha * dt
        
        # Verify next state in df matches next_state within small tolerance
        reported_next = df.loc[df['step'] == k+1, ['x', 'z', 'theta', 'vx', 'vz', 'omega']].values[0]
        assert np.linalg.norm(reported_next - next_state) <= 1e-2, f"Trajectory state mismatch at step {k+1}. Reported: {reported_next}, Simulated: {next_state}"
        
        state = next_state
