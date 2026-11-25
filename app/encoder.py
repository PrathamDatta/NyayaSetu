"""Multilingual sentence encoder: multilingual-e5-small (ONNX int8), mean-pooled + L2-normalised."""
from pathlib import Path

import numpy as np
import onnxruntime as ort
import sentencepiece as spm

D = Path(__file__).parent / "encoder"
_tok = _sess = None
MAXLEN, PAD = 128, 0   # pad id 0 on purpose: identical to the original tokenizers enable_padding() default the head was trained with


def _encode(sp, text):
    """XLM-R ids from the native sentencepiece model (fairseq layout: <s>=0 <pad>=1 </s>=2 <unk>=3, pieces shifted +1).
    Matches HF tokenizer.json exactly but needs ~80 MB instead of ~300 MB, which matters on 512 MB hosts."""
    ids = [3 if i == 0 else i + 1 for i in sp.encode(text) if i > 2 or i == 0]
    return [0] + ids[:MAXLEN - 2] + [2]


def _load():
    global _tok, _sess
    if _sess is None:
        _tok = spm.SentencePieceProcessor()
        _tok.load(str(D / "sentencepiece.bpe.model"))
        so = ort.SessionOptions()
        so.intra_op_num_threads = 1                 # low-memory hosts (Render free = 512 MB)
        so.enable_cpu_mem_arena = False             # keep memory flat on small hosts
        so.enable_mem_pattern = False
        so.execution_mode = ort.ExecutionMode.ORT_SEQUENTIAL
        _sess = ort.InferenceSession(str(D / "model_quantized.onnx"), so, providers=["CPUExecutionProvider"])
    return _tok, _sess


def embed(texts, batch=32):
    tok, sess = _load()
    order = sorted(range(len(texts)), key=lambda i: len(texts[i]))
    out = np.zeros((len(texts), 384), dtype=np.float32)
    for s in range(0, len(texts), batch):
        idx = order[s:s + batch]
        enc = [_encode(tok, "query: " + texts[i]) for i in idx]
        n = max(len(e) for e in enc)
        ids = np.array([e + [PAD] * (n - len(e)) for e in enc], dtype=np.int64)
        mask = np.array([[1] * len(e) + [0] * (n - len(e)) for e in enc], dtype=np.int64)
        h = sess.run(None, {"input_ids": ids, "attention_mask": mask, "token_type_ids": np.zeros_like(ids)})[0]
        m = mask[..., None].astype(np.float32)
        v = (h * m).sum(1) / m.sum(1)
        v /= np.linalg.norm(v, axis=1, keepdims=True)
        out[idx] = v
    return out
