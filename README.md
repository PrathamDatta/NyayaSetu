# NyayaSetu - layman story -> legal category -> police-ready complaint

Local demo (no login). Describe an incident in English / Hindi / Kannada; the app names the offence under the
BNS 2023 (with old IPC section), explains common mislabels (e.g. "battery" is not an Indian-law term), asks ~20
adaptive questions and generates a 2-page PDF: complaint letter to the SHO + FIR information sheet (IF1 layout, English/Kannada labels).

## Run
    Double-click start.bat (Windows) / start.command (Mac) / run: python3 start.py  - installs everything and opens the app
    cd app
    python3 -c "from huggingface_hub import hf_hub_download as d; import shutil,os; os.makedirs('encoder',exist_ok=True); \
      [shutil.copy(d('Xenova/multilingual-e5-small',f), 'encoder/'+f.split('/')[-1]) for f in ['onnx/model_quantized.onnx','sentencepiece.bpe.model']]"
    python3 train.py                           # builds data/, model.joblib, metrics.json (a few minutes)
    cd .. && ./run.sh                          # http://localhost:8000

## Pipeline
1. `phrases_a/b.py` - hand-written layman phrases for 32 categories x 3 languages (train vs held-out test phrases kept separate)
2. `train.py` - expands to ~9.5k noisy training sentences; TF-IDF (word+char) LR  +  multilingual-e5-small embeddings LR; hybrid 70/30
3. `knowledge.py` - BNS/IPC mapping, cognizable/bailable, punishment, "don't mix up" notes, question bank
4. `main.py` - FastAPI; `pdfgen.py` + `render.js` - HTML -> PDF via Chromium

## Honest caveats
- No public labelled dataset of layman complaints exists; training data is synthetic. Reported accuracy (84% top-1, 98% top-3) is on
  held-out hand-written phrases, not real user text.
- Section numbers/punishments are a student mapping - verify before real use. The IF1 sheet follows the public layout from memory; the
  official FIR is written by the police.
- Not legal advice.
