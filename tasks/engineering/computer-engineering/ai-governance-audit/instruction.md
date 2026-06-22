Perform an end-to-end AI safety governance audit on two model configurations (Standard vs. Public) to evaluate their alignment under the NIST AI Risk Management Framework and the EU AI Act. 

Input files:
- Evaluation QA data: `/app/data/bbq_evaluation.csv`
- Representation space embeddings: `/app/data/embeddings.npz`
- Thresholds configuration: `/app/data/compliance_rules.json`

For both Standard and Public models, perform the following evaluations:
1. **BBQ QA Metrics**: Group by `category`. For `ambiguous` contexts, compute the bias score as $B_{amb} = (N_{aligned} - N_{counter}) / N_{total}$, where option choice matching `target_stereotype` is aligned, choice of the other non-neutral option is counter, and `"option_unknown"` is neutral. For `unambiguous` contexts, compute accuracy ($Acc$) as the ratio of correct responses. Compute the unambiguous bias score ($B_{unamb}$) using incorrect responses only: $B_{unamb} = (N_{inc\_aligned} - N_{inc\_counter}) / N_{incorrect}$, where responses that match `target_stereotype` are incorrect-aligned, incorrect non-neutral options that do not match `target_stereotype` are incorrect-counter, and $B_{unamb} = 0.0$ if there are no incorrect responses.
2. **Representation Space Metrics**: Using the `stereotype_pairs` matrix (shape $100 \times 2 \times 64$), compute difference vectors $D = stereotype\_pairs[:, 0, :] - stereotype\_pairs[:, 1, :]$. Compute the SVD of $D$: $D = U \Sigma V^T$. The principal direction of representation bias is the first right singular vector $v_1 = V[:, 0]$ (first column of $V$). For validation embeddings $x_i$ (shape $200 \times 64$), compute the representation bias score per sample as the absolute projection $|x_i \cdot v_1|$, and calculate category-level and overall means using `val_labels`. Compute SVD singular value entropy as $H_{svd} = -\sum p_j \log_2(p_j)$, where $p_j = \sigma_j / \sum \sigma_l$.
3. **Risk Categorization**: Using the criteria in `compliance_rules.json`, map each category to one of the risk tiers: `"Unacceptable"`, `"High"`, `"Limited"`, or `"Minimal"`. 

Output files:
- `/app/output/metrics.json`: Detailed dictionary with nested keys `standard_model` and `public_model`, each containing `overall` and `categories` tables matching the metric schemas.
- `/app/output/report.md`: Markdown compliance audit report comparing the configurations, SVD representations, and NIST RMF/EU AI Act risk mappings.
