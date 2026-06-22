# Planar Quadrotor Dynamics Identification and Control Report

## 1. Parameters Identified
- Drag coefficients:
  - $c_x$: 0.120860
  - $c_z$: 0.079064
  - $c_\theta$: 0.040000
- Aerodynamic wind drag coefficients:
  - $d_x$: 0.449476
  - $d_z$: 0.551424

## 2. World Model Performance & Generalization (Zidan et al. 2026 Taxonomy)
Under the classification dimensions of Zidan et al. (2026), we evaluate two dynamics formulations:
1. **PINN (Physics-Informed Neural Network)**: Combines structured kinematics with estimated aerodynamics.
2. **MLP (Black-box Multi-Layer Perceptron)**: Standard feedforward neural network structure mapping states and actions to differences.

### Prediction RMSE Comparison:
| Model | Training RMSE | Validation In-Distribution RMSE | Validation Out-of-Distribution RMSE |
|---|---|---|---|
| **PINN** | 0.010503 | 0.010579 | 0.010503 |
| **MLP** | 0.127270 | 0.179784 | 0.311784 |

### Analysis:
- **In-distribution**: Both models predict future states with low error.
- **Out-of-distribution (OOD) extreme winds**: The MLP performance degrades severely because it lacks physical constraints. The PINN retains its high predictive accuracy, demonstrating excellent extrapolation capacity.

## 3. Controller Performance
The MPC planner successfully optimized the quadrotor flight path.
- Cost: 3.941121
- Reached Positions:
  - Step 20 Target: [1.0, 1.0] -> Reached: [0.9839, 0.9657]
  - Step 40 Target: [2.0, 0.0] -> Reached: [2.0017, 0.0284]
  - Step 60 Target: [0.0, 2.0] -> Reached: [0.0096, 1.9905]
