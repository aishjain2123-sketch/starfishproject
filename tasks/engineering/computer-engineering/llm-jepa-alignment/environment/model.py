import torch
import torch.nn as nn
import torch.nn.functional as F
import numpy as np

# Vocabulary Definition
vocab = ['<PAD>', '<BOS>', '<EOS>', '<PRED>', '<SEP>']
vocab += [chr(c) for c in range(ord('a'), ord('z') + 1)]
vocab += [chr(c) for c in range(ord('0'), ord('9') + 1)]
vocab += [' ', '(', ')', '[', ']', '{', '}', '+', '*', '?', '^', '$', ',', '-', '&', '|']

char_to_idx = {char: idx for idx, char in enumerate(vocab)}
idx_to_char = {idx: char for idx, char in enumerate(vocab)}
vocab_size = len(vocab)

def tokenize(text):
    return [char_to_idx[c] for c in text if c in char_to_idx]

def decode(tokens):
    return "".join([idx_to_char[t] for t in tokens if t in idx_to_char])

class CausalTransformer(nn.Module):
    def __init__(self, vocab_size=len(vocab), d_model=64, nhead=2, num_layers=2):
        super().__init__()
        self.d_model = d_model
        self.token_emb = nn.Embedding(vocab_size, d_model)
        self.pos_emb = nn.Parameter(torch.randn(1, 200, d_model))
        
        encoder_layer = nn.TransformerEncoderLayer(
            d_model=d_model, nhead=nhead, dim_feedforward=128, 
            dropout=0.0, batch_first=True, activation='relu'
        )
        self.transformer = nn.TransformerEncoder(encoder_layer, num_layers=num_layers)
        self.lm_head = nn.Linear(d_model, vocab_size)
        
        # JEPA Predictor Head: maps text embedding to code embedding space
        self.pred_proj = nn.Sequential(
            nn.Linear(d_model, d_model),
            nn.ReLU(),
            nn.Linear(d_model, d_model)
        )
        
    def forward(self, x, mask=None):
        b, t = x.size()
        emb = self.token_emb(x) + self.pos_emb[:, :t, :]
        h = self.transformer(emb, mask=mask)
        logits = self.lm_head(h)
        return logits, h

def get_causal_mask(size):
    mask = torch.full((size, size), float('-inf'))
    mask = torch.triu(mask, diagonal=1)
    mask[mask != mask] = 0.0 # set nan/inf properly, actually torch.triu fills with 0 where valid
    # In PyTorch, a causal mask has 0.0 on diagonal/lower triangle, and -inf on upper triangle
    mask = torch.zeros(size, size)
    mask[torch.triu(torch.ones(size, size), diagonal=1) == 1] = float('-inf')
    return mask

def get_block_causal_mask(t_size, c_size):
    # Total size of context is t_size + c_size
    total_size = t_size + c_size
    mask = torch.full((total_size, total_size), float('-inf'))
    
    # Text block self-attention (causal)
    t_mask = get_causal_mask(t_size)
    mask[:t_size, :t_size] = t_mask
    
    # Code block self-attention (causal)
    c_mask = get_causal_mask(c_size)
    mask[t_size:, t_size:] = c_mask
    
    # Cross-attention (blocked both ways: Text cannot attend to Code, Code cannot attend to Text)
    # This is already set to -inf by default!
    return mask
