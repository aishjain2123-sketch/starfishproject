Identify quadrotor dynamics parameters under wind disturbances and optimize a flight trajectory using world models.

Physical parameters:
- Mass: $m = 1.0$ kg
- Inertia: $I_{yy} = 0.01$ kg m$^2$
- Gravity: $g = 9.81$ m/s$^2$
- Arm length: $l = 0.25$ m
- Time step: $dt = 0.05$ s

The planar dynamics are governed by:
$$\dot{x} = v_x,\quad \dot{z} = v_z,\quad \dot{\theta} = \omega$$
$$m \ddot{x} = -(u_1 + u_2)\sin\theta - c_x v_x + d_x(w_x - v_x)$$
$$m \ddot{z} = (u_1 + u_2)\cos\theta - mg - c_z v_z + d_z(w_z - v_z)$$
$$I_{yy} \ddot{\theta} = l(u_2 - u_1) - c_{\theta}\omega$$

Using training data in `/app/data/train_trajectories.csv`, estimate the unknown damping ($c_x, c_z, c_{\theta}$) and wind coefficients ($d_x, d_z$).

Compare two world models predicting state differences ($s_{t+1} - s_t$):
1. **PINN**: Euler integration using the estimated dynamics parameters.
2. **MLP**: A scikit-learn `MLPRegressor(hidden_layer_sizes=(64, 64), max_iter=500, random_state=42)` trained on train data.

Calculate RMSE of both models on `/app/data/val_trajectories_ind.csv` and `/app/data/val_trajectories_ood.csv`. Write the parameter estimates and train/val RMSEs to `/app/output/model_comparison.json`.

Then, use the identified PINN model and the configuration in `/app/data/planning_task.json` to plan bounded control inputs $u_1(t), u_2(t) \in [0.0, 10.0]$ that minimize:
$$J = 100 \sum_{k \in \{20,40,60\}} \|[x_k, z_k] - w_k\|_2^2 + 0.01 \sum_{t=0}^{59} \sum_{i=1}^2 (u_i(t) - 4.905)^2$$
Write the planned trajectory to `/app/output/planned_trajectory.csv`. Generate `/app/output/report.md` summarizing architecture generalization, parameter values, and controller performance.
