"""Multilingual sentence encoder: multilingual-e5-small (ONNX int8), mean-pooled + L2-normalised."""
from pathlib import Path

import numpy as np
import onnxruntime as ort
from tokenizers import Tokenizer

D = Path(__file__).parent / "encoder"
_tok = _sess = None


def _load():
    global _tok, _sess
    if _sess is None:
        _tok = Tokenizer.from_file(str(D / "tokenizer.json"))
        _tok.enable_truncation(max_length=128)
        _tok.enable_padding()
        so = ort.SessionOptions(); so.intra_op_num_threads = 4
        _sess = ort.InferenceSession(str(D / "model_quantized.onnx"), so, providers=["CPUExecutionProvider"])
    return _tok, _sess


def embed(texts, batch=32):
    tok, sess = _load()
    order = sorted(range(len(texts)), key=lambda i: len(texts[i]))
    out = np.zeros((len(texts), 384), dtype=np.float32)
    for s in range(0, len(texts), batch):
        idx = order[s:s + batch]
        enc = tok.encode_batch(["query: " + texts[i] for i in idx])
        ids = np.array([e.ids for e in enc], dtype=np.int64)
        mask = np.array([e.attention_mask for e in enc], dtype=np.int64)
        h = sess.run(None, {"input_ids": ids, "attention_mask": mask, "token_type_ids": np.zeros_like(ids)})[0]
        m = mask[..., None].astype(np.float32)
        v = (h * m).sum(1) / m.sum(1)
        v /= np.linalg.norm(v, axis=1, keepdims=True)
        out[idx] = v
    return out
