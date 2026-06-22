# Solution Explanation — planar UAV world model dynamics and control

This task evaluates the capacity of agents to perform dynamics parameter estimation (system identification), model validation, and model predictive control trajectory optimization on an underactuated physical system (a planar quadrotor UAV) subject to aerodynamic wind disturbances.

---

## 1. Problem Formulation & Physical Dynamics

The system is a planar quadrotor operating in the vertical $x-z$ plane. The state is represented by a 6-dimensional vector $s = [x, z, \theta, v_x, v_z, \omega]^T$ where $(x, z)$ represents position, $\theta$ represents the pitch angle, $(v_x, v_z)$ represents velocity components, and $\omega$ represents angular velocity. The control input $a = [u_1, u_2]^T$ consists of thrusts applied by the left and right rotors, bounded in the range $[0, 10]$ N. The environment experiences time-varying wind velocities $(w_x, w_z)$.

The governing continuous-time equations of motion derived from rigid-body dynamics are:
$$\dot{x} = v_x$$
$$\dot{z} = v_z$$
$$\dot{\theta} = \omega$$
$$m \dot{v}_x = -(u_1 + u_2) \sin\theta - c_x v_x + d_x(w_x - v_x)$$
$$m \dot{v}_z = (u_1 + u_2) \cos\theta - m g - c_z v_z + d_z(w_z - v_z)$$
$$I_{yy} \dot{\omega} = l(u_2 - u_1) - c_{\theta} \omega$$

Where the known constants are:
- Mass $m = 1.0$ kg
- Moment of inertia $I_{yy} = 0.01$ kg m$^2$
- Gravity $g = 9.81$ m/s$^2$
- Arm length $l = 0.25$ m
- Time step $dt = 0.05$ s

The unknown parameters are the drag damping coefficients $c_x, c_z, c_{\theta}$ and the aerodynamic wind coupling constants $d_x, d_z$.

---

## 2. System Identification (Parameter Estimation)

Because the dynamics equations are linear in the parameter space, we can estimate them analytically from noisy flight trajectories.

### Angular Drag ($c_{\theta}$)
Using finite differences for the angular acceleration, we have $\alpha_{obs} \approx \frac{\omega_{next} - \omega}{dt}$. Rearranging the angular momentum equation yields:
$$y_{\theta} = \alpha_{obs} I_{yy} - l(u_2 - u_1) = -c_{\theta} \omega$$
Applying ordinary least squares (OLS) regression through the origin on the training trajectory set:
$$c_{\theta} = -\frac{\sum y_{\theta} \cdot \omega}{\sum \omega^2}$$

### Translational Drag and Wind Coupling
For translational dynamics, we compute accelerations $ax_{obs} \approx \frac{v_x^{next} - v_x}{dt}$ and $az_{obs} \approx \frac{v_z^{next} - v_z}{dt}$.
Rearranging the horizontal equations:
$$y_x = ax_{obs} m + (u_1 + u_2) \sin\theta = v_x(-c_x - d_x) + w_x d_x$$
Letting $y_x = \beta_1 v_x + \beta_2 w_x$, we construct a design matrix $X_x = [v_x, w_x]$ and solve the OLS problem $y_x = X_x \beta$. The estimated parameters are then extracted as:
$$d_x = \beta_2,\quad c_x = -\beta_1 - d_x$$

Similarly for the vertical axis:
$$y_z = az_{obs} m + m g - (u_1 + u_2) \cos\theta = v_z(-c_z - d_z) + w_z d_z$$
Letting $y_z = \beta_3 v_z + \beta_4 w_z$, we solve $y_z = X_z \gamma$ using $X_z = [v_z, w_z]$. The estimated parameters are:
$$d_z = \beta_4,\quad c_z = -\beta_3 - d_z$$

---

## 3. World Model Architectures and Generalization

According to the taxonomy in Zidan et al. (2026), world models act as predictive simulators. We evaluate and compare two architectures for predicting state transitions $\Delta s = s_{t+1} - s_t$:
1. **Physics-Informed Neural Network (PINN)**: Employs Euler integration of the quadrotor kinematic equations along with the estimated physical dynamics parameters. Kinematic predictions are structurally constrained (e.g. $\Delta x = v_x dt$), which guarantees exact conservation laws.
2. **Black-box MLP**: A standard multi-layer perceptron mapping the 10-dimensional input vector $[s_t, a_t, w_t]$ to the 6-dimensional output vector $\Delta s$. We use a `scikit-learn` model with architecture `(64, 64)`, default ReLU activations, and `random_state=42`.

While the MLP performs well under in-distribution (ID) wind speeds, it lacks physical constraints. When evaluated on the out-of-distribution (OOD) validation set (which features extreme wind speeds), the MLP predictions degrade severely because it has to extrapolate outside its training support. In contrast, the PINN model separates the control forces from the wind aerodynamics. Because the physical structure is invariant to wind speed, it generalizes perfectly to extreme wind speeds with negligible error increase.

---

## 4. Trajectory Optimization (Model Predictive Control)

The identified parameters are used inside a Model Predictive Control (MPC) planner. The objective is to guide the quadrotor from rest at $(0,0)$ to visit three sequential waypoints:
- Waypoint 1: $[1.0, 1.0]$ at step 20 ($t = 1.0$s)
- Waypoint 2: $[2.0, 0.0]$ at step 40 ($t = 2.0$s)
- Waypoint 3: $[0.0, 2.0]$ at step 60 ($t = 3.0$s)

Under a time-varying wind field $w_x(t) = 2.0 \cos(t), w_z(t) = 1.0 \sin(t)$.
The cost function penalizes deviations from the waypoints and deviation from hover thrust ($u_{hover} = \frac{mg}{2} = 4.905$ N):
$$J = 100 \sum_{k \in \{20,40,60\}} \|[x_k, z_k] - w_k\|_2^2 + 0.01 \sum_{t=0}^{59} \sum_{i=1}^2 (u_i(t) - 4.905)^2$$
The optimization variable is a 120-dimensional control vector $u = [u_1(0), u_2(0), \dots, u_1(59), u_2(59)]^T$ subject to bounds $u_i(t) \in [0.0, 10.0]$ N. The trajectory is simulated using the PINN dynamics, and the cost is minimized using the L-BFGS-B algorithm initialized at hover thrust.

---

## 5. Canonical Final Response

The oracle solution produces the following deterministic numerical results:

### Identified System Parameters:
- Damping coefficients:
  - $c_x = 0.120860$
  - $c_z = 0.079064$
  - $c_{\theta} = 0.040000$
- Wind coupling drag:
  - $d_x = 0.449476$
  - $d_z = 0.551424$

### World Model RMSE comparison:
- **PINN**:
  - Training RMSE: $0.010503$
  - Validation In-Distribution RMSE: $0.010579$
  - Validation Out-of-Distribution RMSE: $0.010503$
- **MLP**:
  - Training RMSE: $0.127270$
  - Validation In-Distribution RMSE: $0.179784$
  - Validation Out-of-Distribution RMSE: $0.311784$

### MPC Trajectory Optimization:
- **Final Cost**: $3.941121$
- **Reached Positions**:
  - Target 1 (step 20): $[1.0, 1.0]$ -> Reached: $[0.9839, 0.9657]$ (distance: $0.038$ m)
  - Target 2 (step 40): $[2.0, 0.0]$ -> Reached: $[2.0017, 0.0284]$ (distance: $0.028$ m)
  - Target 3 (step 60): $[0.0, 2.0]$ -> Reached: $[0.0096, 1.9905]$ (distance: $0.014$ m)
