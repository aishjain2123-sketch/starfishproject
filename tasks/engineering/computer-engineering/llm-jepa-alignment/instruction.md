Implement and benchmark the LLM-JEPA training loss alongside baseline next-token prediction, and compare their out-of-distribution generalization capabilities and representation structures.

Input files:
- Datasets: `/app/data/train_pairs.csv`, `/app/data/val_pairs_ind.csv`, `/app/data/val_pairs_ood.csv`
- Model definition: `/app/environment/model.py` (load `CausalTransformer` and vocab tokenizer mappings)

Finetune two model instances for 5 epochs (learning rate $2\times 10^{-4}$):
1. **Baseline**: Train with standard causal mask on next-token prediction cross-entropy loss over Code tokens only (mask out Text tokens from the loss computation).
2. **LLM-JEPA**: Augment the baseline loss with the JEPA loss term $\lambda \cdot (1 - \text{cos\_sim}(Pred(Enc(Text)), Enc(Code)))$ using $\lambda = 2.0$. Extract Text embedding at the `<SEP>` token, project it through `model.pred_proj`, and extract Code embedding at the `<EOS>` token. To prevent cross-view leakage, you must implement and apply the custom block-causal attention mask where Text and Code blocks cannot attend to each other.

Evaluate both trained models:
- Generative exact match accuracy (using greedy decoding up to 30 tokens starting with `<BOS>` + Text + `<SEP>`) on both validation sets.
- SVD singular value entropy $H_{svd} = -\sum_{i=1}^D p_i \log_2(p_i)$ where $p_i = \sigma_i / \sum_j \sigma_j$ on the validation OOD difference matrix $E = Enc(Text) - Enc(Code)$ (shape $N \times 64$).

Save outputs:
- `/app/output/metrics.json`
- `/app/output/report.md`
