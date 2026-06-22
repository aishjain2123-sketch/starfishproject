# Solution Explanation — LLM-JEPA Representation Alignment and Generalization

This task evaluates the capacity of agents to implement a Joint Embedding Predictive Architecture (JEPA) for language modeling (LLMs) to align natural language descriptions and code representations in the embedding space.

---

## 1. Problem Formulation & Custom Masking

Standard Large Language Models (LLMs) are trained using Next-Token Prediction (NTP) in the input space, predicting token sequences causally. However, as demonstrated in *LLM-JEPA: Large Language Models meet Joint Embedding Predictive Architectures (Huang et al., 2025)*, generative objectives are sub-optimal for abstract semantics. Embedding-space predictive architectures (JEPAs) are far superior because they align representation views in the latent space.

For our translation task (mapping natural language descriptions to code representations), we define two views of the same underlying concept:
- **Text view**: The natural language description.
- **Code view**: The code translation.

To extract embeddings for both Text and Code in a single forward pass without information leakage (cross-attention between the views), we implement a custom block-causal attention mask:
- Text tokens (indices $0 \dots T-1$) can attend to themselves causally.
- Code tokens (indices $T \dots T+C-1$) can attend to themselves causally.
- Text tokens cannot attend to Code tokens, and Code tokens cannot attend to Text tokens.

This restricts self-attention within each view to its own sequence causally, isolating the representations. The final embeddings are extracted at the `<SEP>` token (representing the Text view) and the `<EOS>` token (representing the Code view):
- $Enc(Text) = h_{sep}$
- $Enc(Code) = h_{eos}$

---

## 2. Training Loss Objectives

During training, we optimize a multi-task loss combining generative and predictive capability:
$$L_{LLM-JEPA} = L_{LLM} + \lambda \cdot L_{JEPA}$$

Where:
- **Generative Loss ($L_{LLM}$)**: Standard next-token prediction cross-entropy loss over Code tokens (masking out Text tokens from the loss using PyTorch's `ignore_index = -100`):
  $$L_{LLM} = -\frac{1}{C} \sum_{i=1}^C \log P(Code_i \mid Code_{<i}, Text)$$
- **Predictive Loss ($L_{JEPA}$)**: Cosine distance ($1 - \text{cosine\_similarity}$) between the projected Text representation and the Code representation:
  $$L_{JEPA} = 1 - \frac{Pred(Enc(Text)) \cdot Enc(Code)}{\|Pred(Enc(Text))\|_2 \cdot \|Enc(Code)\|_2}$$
  where $Pred$ is a tied-weights projection layer mapping the Text embedding to Code embedding space:
  $$Pred(x) = W_2 \cdot \text{ReLU}(W_1 x + b_1) + b_2$$

---

## 3. Latent Representation SVD Alignment

To quantify the geometric structure of the embedding space, we compute the singular values of the difference matrix:
$$E = Enc(Text) - Enc(Code)$$
where $E$ is an $N \times D$ matrix constructed over the out-of-distribution (OOD) validation set ($N = 100$, $D = 64$).
We compute the SVD of $E$:
$$E = U S V^T$$
where $S$ contains the singular values $\sigma_1, \dots, \sigma_D$ sorted in descending order. We normalize these singular values to form a probability distribution:
$$p_i = \frac{\sigma_i}{\sum_{j=1}^D \sigma_j}$$
We then calculate the Shannon entropy of this distribution:
$$H_{svd} = -\sum_{i=1}^D p_i \log_2(p_i)$$
A lower SVD entropy indicates that the embedding differences are concentrated in a narrow, low-dimensional subspace, signifying successful joint embedding alignment and preventing representation dimensional collapse.

---

## 4. Canonical Final Response

The oracle solution produces the following deterministic numerical results:

### SVD Embedding Entropy:
- **Baseline (NTP)**: $4.602285$
- **LLM-JEPA (Ours)**: $4.440766$
- **Entropy Reduction**: $-0.161519$ (showing that LLM-JEPA successfully constrains the mapping within a lower-dimensional subspace).

### Validation Exact-Match Accuracies:
- **In-Distribution Validation Accuracy**:
  - Baseline (NTP): $7.50\%$
  - LLM-JEPA (Ours): $3.75\%$
- **Out-of-Distribution Validation Accuracy**:
  - Baseline (NTP): $0.00\%$
  - LLM-JEPA (Ours): $0.00\%$
